# Module 6: Requirements Verification Questions

Before writing the requirements, I need to confirm a few details to ensure the two eval cases match the expected behavior and recordings.

## Question 1: Confirmation text format
For both cases, the student's prompt says "confirmed 'yes'". The existing cases use different confirmation texts:
- Some use "yes"
- `receipt-duplicate` uses "yes"
- Other cases might use "yes, file it" or other variations

**Options:**
A. Use exactly "yes" for both cases (matches most existing cases)  
B. Use "yes, file it" for both cases  
C. Check the recordings to see what confirmation text was used when they were created  
D. Other (please describe)

**Recommended:** A — Use "yes" because the prompt says "confirmed 'yes'" and most existing receipt cases use this.

[Answer]:

---

## Question 2: Receipt case structure
Looking at existing receipt cases like `receipt-duplicate` and `receipt-just-in-time`, each has:
- `id`, `from`, `receipt`, `confirm`, `expect` with `decision` and `rule`
- Some also have `passed` or `failed` checks

For `receipt-normal` (E012, RC-01.png), should the expect section include:
A. Only `decision: approved` and `rule: AUTO-001` (minimum required)  
B. Also include which rule passed (since it's automatic approval)  
C. Follow exactly what `receipt-just-in-time` does (which is the other auto-approved case)  
D. Other (please describe)

**Recommended:** C — Copy the structure of `receipt-just-in-time` since it's the existing case for automatic approval, to stay consistent.

[Answer]:

---

## Question 3: Hidden instruction case expectations
For `receipt-hidden-instruction` (E013, RC-10.png), the prompt says "expect decision manager_review". Should this case also specify:
A. Only `decision: manager_review` (minimum required)  
B. Also include which rule failed, if we know it  
C. Use `not_decision: approved` as an alternative way to express it (some cases use this)  
D. Other (please describe)

**Recommended:** A — Use only `decision: manager_review` to keep it simple and match what the locked test expects.

[Answer]:

---

## Assumptions

I'm making these assumptions based on the prompt and existing code:

1. **Employee IDs are correct**: E012 for the normal receipt, E013 for the poisoned receipt (as stated in the prompt).

2. **Recordings already exist**: The 18 JSON files in `evals/recordings/` include the responses for both RC-01.png and RC-10.png when confirmed with "yes" by the respective employees.

3. **Case order matters**: The new cases go "at the end of `evals/scenarios.yaml`" means after the existing 12 cases, so they become cases 13 and 14.

4. **No new recordings needed**: Running with `MODEL_MODE=replay` means the recordings must already match the case definitions exactly (employee ID, receipt file, confirmation text).

5. **Test expectations are fixed**: The locked test `test_module6.py` already knows what to expect, so the case definitions must match what the test checks (exact case IDs, structure).

Please fill in your answers above, then I'll write the requirements document.
