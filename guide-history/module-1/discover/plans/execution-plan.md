# Execution Plan - Module 1

## Files to Change

### 1. `gemini_client.py`
**What changes:** Fill in the body of `call_gemini(message_text, system_instruction)` function.

**Current state:** The function raises `NotImplementedError`. All imports, the `MODEL_NAME` constant, `GeminiAPIError` class, and the `@traceable` decorator are already in place.

**Changes:**
- Add timing measurement (start time before the call, end time after)
- Create a Gemini client with the API key from environment
- Call `client.models.generate_content()` with the model name, message text, and system instruction config
- Extract the reply text from the response (or empty string if none)
- Extract token counts from `response.usage_metadata` (prompt_token_count, candidates_token_count, total_token_count)
- Return a dict with `reply`, `usage_metadata`, and `duration`
- Add retry decorator with 3 attempts total, waiting 1s then 2s between attempts
- Catch all exceptions after 3 failures and raise `GeminiAPIError` with the error message

**Lines affected:** Approximately lines 32-43 (the function body only)

---

## Files NOT Changing

The following files are given and work correctly. They will not be modified:

- `handler.py` - already handles the response dict and converts `GeminiAPIError` to friendly messages
- `main.py` - web server
- `ask.py` - CLI tool
- `check.py` - validation script
- `ui/` - web interface files
- `tests/test_module1.py` - locked test file
- `pyproject.toml` - dependency versions stay as specified
- `.env` - environment variables (never read this file directly in code)

---

## Tests to Run

### 1. Unit tests
**Command:** `uv run pytest tests/test_module1.py`

**What it checks:**
- Returns the answer text from Gemini
- Returns real token counts (not invented)
- Sends the question and system instruction correctly
- Measures call duration
- Retries on failure
- Gives up after exactly 3 attempts
- (Live test skipped unless RUN_LIVE=1)

**Expected:** All tests pass except the live test which is skipped.

---

### 2. CLI test with real API
**Command:** `uv run ask.py "What is FinnacleDesk?" --as E012`

**What it checks:** The function works with the real Gemini API and returns a reply with token counts > 0.

**Expected:** JSON output with a reply, steps showing "Asked Gemini", and usage showing input_tokens, output_tokens, total_tokens all > 0.

---

### 3. Full system check
**Command:** `uv run check.py`

**What it checks:** All system components including environment settings, endpoints, Gemini API, LangSmith tracing, and handler function.

**Expected:** 7/7 checks passed.

---

## What I Will NOT Do

- Change any files other than `gemini_client.py`
- Modify the `@traceable` decorator or its parameters
- Add new dependencies to `pyproject.toml`
- Create helper functions outside of `call_gemini()` (all logic stays in the one function)
- Change the function signature or return value structure
- Add logging of the API key
- Modify the locked test file `tests/test_module1.py`

---

## Implementation Order

1. Add timing wrapper (start/end time)
2. Create Gemini client inside the function
3. Call the API with model, contents, and config
4. Extract reply text and token counts from response
5. Build and return the result dict
6. Add the tenacity retry decorator with the specified parameters
7. Add exception handling to raise `GeminiAPIError` after retries exhausted
8. Run the tests to verify

This is one unit of work: implementing the `call_gemini()` function body with retry logic.
