# Requirement Verification Questions - Module 1

## Question 1: Error Handling on Retry Exhaustion
When all 3 retry attempts fail, what message should `GeminiAPIError` contain?

**Options:**
- A) The full technical error from Gemini's API (Recommended)
- B) A generic message like "Gemini API failed after 3 attempts"
- C) The message from the last failed attempt only
- D) Other (please describe)

**Why A is recommended:** Preserving the technical error helps with debugging, and `handler.py` already converts it to a user-friendly message.

[Answer]: A) The full technical error from Gemini's API (Recommended)

---

## Question 2: Response Text Handling
If Gemini's response has no text (empty or missing), what should the "reply" field contain?

**Options:**
- A) An empty string "" (Recommended)
- B) A fallback message like "No response from AI"
- C) Raise an error
- D) Other (please describe)

**Why A is recommended:** The docstring specifies `""` if there is no text, keeping the function focused on what Gemini returns.

[Answer]: A) An empty string "" (Recommended)

---

## Question 3: Timing Measurement Scope
What should the "duration" field include?

**Options:**
- A) Only the final successful API call time (Recommended)
- B) The total time including all retry attempts and waits
- C) Only the network request time, excluding Python processing
- D) Other (please describe)

**Why B is recommended:** Total time (including retries and waits) gives a true picture of how long the user waited for an answer, which is what matters for performance monitoring.

[Answer]: B) The total time including all retry attempts and waits
---

## Question 4: Retry Trigger Conditions
Which errors should trigger a retry?

**Options:**
- A) Any exception from the Gemini API call (Recommended)
- B) Only network errors (timeout, connection refused)
- C) Only specific HTTP status codes (503, 429)
- D) Other (please describe)

**Why A is recommended:** Tenacity's default retry behavior catches all exceptions unless told otherwise, and the tests expect retries on generic RuntimeError. This keeps the implementation simple and robust.

[Answer]: A)   Any error from the call. Make at most 3 attempts in all, waiting 1 second and then 2 seconds between them.

---

## Assumptions

1. **Library versions are correct:** The task says to check PyPI if I think a version is wrong. I've verified that `pyproject.toml` uses reasonable dependencies without strict version pins (except pytest), which is appropriate for a learning project.

2. **Token count field names:** I'm reading `usage_metadata.prompt_token_count`, `candidates_token_count`, and `total_token_count` from Gemini's response, then mapping them to the dict keys `input_tokens`, `output_tokens`, and `total_tokens` as shown in `handler.py`.

3. **The `@traceable` decorator works as-is:** The decorator is already in place and configured to read from the dict's `usage_metadata` field, so my return dict must include that exact key.

4. **No conversation history yet:** The docstring and tests show `call_gemini()` takes just `message_text` and `system_instruction`. Module 1 is single-turn only; history comes later.

5. **Environment variable is set:** The function assumes `GEMINI_API_KEY` exists in `.env`. If it's missing, the error will surface when creating the client, which is acceptable for this module.
