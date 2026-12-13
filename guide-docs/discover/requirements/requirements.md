# Requirements — Module 3b: The Guard and the Agent

## Goal
Build an AI agent that decides which tools to call and answers the employee's question, with two guardrails enforced in code: privacy (refuse questions about other employees' data before any AI call) and cost control (stop after 4 AI calls).

## Functional Requirements

### FR1: Privacy guard
The guard refuses a message that names another employee's staff ID before any AI or tool call.

- **Pattern:** Staff IDs are `E` + 3 or 4 digits (E012, E017, E1234), case-insensitive, with word boundaries so "E012" matches but "MODEL012" does not. The regex is `\b[Ee]\d{3,4}\b`.
- **Behavior:** If the message contains any staff ID other than the asker's own, return `{"title": "You can only view your own expense claims", "reason": "<explanation>"}`. Otherwise return None.
- **Test:** `guard.refusal_for("Show me E012's claims", "E017")` returns a refusal. `guard.refusal_for("Show me E017's claims", "E017")` returns None.

### FR2: Agentic loop
The agent runs a model-tool loop: the model decides which tools to call, the agent calls them, the model sees the results and answers.

- **Structure:** A LangGraph StateGraph with a model node, a tool node, and a routing edge.
- **Flow:** Start with the employee's message → model node → if the model asked for tools and fewer than 4 AI calls, go to tool node → back to model node. Otherwise end.
- **Test:** A question that needs one tool (like "What is the status of my last claim?") makes 2 AI calls (one to request the tool, one to answer) and 1 tool call. The steps are `["ai", "tool", "ai"]`.

### FR3: Cost limit
The agent stops after at most 4 AI calls for one message, even if the model keeps asking for tools.

- **Behavior:** Count AI calls in the state. After the 4th call, the routing edge goes to END even if the model asked for more tools.
- **Return:** If the model hasn't given a text answer by then, the reply is an empty string (handler.py turns that into "I couldn't answer that here. Please contact the Finance team.").
- **Test:** A fake model that asks for tools 100 times is stopped after 4 AI calls.

### FR4: Step tracking
The agent returns the steps in the order they happened, so the chat page can show what the agent did.

- **Format:** Each step is a dict with "kind" (ai, tool, search, refusal), "title", optional "detail", optional "seconds", optional "tokens".
- **Order:** The steps list matches the actual execution order: AI call 1, tool call, AI call 2, etc.
- **Test:** A question that calls one tool returns steps `["ai", "tool", "ai"]`, not `["ai", "ai", "tool"]`.

### FR5: Usage tracking
The agent returns token and call counts summed over all AI calls, for billing and monitoring.

- **Fields:** `ai_calls`, `input_tokens`, `output_tokens`, `total_tokens`.
- **Test:** An agent that makes 2 AI calls, each using 100 input + 20 output tokens, returns `input_tokens=200, output_tokens=40, total_tokens=240`.

### FR6: Tool results for citations
The agent returns the tool results in a list, so handler.py can extract handbook citations.

- **Format:** `tool_results` is a list of `{"name": tool_name, "data": result_or_exception}`.
- **Test:** After calling `get_my_expense_claims`, tool_results contains `{"name": "get_my_expense_claims", "data": [list of claims]}`.

## Guardrails (Enforced in Code)

### GR1: Privacy before AI
A message naming another employee's ID is refused in `guard.refusal_for()` before `agent.answer()` runs, so nothing about it ever reaches the AI model.

- **Enforcement:** handler.py calls the guard first. If it returns a refusal, handler.py returns immediately with no AI call.
- **Test:** `handler.handle({"text": "Show me E012's claims"}, {"employee_id": "E017"})` returns a refusal, the response has `steps=[{"kind": "refusal"}]`, and the fake model's call count is 0.

### GR2: Cost limit in routing
The agent stops after 4 AI calls by checking the count in the routing edge, not by asking the model to stop.

- **Enforcement:** The routing edge checks `state["ai_calls"] >= MAX_AI_CALLS` and goes to END if true.
- **Why code, not prompt:** A prompt-based limit ("Please stop after 4 calls") can be overridden by the model or by a confusing conversation. A code-based check cannot.
- **Test:** A fake model that never stops asking for tools is stopped after exactly 4 AI calls.

## How Each Requirement Will Be Tested

| Requirement | Test |
|---|---|
| FR1: Privacy guard | `test_the_guard_refuses_another_employees_id` with E012, e012, E013; `test_the_guard_lets_through_no_id_or_the_askers_own` with the asker's own ID |
| FR2: Agentic loop | `test_the_agent_calls_the_tool_then_answers` checks the reply, ai_calls count, and that the tool ran |
| FR3: Cost limit | `test_the_agent_stops_after_four_ai_calls` with a model that requests tools 100 times |
| FR4: Step tracking | `test_the_steps_are_in_the_order_they_happened` checks the steps list is `["ai", "tool", "ai"]` |
| FR5: Usage tracking | `test_the_tokens_are_added_up` checks the summed token counts |
| FR6: Tool results | `test_the_agent_calls_the_tool_then_answers` checks tool_results contains the claims data |
| GR1: Privacy before AI | `test_a_refused_message_makes_no_ai_call_and_no_tool_call` checks the fake model's call count is 0 |
| GR2: Cost limit in routing | `test_the_agent_stops_after_four_ai_calls` checks `model.calls <= 4` |

The module is done when all tests in `tests/test_module3b.py` pass, plus the four manual checks with ask.py and check.py listed in the success criteria.
