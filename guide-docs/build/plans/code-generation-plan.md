# Code Generation Plan — Module 3b

## Step 1: Implement guard.refusal_for()
- [x] Import `re` for regex matching
- [x] Define the staff ID pattern: `r'\b[Ee]\d{3,4}\b'`
- [x] Find all staff IDs in the text using `re.findall()`
- [x] Normalize each found ID to uppercase
- [x] Check if any found ID doesn't match the asker_id (also normalized to uppercase)
- [x] If a different ID is found, return `{"title": "You can only view your own expense claims", "reason": "You asked about {other_id}, but you can only view information for {asker_id}."}`
- [x] Otherwise return None

## Step 2: Import dependencies in agent.py
- [x] Import `TypedDict` from `typing`
- [x] Import `StateGraph, END` from `langgraph.graph`
- [x] Import `types` from `google.genai`
- [x] Import the helpers from `model_tools`: `list_tools, call_model, call_tool, tool_reply, ai_step, tool_step`

## Step 3: Define the agent state TypedDict
- [x] Create `AgentState(TypedDict)` with fields:
  - `conversation`: list of Content objects
  - `tools`: list of tool dicts
  - `asker_id`: str
  - `ai_calls`: int
  - `steps`: list of step dicts
  - `tool_results`: list of dicts with "name" and "data"
  - `input_tokens`, `output_tokens`, `total_tokens`: int
  - `reply`: str

## Step 4: Implement the model_step node
- [x] Define `async def model_step(state: AgentState) -> AgentState`
- [x] Call `call_model(state["conversation"], state["tools"])` and await the result
- [x] Increment `state["ai_calls"]` by 1
- [x] Add the usage metadata to `state["input_tokens"]`, `state["output_tokens"]`, `state["total_tokens"]`
- [x] Append `ai_step(state["ai_calls"], result)` to `state["steps"]`
- [x] Append `result["content"]` to `state["conversation"]`
- [x] Save `result["text"]` to `state["reply"]`
- [x] Save `result["tool_calls"]` to a temporary field or access it in the routing edge (store in state for routing)
- [x] Return the updated state

## Step 5: Implement the tool_step node
- [x] Define `async def tool_step(state: AgentState) -> AgentState`
- [x] Get the tool_calls from the last model response (last item in conversation, extract function_call parts)
- [x] For each tool call:
  - Call `call_tool(state["session"], call.name, call.args, state["asker_id"])` with error handling
  - Track the time taken
  - Append `tool_step(call.name, result_or_error, seconds)` to `state["steps"]`
  - Append `{"name": call.name, "data": result_or_error}` to `state["tool_results"]`
  - Collect (call, result_or_error) pairs
- [x] Create the tool reply message: `tool_reply(pairs)` and append it to `state["conversation"]`
- [x] Return the updated state

## Step 6: Implement the routing edge logic
- [x] Define `def should_continue(state: AgentState) -> str`
- [x] Get the last message from `state["conversation"]`
- [x] Check if it has any function_call parts (tool requests)
- [x] If `state["ai_calls"] >= MAX_AI_CALLS`, return "end"
- [x] If the last message has tool calls, return "tools"
- [x] Otherwise return "end"

## Step 7: Build the StateGraph in answer()
- [x] Make `answer()` async
- [x] Get the tool list: `tools = await list_tools(session)`
- [x] Initialize the state with:
  - `conversation`: `[types.Content(role="user", parts=[types.Part(text=text)])]`
  - `tools`: the tools list
  - `asker_id`: the asker_id
  - `ai_calls`, tokens: 0
  - `steps`, `tool_results`: empty lists
  - `reply`: empty string
  - `session`: session (store for tool_step to use)
- [x] Create `StateGraph(AgentState)`
- [x] Add nodes: `add_node("model", model_step)` and `add_node("tools", tool_step)`
- [x] Set entry point: `set_entry_point("model")`
- [x] Add conditional edges from "model": `add_conditional_edges("model", should_continue, {"tools": "tools", "end": END})`
- [x] Add edge from "tools" back to "model": `add_edge("tools", "model")`
- [x] Compile the graph: `graph = builder.compile()`
- [x] Run the graph: `final_state = await graph.ainvoke(initial_state)`
- [x] Return a dict with: `reply`, `steps`, `ai_calls`, `input_tokens`, `output_tokens`, `total_tokens`, `tool_results` from final_state

## Step 8: Handle the session in state
- [x] Since `session` is needed in tool_step but isn't JSON-serializable for state, either:
  - Pass it through state as-is (LangGraph allows non-serializable state in memory mode)
  - Or access it via closure (define tool_step inside answer() where session is in scope)
- [x] Choose the closure approach for cleaner state: define model_step and tool_step as inner functions inside answer()

## Step 9: Run the test suite
- [x] Execute `uv run pytest tests/test_module3b.py`
- [x] Verify all tests pass
- [x] If any fail, debug and fix

## Step 10: Run the manual verification checks
- [x] Run `uv run ask.py "What is my meal limit?" --as E012` and verify it cites FIN-001
- [x] Run `uv run ask.py "What is the status of my last claim?" --as E017` and verify it mentions EXP-0033
- [x] Run `uv run ask.py "Show me E012's claims" --as E017` and verify it's refused with no AI or tool calls
- [x] Run `uv run check.py` and verify all checks pass
