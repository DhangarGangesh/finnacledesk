# Requirements - Module 4: decide_claim()

## Goal
Fill in `decide_claim()` in `claim_rules.py` to enforce three financial control rules that decide whether an expense claim is approved automatically, sent to a manager, or refused. The function must be pure Python with no AI calls, no file access, no database queries, and no system clock — everything it needs arrives as arguments, making it straightforward to test and impossible to fool with malicious input.

## Functional Requirements

### FR1: Meal limit check (FIN-001)
The function checks the claim amount against the meal limit for the employee's grade. Grade limits are: Grade 1 = ₹1,500, Grade 2 = ₹2,000, Grade 3 = ₹2,500. A claim at or under the limit passes. A claim over the limit, or a grade with no known limit, results in manager review (never approval).

**Test:** Test with amount ₹2,500 for grade 3 (passes), ₹2,501 for grade 3 (manager review), ₹1,800 for grade 1 (manager review), empty grade (manager review).

### FR2: Deadline check (FIN-003)
The function checks that the expense date is at most 30 days before today. Dates are compared as `datetime.date` objects, never as text. An expense exactly 30 days old passes; 31 days old is refused with `decided_by` "FIN-003".

**Test:** Test with expense_date 30 days before today (passes), 31 days before today (refused by FIN-003).

### FR3: Duplicate check (FIN-008)
The function checks whether this employee has an earlier claim with the same vendor and date. Vendors match ignoring case and extra spaces: "Cafe  Aroma " matches "CAFE AROMA". The function builds a set of (normalized_vendor, date) pairs once from `earlier_claims`, so each check is a single set lookup. A duplicate is refused with `decided_by` "FIN-008".

**Test:** Test with an earlier claim matching vendor and date (refused by FIN-008), same vendor but different date (passes).

### FR4: Check order and refusal priority
The function runs checks in this order: FIN-001, FIN-003, FIN-008. If multiple rules fail, the first refusal wins. When both duplicate and deadline fail, `decided_by` is "FIN-008" because duplicate is checked after deadline but wins in priority (the duplicate check runs last, and if it fails, its refusal is returned).

**Test:** Test with a claim that is both a duplicate and past the deadline (decided_by "FIN-008").

### FR5: Return structure
The function returns `{"decision": ..., "decided_by": ..., "checks": [...]}` where:
- `decision` is "approved" (all rules pass), "refused" (deadline or duplicate), or "manager_review" (over limit, unknown grade, or other unclear cases)
- `decided_by` is "AUTO-001" (approved), "FIN-003" or "FIN-008" (refused), or "" (manager review)
- `checks` is a list with exactly three items, one per rule, in order, each with `rule_id`, `name`, `checked` (what was compared), and `passed` (boolean)

**Test:** Test that all three checks appear in the result, and each has a non-empty `checked` field.

## Guardrails

### G1: Pure function
`decide_claim()` makes no AI calls, opens no files, queries no database, and reads no system clock. All inputs arrive as arguments. This isolation means the function cannot be manipulated by external state or by text in a receipt that tries to give orders like "pre-approved" or "pay now".

**How enforced:** The function signature takes `claim`, `rules`, `earlier_claims`, and `today` as arguments. The implementation uses only these arguments and Python's standard library for date parsing and string normalization. No imports of AI libraries, file I/O, database connectors, or time modules that read the clock.

**Test:** Unit tests in `test_module4.py` call the function directly with fixed arguments and no environment setup, proving it needs nothing external.

### G2: Anything unclear goes to manager review
If the function cannot clearly approve a claim (for example, the grade has no limit in the rules, or the amount exceeds the limit), the decision is "manager_review" with `decided_by` "", never "approved". This ensures a human reviews edge cases rather than the system auto-approving something questionable.

**How enforced:** The logic only sets `decision` to "approved" when all three rules pass. Any rule that fails or returns an unclear result (like a missing grade) triggers "manager_review" or "refused".

**Test:** Test with an unknown grade (manager review), test with amount over the limit (manager review).

### G3: Refusals always stand
Once a claim is refused by FIN-003 (deadline) or FIN-008 (duplicate), that decision is final. The calling code in `claim_decision.py` never overrides a refusal; it only adds more guardrails that might downgrade an approval to manager review.

**How enforced:** `decide_claim()` returns "refused" with a specific `decided_by` rule ID. The structure of the return value makes the refusal reason explicit and traceable.

**Test:** Test that a refused claim has `decision` "refused" and a specific `decided_by` value, which remains unchanged through the full flow.

## Changes Required

**File:** `claim_rules.py`  
**Function:** `decide_claim(claim, rules, earlier_claims, today)`

1. Parse `claim["expense_date"]` to a `datetime.date` object
2. Check FIN-001: compare `claim["amount"]` to `rules["meal_limit"].get(claim["grade"])`; if no limit or over limit, prepare for manager review; if at or under, the check passes
3. Check FIN-003: calculate `(today - expense_date).days`; if <= `rules["max_age_days"]`, the check passes; if > 30, prepare to refuse with "FIN-003"
4. Build a set of (normalized_vendor, expense_date) pairs from `earlier_claims`, normalizing each vendor by lowercasing and collapsing spaces
5. Check FIN-008: normalize `claim["vendor"]` and check if `(normalized_vendor, claim["expense_date"])` is in the set; if yes, refuse with "FIN-008"
6. Build the `checks` list with one entry per rule showing what was compared and whether it passed
7. Determine `decision` and `decided_by`: "refused" if FIN-003 or FIN-008 failed (duplicate wins if both fail), "approved" with "AUTO-001" if all passed, otherwise "manager_review" with ""
8. Return the dictionary with `decision`, `decided_by`, and `checks`

## Success Criteria

All must show real output from commands run just before reporting:

1. `uv run pytest tests/test_module4.py` passes all tests
2. `uv run pytest` passes all tests including earlier modules
3. `uv run ask.py --receipt receipts/RC-14.png --as E012` then `uv run ask.py "Yes, file it" --as E012` returns "Approved automatically (AUTO-001)"
4. `uv run check.py` passes every line
