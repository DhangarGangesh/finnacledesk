# Requirements - Module 1: The Gemini Call

## Goal
Fill the body of `call_gemini(message_text, system_instruction)` in `gemini_client.py` so FinnacleDesk can reliably ask Gemini questions and accurately report the token usage for each answer.

## Functional Requirements

### FR1: Call Gemini's API
The function must create a Gemini client using the API key from the environment variable `GEMINI_API_KEY`, then call `generate_content()` with:
- `model=MODEL_NAME` (the model name constant already defined)
- `contents=message_text` (the user's question)
- `config=types.GenerateContentConfig(system_instruction=system_instruction)` (the system instruction that tells Gemini it's a help desk)

**Test:** `test_it_sends_the_question_and_the_instruction` verifies the function passes the model name, message text, and system instruction correctly.

---

### FR2: Return the answer text
The function must extract the answer from Gemini's response and return it in a dict with key `"reply"`. If the response has no text, return an empty string `""`.

**Test:** `test_it_returns_the_answer` checks that the reply field contains the text from Gemini's response.

---

### FR3: Return real token counts
The function must read three token counts from the response's `usage_metadata` field:
- `prompt_token_count` → returned as `"input_tokens"`
- `candidates_token_count` → returned as `"output_tokens"`  
- `total_token_count` → returned as `"total_tokens"`

These counts go into a nested dict under the key `"usage_metadata"`. Never estimate or invent these numbers; they determine the cost shown to the user and sent to LangSmith.

**Test:** `test_it_returns_the_real_token_counts` verifies the token counts are read from the response, not made up.

---

### FR4: Measure call duration
The function must measure how long the entire call takes (including any retries and waits) in seconds, and return it as `"duration"` in the dict.

**Test:** `test_it_reports_how_long_the_call_took` checks that duration is a number >= 0.

---

### FR5: Retry on failure
If the API call fails, the function must retry. Make at most 3 attempts in all, waiting 1 second before the second attempt and 2 seconds before the third attempt. Any exception from the API call should trigger a retry.

**Test:** `test_a_failure_is_retried` checks that one failure leads to a second attempt that succeeds.

---

### FR6: Raise GeminiAPIError after 3 failures
If all 3 attempts fail, the function must raise `GeminiAPIError` with the technical error message from the last failed attempt. The handler will convert this to a friendly message for the user.

**Test:** `test_it_gives_up_after_three_attempts` verifies exactly 3 attempts are made before giving up.

---

## Guardrails

### G1: API key stays in .env
The API key must be read from the environment variable only. It must never be printed, logged, or written to any file. This prevents accidental exposure in logs or version control.

**How code enforces it:** The key is passed directly from `os.getenv("GEMINI_API_KEY")` to the client constructor with no intermediate logging or printing.

**Test:** Manual inspection during code review. The key check at Finish stage scans staged files for leaked keys.

---

### G2: Keep library versions as specified
The `pyproject.toml` versions and the `@traceable` decorator must remain unchanged. These are part of the given setup and work correctly as-is.

**How code enforces it:** Only the body of `call_gemini()` changes; no other files are modified.

**Test:** Manual inspection during code review and execution plan check.

---

## Summary
This module implements one focused piece: a reliable AI call that retries on failure (up to 3 attempts, waiting 1s and 2s between them), reads real token counts from the response, and measures total duration. The function returns a dict with `reply`, `usage_metadata`, and `duration`. After 3 failures, it raises `GeminiAPIError` with the technical error message.
