"""Module 3b: the agent. The AI model decides which tool to call; the desk calls it; the model answers.

Use the helpers in model_tools.py: list_tools(), call_model(), call_tool(), tool_reply(),
ai_step() and tool_step().
"""

import time
from typing import TypedDict

from google.genai import types
from langgraph.graph import END, StateGraph
from mcp import ClientSession

from model_tools import ai_step, call_model, call_tool, list_tools, tool_reply, tool_step

MAX_AI_CALLS = 4  # a confused model must not loop and spend money


class AgentState(TypedDict):
    """State tracked through the agent's execution."""
    conversation: list[types.Content]
    tools: list[dict]
    asker_id: str
    ai_calls: int
    steps: list[dict]
    tool_results: list[dict]
    input_tokens: int
    output_tokens: int
    total_tokens: int
    reply: str


async def answer(session: ClientSession, text: str, asker_id: str) -> dict:
    """Answer one message with a LangGraph StateGraph: a model step, a tool step, and a routing edge.

    Start the conversation with the employee's message:
        [types.Content(role="user", parts=[types.Part(text=text)])]
    After the model step, the edge goes to the tool step if the model asked for tools (and fewer
    than MAX_AI_CALLS calls have been made), otherwise it ends. After the tool step, go back to the
    model. Change state only inside the steps; LangGraph ignores state changed in an edge.

    Return a dict with:
    - reply: the model's final text ("" if it stopped at the limit without one);
    - steps: the "What I did" lines in the order they happened (use ai_step() and tool_step());
    - ai_calls, input_tokens, output_tokens, total_tokens: summed over the AI calls;
    - tool_results: a list of {"name": tool name, "data": what the tool returned}.
    """
    # Get available tools
    tools = await list_tools(session)
    
    # Define the model step (inner function to access session)
    async def model_step(state: AgentState) -> AgentState:
        """Call the model and update state with its response."""
        result = await call_model(state["conversation"], state["tools"])
        
        # Update state
        state["ai_calls"] += 1
        state["input_tokens"] += result["usage_metadata"]["input_tokens"]
        state["output_tokens"] += result["usage_metadata"]["output_tokens"]
        state["total_tokens"] += result["usage_metadata"]["total_tokens"]
        state["steps"].append(ai_step(state["ai_calls"], result))
        state["conversation"].append(result["content"])
        state["reply"] = result["text"]
        
        return state
    
    # Define the tool step (inner function to access session)
    async def tool_step_node(state: AgentState) -> AgentState:
        """Call the tools the model requested and update state."""
        # Get tool calls from the last message in conversation
        last_message = state["conversation"][-1]
        tool_calls = [part.function_call for part in last_message.parts if part.function_call]
        
        # Call each tool and collect results
        pairs = []
        for call in tool_calls:
            start = time.time()
            try:
                result = await call_tool(session, call.name, call.args, state["asker_id"])
            except Exception as e:
                result = e
            seconds = round(time.time() - start, 2)
            
            state["steps"].append(tool_step(call.name, result, seconds))
            state["tool_results"].append({"name": call.name, "data": result})
            pairs.append((call, result))
        
        # Add the tool results to the conversation
        state["conversation"].append(tool_reply(pairs))
        
        return state
    
    # Define the routing logic
    def should_continue(state: AgentState) -> str:
        """Decide whether to call tools, or end."""
        # If we've hit the limit, end
        if state["ai_calls"] >= MAX_AI_CALLS:
            return "end"
        
        # Check if the last message has tool calls
        last_message = state["conversation"][-1]
        has_tool_calls = any(part.function_call for part in last_message.parts)
        
        if has_tool_calls:
            return "tools"
        return "end"
    
    # Build the graph
    builder = StateGraph(AgentState)
    builder.add_node("model", model_step)
    builder.add_node("tools", tool_step_node)
    builder.set_entry_point("model")
    builder.add_conditional_edges("model", should_continue, {"tools": "tools", "end": END})
    builder.add_edge("tools", "model")
    
    graph = builder.compile()
    
    # Initialize state
    initial_state: AgentState = {
        "conversation": [types.Content(role="user", parts=[types.Part(text=text)])],
        "tools": tools,
        "asker_id": asker_id,
        "ai_calls": 0,
        "steps": [],
        "tool_results": [],
        "input_tokens": 0,
        "output_tokens": 0,
        "total_tokens": 0,
        "reply": "",
    }
    
    # Run the graph
    final_state = await graph.ainvoke(initial_state)
    
    # Return the result
    return {
        "reply": final_state["reply"],
        "steps": final_state["steps"],
        "ai_calls": final_state["ai_calls"],
        "input_tokens": final_state["input_tokens"],
        "output_tokens": final_state["output_tokens"],
        "total_tokens": final_state["total_tokens"],
        "tool_results": final_state["tool_results"],
    }
