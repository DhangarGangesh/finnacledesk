# Requirements Verification Questions - Module 4

## Question 1: Vendor normalization for duplicate detection
When comparing vendors to find duplicates, should the normalization be case-insensitive only, or also handle extra spaces within the vendor name?

A. Case-insensitive only (e.g., "Cafe Aroma" matches "CAFE AROMA" but not "Cafe  Aroma" with two spaces)  
B. Case-insensitive and collapse multiple spaces to one (e.g., "Cafe  Aroma" matches "CAFE AROMA")  
C. Exact match only (vendor names must be identical character-by-character)  
D. Other (please describe)

**Recommended:** B  
**Why:** The docstring says "ignoring capitals and extra spaces", and the test shows `"Cafe  Aroma "` (with two spaces and trailing space) matching `"CAFE AROMA"`. This requires both case folding and space normalization.

[Answer]: B. Case-insensitive and collapse multiple spaces to one (e.g., "Cafe  Aroma" matches "CAFE AROMA") **Recommended:** B  
**Why:** The docstring says "ignoring capitals and extra spaces", and the test shows `"Cafe  Aroma "` (with two spaces and trailing space) matching `"CAFE AROMA"`. This requires both case folding and space normalization.

---

## Question 2: Date comparison for the deadline rule
When checking if an expense is within the 30-day deadline, should the comparison be:

A. The expense must be at most 30 days before today (30 days old passes, 31 fails)  
B. The expense must be within the last 30 days inclusive of today (today and 29 days back)  
C. The expense must be less than 31 days old  
D. Other (please describe)

**Recommended:** A  
**Why:** The docstring says "at most max_age_days old (30 days passes, 31 fails)", and the tests confirm: expense on 2026-11-09 with today 2026-12-09 (exactly 30 days) passes; expense on 2026-11-08 (31 days) is refused.

[Answer]:A. The expense must be at most 30 days before today (30 days old passes, 31 fails)  

---

## Question 3: Order of refusal reasons when multiple rules fail
If a claim fails both the duplicate check and the deadline check, which rule should be reported as the `decided_by` reason?

A. FIN-008 (duplicate) takes priority  
B. FIN-003 (deadline) takes priority  
C. The first rule checked that fails  
D. Other (please describe)

**Recommended:** A  
**Why:** The test `test_a_duplicate_wins_over_the_deadline` shows that when both rules fail, `decided_by` should be "FIN-008". This means we check duplicates before the deadline, and the first refusal wins.

[Answer]:A. FIN-008 (duplicate) takes priority

---

## Question 4: What happens when a grade has no meal limit in the rules?
If an employee's grade is not found in the `rules["meal_limit"]` dictionary (for example, grade is "" or "4"), should the claim:

A. Be refused with decided_by "FIN-001"  
B. Go to manager_review with decided_by ""  
C. Be approved if the other checks pass  
D. Other (please describe)

**Recommended:** B  
**Why:** The docstring says "anything not clearly fine goes to a person, never to approval", and the test `test_no_known_limit_for_the_grade_goes_to_the_manager` confirms that an empty grade results in "manager_review".

[Answer]: B. Go to manager_review with decided_by "" **Recommended:** B  
**Why:** The docstring says "anything not clearly fine goes to a person, never to approval", and the test `test_no_known_limit_for_the_grade_goes_to_the_manager` confirms that an empty grade results in "manager_review".


---

## Question 5: What should the "checked" field contain for each rule?
The `checks` list must include a "checked" field showing what was compared. What level of detail should this contain?

A. Just the values compared (e.g., "2500 against 2500")  
B. Descriptive text with values (e.g., "Amount ₹2,500 against grade 3 limit ₹2,500")  
C. Technical details (e.g., "claim['amount'] <= rules['meal_limit']['3']")  
D. Other (please describe)

**Recommended:** B  
**Why:** The test `test_each_check_says_what_was_compared` only requires that `check["checked"]` is non-empty and meaningful. Following the pattern in `claim_decision.py`, readable descriptions with values are clearest for someone reviewing the decision.

[Answer]: B. Descriptive text with values (e.g., "Amount ₹2,500 against grade 3 limit ₹2,500") 

---

## Question 6: Should the checks list always contain exactly three items?
Should the returned `checks` list always have exactly three entries (one per rule), even if a rule causes an early refusal?

A. Yes, always run all three checks and report all results  
B. No, stop checking after the first refusal and return only the checks done so far  
C. Yes, but only the failed check needs accurate data; others can be placeholders  
D. Other (please describe)

**Recommended:** A  
**Why:** The test `test_a_claim_that_passes_all_three_rules_is_approved` checks that the result contains all three rules in order, and other tests also expect the checks list to be complete. Running all checks provides a complete audit trail, even when the claim is refused.

[Answer]: A. Yes, always run all three checks and report all results  

---

## Assumptions

1. **Date format:** The `expense_date` in the claim is a string in "YYYY-MM-DD" format that can be parsed with `datetime.date.fromisoformat()`.

2. **Earlier claims format:** Each item in `earlier_claims` has at least `vendor` (string) and `expense_date` (string in "YYYY-MM-DD" format).

3. **Amount type:** The `amount` in the claim is already a number (int or float), not a string.

4. **Grade type:** The `grade` in the claim is a string that may be empty.

5. **Rules structure:** The `rules` dictionary always has the keys `"meal_limit"` (a dict mapping grade strings to float limits) and `"max_age_days"` (an int).

6. **Return structure:** The function must return a dictionary with exactly these keys: `"decision"`, `"decided_by"`, and `"checks"`. Each check is a dictionary with `"rule_id"`, `"name"`, `"checked"`, and `"passed"`.

7. **Rule order:** The three rules are checked in the order: FIN-001 (meal limit), FIN-003 (deadline), FIN-008 (duplicate), as stated in the docstring.
