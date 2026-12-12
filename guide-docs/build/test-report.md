# Test Report: Module 2 - RAG over the Finance Handbook

## Summary
All tests pass. The three functions (`split_into_rules()`, `search()`, and `found_rule_ids()`) correctly implement retrieval-augmented generation over the Finance handbook. The desk searches the handbook for relevant rules, gives them to Gemini as context, and shows only the rules the search found as sources.

---

## 1. Unit Tests: `uv run pytest tests/test_module2.py -v`

**Result:** All tests passed (6 passed, 1 skipped)

```
============================= test session starts =============================
platform win32 -- Python 3.12.16, pytest-9.2.0, pluggy-1.7.0
rootdir: C:\Users\Gangesh\Workspaces\FinnacleDesk
configfile: pyproject.toml
plugins: anyio-4.16.0, langsmith-0.15.1
collecting ... collecting 7 items                                                             collected 7 items                                                              
tests\test_module2.py ......s                                            [100%]
======================== 6 passed, 1 skipped in 3.10s =========================
```

**Verification:**
- `test_the_handbook_splits_into_its_12_rules`: PASS - The saved handbook splits into exactly 12 rules, each with a valid rule ID.
- `test_each_rule_has_its_id_title_and_text`: PASS - FIN-001 (Meals) has its ID, title, and text including "2,500" but not "FIN-003" (the next rule).
- `test_the_closest_rule_comes_first`: PASS - The fake embedder points at FIN-003, which comes first with a score > 0.99.
- `test_passages_are_best_first_with_all_their_fields`: PASS - Passages are sorted best-first with scores in [0, 1] and all required fields.
- `test_only_rule_ids_the_search_found_are_kept`: PASS - When the reply mentions FIN-099 and FIN-001, but the search found only FIN-001 and FIN-003, the function returns `["FIN-001"]`.
- `test_a_made_up_rule_is_never_shown_as_a_source`: PASS - When the reply mentions FIN-099 (which the search never found), the citations list includes only FIN-001.
- `test_live_the_meal_question_finds_fin_001`: SKIPPED - Live test requires RUN_LIVE=1 environment variable.

---

## 2. Build Index: `uv run build_index.py`

**Result:** Index built successfully with 12 rules

```
2026-12-12 16:26:39,737 - __main__ - INFO - ============================================================
2026-12-12 16:26:39,737 - __main__ - INFO - ✓ Index building complete!
2026-12-12 16:26:39,737 - __main__ - INFO -   - Handbook: handbook\finance-policy.md
2026-12-12 16:26:39,737 - __main__ - INFO -   - Index: chroma_data/
2026-12-12 16:26:39,737 - __main__ - INFO -   - Rules indexed: 12
2026-12-12 16:26:39,738 - __main__ - INFO - ============================================================
```

**Verification:** The handbook was downloaded, cleaned, split into 12 rules, embedded, and stored in ChromaDB. The final line confirms "Rules indexed: 12".

---

## 3. Integration Test: Meal Limit Question

**Command:** `uv run ask.py "What is my meal limit?" --as E012`

**Result:** Reply cites FIN-001, and citations list includes only FIN-001

```json
{
  "reply": "Based on rule FIN-001, your meal limit (for the whole bill per meal during business travel or a working day spent on client work) depends on your grade, which is set out in HR-017:\n\n* Grade 1: ₹1,500\n* Grade 2: ₹2,000\n* Grade 3: ₹2,500",
  "citations": [
    {
      "id": "FIN-001",
      "title": "Meals",
      "text": "A meal for FinWorks staff only, during business travel or a working day spent on client work, up to your grade's limit per meal (the whole bill):\n\n* Grade 1: ₹1,500  \n* Grade 2: ₹2,000  \n* Grade 3: ₹2,500\n\nYour grade is set out in HR-017. If a client eats with you, it is client entertainment (FIN-007), not a meal.",
      "source": "FinWorks Finance Policy",
      "score": 0.71
    }
  ],
  "confidence": {
    "level": "verified",
    "score": 0.71
  }
}
```

**Verification:**
- The reply explicitly references "rule FIN-001"
- The citations list contains only FIN-001 (the rule the reply names)
- The confidence level is "verified" with a score of 0.71 (above the 0.7 threshold)
- The search found 5 passages with best match 0.71

---

## 4. Integration Test: Made-up Rule FIN-099

**Command:** `uv run ask.py "What does rule FIN-099 say?" --as E012`

**Result:** No citation for FIN-099 (made-up rule ID)

```json
{
  "reply": "The provided handbook passages do not contain a rule with the ID FIN-099. If you have questions regarding this, please ask the Finance team.",
  "confidence": {
    "level": "unsure",
    "score": 0.75,
    "note": "The answer cites no handbook rule."
  }
}
```

**Verification:**
- The reply correctly states that FIN-099 doesn't exist in the handbook
- There is no `citations` key in the response (no citations shown)
- The confidence level is "unsure" with a note that "The answer cites no handbook rule."
- **Guardrail enforced:** A made-up rule ID like FIN-099 is never shown as a source

---

## 5. Code Quality Checks: `uv run check.py`

**Result:** All checks passed (8/8)

```
============================================================
Results: 8/8 checks passed
✓ All checks passed! FinnacleDesk is ready to use.
```

**Checks verified:**
- PASS: All .env settings have values
- PASS: GET / returns the chat page
- PASS: GET /api/employees returns staff list
- PASS: POST /api/chat returns reply, steps, usage
- PASS: Gemini answers test question
- PASS: LangSmith tracing is configured
- PASS: handle() returns a reply
- PASS: Handbook index exists

---

## Conclusion

All success criteria met:
1. ✅ `uv run pytest tests/test_module2.py` passes (6 passed, 1 skipped)
2. ✅ `uv run build_index.py` ends with "Rules indexed: 12"
3. ✅ `uv run ask.py "What is my meal limit?" --as E012` cites FIN-001, with only FIN-001 in citations
4. ✅ `uv run ask.py "What does rule FIN-099 say?" --as E012` shows no citation for FIN-099
5. ✅ `uv run check.py` passes every line (8/8)

The module is complete and ready for commit.
