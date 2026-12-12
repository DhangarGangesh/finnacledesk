# Test Report - Module 1

## Unit Tests

**Command:** `uv run pytest tests/test_module1.py`

**Result:** All tests passed (live test skipped as expected)

```
......s                                                                  [100%]
6 passed, 1 skipped in 4.79s
```

**Tests verified:**
- ✅ `test_it_returns_the_answer` - Returns the answer text from Gemini
- ✅ `test_it_returns_the_real_token_counts` - Returns real token counts (12 input, 5 output, 17 total)
- ✅ `test_it_sends_the_question_and_the_instruction` - Sends model name, message text, and system instruction correctly
- ✅ `test_it_reports_how_long_the_call_took` - Reports duration as a number >= 0
- ✅ `test_a_failure_is_retried` - Retries once on failure, succeeds on second attempt (2 calls made)
- ✅ `test_it_gives_up_after_three_attempts` - Makes exactly 3 attempts before raising GeminiAPIError
- ⊘ `test_live_gemini_answers` - Skipped (runs only with RUN_LIVE=1)

---

## CLI Test with Real API

**Command:** `uv run ask.py "What is FinnacleDesk?" --as E012`

**Result:** SUCCESS - Reply received with real token counts

**Output (usage section):**
```json
"usage": {
  "ai_calls": 1,
  "input_tokens": 44,
  "output_tokens": 38,
  "total_tokens": 82,
  "seconds": 2.48
}
```

**Verification:**
- ✅ Reply text: "I am FinnacleDesk, the FinWorks employee service desk assistant..."
- ✅ Input tokens: 44 (greater than 0)
- ✅ Output tokens: 38 (greater than 0)
- ✅ Total tokens: 82 (greater than 0)
- ✅ Duration: 2.48 seconds (measured)

---

## Full System Check

**Command:** `uv run check.py`

**Result:** All checks PASS

```
Results: 7/7 checks passed

✓ All checks passed! FinnacleDesk is ready to use.
```

**Checks verified:**
- ✅ PASS: All .env settings have values
- ✅ PASS: GET / returns the chat page
- ✅ PASS: GET /api/employees returns staff list
- ✅ PASS: POST /api/chat returns reply, steps, usage
- ✅ PASS: Gemini answers test question
- ✅ PASS: LangSmith tracing is configured
- ✅ PASS: handle() returns a reply

---

## Summary

All three test suites pass:
1. **Unit tests:** 6/6 passed (live test skipped as intended)
2. **Real API test:** Returned reply with token counts: 44 input + 38 output = 82 total
3. **System check:** 7/7 checks passed

The `call_gemini()` function successfully:
- Calls Gemini's API with the correct parameters
- Returns real token counts read from the response
- Measures call duration including retries
- Retries on failure (up to 3 attempts, waiting 1s and 2s)
- Raises GeminiAPIError after all retries exhausted
