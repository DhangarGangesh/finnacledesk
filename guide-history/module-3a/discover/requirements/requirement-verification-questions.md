# Requirements Verification Questions - Module 3a

## Q1: CSV reading approach
When reading `data/expense_claims.csv`, should the tool use:
- **A. Python's csv.DictReader** (simple, standard library)
- B. pandas (more features, extra dependency)
- C. A custom parser
- D. Other (please describe)

**Recommended: A** - The file is small and straightforward; csv.DictReader is sufficient and already in the standard library.

[Answer]:**A. Python's csv.DictReader** (simple, standard library)

---

## Q2: Error handling for missing CSV file
If `data/expense_claims.csv` doesn't exist, the tool should:
- **A. Raise an error that stops the tool call**
- B. Return an empty list
- C. Log a warning and return empty list
- D. Other (please describe)

**Recommended: A** - A missing data file indicates a setup problem that should be fixed, not hidden.

[Answer]:**A. Raise an error that stops the tool call**

---

## Q3: Date sorting
The requirement says "newest first". The CSV has two date columns: `expense_date` (when the expense happened) and `submitted_on` (when the claim was filed). Which should control the sort order?
- **A. expense_date** (the expense itself)
- B. submitted_on (when it was claimed)
- C. Either, as long as it's consistent
- D. Other (please describe)

**Recommended: B** - Submitted date reflects when the employee took action and is more relevant to tracking claims.

[Answer]:**A. expense_date** (the expense itself)

---

## Q4: Amount field format
The CSV shows amounts like `650` and `4200`. Should the tool return them as:
- **A. Integers** (650, 4200)
- B. Floats with two decimals** (650.00, 4200.00)
- C. Strings** ("650", "4200")
- D. Other (please describe)

**Recommended: A** - The test file doesn't specify format, the CSV has integers, and rupee amounts in this dataset have no decimal portion.

[Answer]:**A. Integers** (650, 4200)

---

## Q5: Logging detail
When the tool is called, what should be logged to stderr?
- **A. Only the asker_id** ("get_my_expense_claims called by E017")
- B. Asker and count of claims returned ("get_my_expense_claims called by E017, returning 1 claim")
- C. No logging (keep it silent)
- D. Other (please describe)

**Recommended: A** - Matches the existing `search_handbook` pattern and provides audit trail without noise.

[Answer]:**A. Only the asker_id** ("get_my_expense_claims called by E017")

---

## Q6: Fields to return
The test expects these 8 fields: claim_id, employee_id, expense_date, vendor, category, amount, status, submitted_on. Should the tool also include `decided_by`?
- **A. Return only the 8 fields the test checks**
- B. Return all 9 fields from the CSV (including decided_by)
- C. Let me decide which fields make sense
- D. Other (please describe)

**Recommended: B** - The test checks for 8 fields but doesn't forbid extra fields. `decided_by` is useful context (shows who approved the claim).

[Answer]:B. Return all 9 fields from the CSV (including decided_by)

---

## Assumptions

I'm assuming:
1. The CSV file format is stable and always has the header row shown in the given file.
2. An employee with no claims should get an empty list `[]`, not an error.
3. The tool should return all claims for the asker, with no limit on count.
4. Date strings in the CSV are already in YYYY-MM-DD format and don't need parsing or reformatting.
5. The `employee_id` in the CSV matches the `asker_id` from the context exactly (same format, same case).

Please confirm these assumptions or correct any that are wrong.

