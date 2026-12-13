# Execution Plan - Module 4

## Files to Change

### claim_rules.py
Replace the `raise NotImplementedError` in `decide_claim()` with the implementation of three business rules.

**What changes:**
- Parse the expense date from string to `datetime.date`
- Implement FIN-001: check claim amount against meal limit for the employee's grade
- Implement FIN-003: check that expense is at most 30 days old using date arithmetic
- Implement FIN-008: build a set of (normalized_vendor, date) pairs from earlier_claims and check for duplicates
- Build the checks list with one entry per rule showing what was compared and the pass/fail result
- Determine decision and decided_by based on which rules passed or failed
- Return the structured result dictionary

**Helper function to add:**
- `_normalize_vendor(vendor: str) -> str`: lowercase the vendor name and collapse multiple spaces to one, to handle matching "Cafe  Aroma " with "CAFE AROMA"

## Tests to Run

### Module 4 tests
`uv run pytest tests/test_module4.py` - must pass all 11 tests that check the three rules, edge cases, and return structure.

### All tests
`uv run pytest` - must pass all tests including earlier modules to ensure nothing broke.

### Integration test
`uv run ask.py --receipt receipts/RC-14.png --as E012` followed by `uv run ask.py "Yes, file it" --as E012` - must show "Approved automatically (AUTO-001)" to prove the full flow works.

### Code quality
`uv run check.py` - must pass all checks (ruff format, ruff check, pyright).

## What Will Not Be Done

- No changes to `claim_decision.py`, `receipt_reader.py`, `receipt_flow.py`, `claims_store.py`, `handler.py`, or any other given files
- No changes to `tests/test_module4.py` (the locked test file)
- No new features beyond the three required rules
- No optimization beyond the required set-based duplicate lookup

## Order of Work

1. Write the `_normalize_vendor()` helper function
2. Write the FIN-001 meal limit check logic
3. Write the FIN-003 deadline check logic  
4. Write the FIN-008 duplicate check logic with set-based lookup
5. Build the checks list with descriptive "checked" fields
6. Implement the decision logic (approved/refused/manager_review)
7. Run the tests and fix any failures
8. Run the integration test and code quality checks
