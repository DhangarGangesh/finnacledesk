# Execution Plan — Module 3b

## Files to Change

### 1. `guard.py`
**What:** Implement `refusal_for(text, asker_id)` to find staff IDs in the message and refuse if any ID other than the asker's is found.

**How:**
- Use regex `\b[Ee]\d{3,4}\b` to find all staff IDs in the text
- Normalize them to uppercase for comparison
- If any found ID doesn't match the asker's ID, return `{"title": "You can only view your own expense claims", "reason": "You asked about <ID>, but you can only view information for <asker_id>."}`
- Otherwise return None

### 2. `agent.py`
**What:** Implement `answer(session, text, asker_id)` as a LangGraph StateGraph with model and tool nodes, plus a routing edge.

**How:**
- Define state as a TypedDict with: conversation (list of Content), tools (list), asker_id (str), ai_calls (int), steps (list), tool_results (list), input_tokens/output_tokens/total_tokens (int), reply (str)
- **Model node:** Call `call_model()` with the conversation and tools, increment ai_calls, add usage to totals, append ai_step() to steps, append the model's Content to conversation, save the reply text
- **Tool node:** For each tool call from the last model message, call `call_tool()`, collect results, append tool_step() for each, save to tool_results, append `tool_reply()` to conversation
- **Routing edge:** After model node, if tool_calls exist and ai_calls < 4, go to tool node. Otherwise go to END. After tool node, go back to model node.
- Return the state's reply, steps, ai_calls, tokens, and tool_results

## Tests to Write
No new tests needed — all tests are in the locked `tests/test_module3b.py`.

## What This Plan Does NOT Include
- Conversation memory across messages (each message starts fresh)
- Asking clarifying questions back to the user
- A YAML allow-list for approved questions
- Multi-turn conversations (the full build has these; they're not part of this module)

## Verification Steps
After writing the code:
1. Run `uv run pytest tests/test_module3b.py` — all tests must pass
2. Run `uv run ask.py "What is my meal limit?" --as E012` — should cite FIN-001
3. Run `uv run ask.py "What is the status of my last claim?" --as E017` — should mention EXP-0033
4. Run `uv run ask.py "Show me E012's claims" --as E017` — should be refused with no AI or tool calls
5. Run `uv run check.py` — all checks must pass
