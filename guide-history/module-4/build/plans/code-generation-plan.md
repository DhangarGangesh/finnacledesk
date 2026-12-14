# Code Generation Plan - Module 4

## Steps

### Step 1: Add the vendor normalization helper function
- [x] Write `_normalize_vendor(vendor: str) -> str` that lowercases the vendor string and collapses runs of whitespace to single spaces using `re.sub(r"\s+", " ", vendor.strip()).lower()`

### Step 2: Parse the expense date
- [x] Inside `decide_claim()`, parse `claim["expense_date"]` from string to `datetime.date` using `date.fromisoformat()`
- [x] Store as `expense_date` variable for use in checks

### Step 3: Implement FIN-001 meal limit check
- [x] Get the grade from `claim["grade"]`
- [x] Look up the limit from `rules["meal_limit"].get(grade)`
- [x] If the limit exists and `claim["amount"]` is at or under it, the check passes
- [x] If no limit exists or amount is over, the check fails
- [x] Build the check dict with `rule_id="FIN-001"`, `name="Meal limit for grade"`, `checked=` description showing amount, grade, and limit (or "no limit" if missing), `passed=` boolean

### Step 4: Implement FIN-003 deadline check
- [x] Calculate age in days: `(today - expense_date).days`
- [x] Get max age from `rules["max_age_days"]`
- [x] If age <= max_age_days, the check passes; otherwise it fails
- [x] Build the check dict with `rule_id="FIN-003"`, `name="Within 30-day deadline"`, `checked=` description showing expense date, today's date, and age in days, `passed=` boolean

### Step 5: Implement FIN-008 duplicate check
- [x] Build a set of (normalized_vendor, expense_date_string) tuples from `earlier_claims` using `{(_normalize_vendor(c["vendor"]), c["expense_date"]) for c in earlier_claims}`
- [x] Normalize the current claim's vendor
- [x] Check if `(normalized_current_vendor, claim["expense_date"])` is in the set
- [x] If in the set, the check fails (duplicate); otherwise it passes
- [x] Build the check dict with `rule_id="FIN-008"`, `name="Not a duplicate"`, `checked=` description showing vendor and date, plus whether a match was found, `passed=` boolean

### Step 6: Build the checks list
- [x] Create `checks = []` list containing the three check dicts from steps 3, 4, and 5 in that order

### Step 7: Determine decision and decided_by
- [x] If FIN-008 check failed (duplicate), set `decision="refused"` and `decided_by="FIN-008"`
- [x] Else if FIN-003 check failed (deadline), set `decision="refused"` and `decided_by="FIN-003"`
- [x] Else if FIN-001 check passed (and both FIN-003 and FIN-008 passed), set `decision="approved"` and `decided_by="AUTO-001"`
- [x] Else (FIN-001 failed or no limit), set `decision="manager_review"` and `decided_by=""`

### Step 8: Return the result dictionary
- [x] Return `{"decision": decision, "decided_by": decided_by, "checks": checks}`

### Step 9: Run the module 4 tests
- [x] Run `uv run pytest tests/test_module4.py` and verify all tests pass
- [x] If any test fails, read the failure message, understand what's wrong, and fix the logic

### Step 10: Run all tests
- [x] Run `uv run pytest` and verify all tests including earlier modules pass

### Step 11: Run the integration test
- [x] Run `uv run ask.py --receipt receipts/RC-14.png --as E012`
- [x] Run `uv run ask.py "Yes, file it" --as E012`
- [x] Verify the response shows "Approved automatically (AUTO-001)"

### Step 12: Run code quality checks
- [x] Run `uv run check.py` and verify all lines pass (format, lint, type checking)
- [x] Fix any issues reported
