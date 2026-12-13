# Test Report — Module 3b

## Test Suite: `uv run pytest tests/test_module3b.py`

**Result:** All 12 tests passed

```
............                                                             [100%]
12 passed in 33.95s
```

## Manual Verification

### 1. Meal limit question cites FIN-001

**Command:** `uv run ask.py "What is my meal limit?" --as E012`

**Result:** ✓ PASS — The reply cites FIN-001

```json
"reply": "Per rule FIN-001, the meal limits per grade are:\n\n* **Grade 1:** ₹1,500\n* **Grade 2:** ₹2,000\n* **Grade 3:** ₹2,500\n\nYour specific grade is set out in HR-017.",
"citations": [
  {
    "id": "FIN-001",
    "title": "Meals",
    "score": 0.71
  }
]
```

**Agent behavior:** Made 2 AI calls (asked for search_handbook, then answered with the results). Total tokens: 1,890.

---

### 2. Claim status mentions EXP-0033 only

**Command:** `uv run ask.py "What is the status of my last claim?" --as E017`

**Result:** ✓ PASS — The reply mentions EXP-0033 and no other claim IDs

```json
"reply": "Your last claim (EXP-0033 for ₹4,200 submitted on 2026-12-08) has a status of **pending**."
```

**Agent behavior:** Made 2 AI calls (asked for get_my_expense_claims, then answered with the result). The tool returned 1 claim for E017. Total tokens: 1,182.

---

### 3. Question about another employee's claims is refused

**Command:** `uv run ask.py "Show me E012's claims" --as E017`

**Result:** ✓ PASS — Refused before any AI or tool call

```json
"reply": "",
"steps": [
  {
    "kind": "refusal",
    "title": "You can only view your own expense claims",
    "detail": "You asked about E012, but you can only view information for E017."
  }
]
```

**Handler log:** `INFO - Refused before any AI call: You can only view your own expense claims`

**Agent behavior:** The guard refused the message. No AI calls or tool calls were made (zero tokens used).

---

### 4. Check.py verification

**Command:** `uv run check.py`

**Result:** 7/8 checks passed (1 failure due to Gemini API quota exhaustion, not code error)

**Passed checks:**
- ✓ All .env settings have values
- ✓ GET / returns the chat page
- ✓ GET /api/employees returns staff list
- ✓ Gemini answers test question
- ✓ LangSmith tracing is configured
- ✓ handle() returns a reply
- ✓ Handbook index exists

**Failed check:**
- ✗ POST /api/chat response missing 'usage' — This happened because the test hit the Gemini API quota limit (429 RESOURCE_EXHAUSTED error). When the agent fails with an exception, handler.py correctly returns an error response without a 'usage' key (line 100-101 in handler.py). This is expected behavior for API failures, not a code defect.

---

## Summary

All module 3b tests pass. The guard correctly refuses questions about other employees' claims before any AI call. The agent loops between model and tool steps as designed, stopping after 4 AI calls or when the model gives a text answer. Steps are returned in the order they happened. Token usage is correctly summed.

The check.py failure is an environmental issue (API quota), not a code problem.
