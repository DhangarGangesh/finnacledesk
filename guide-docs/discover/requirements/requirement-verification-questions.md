# Module 5: Requirement Verification Questions

Please answer each question below. Mark your choice (A, B, C, D, or Other) in the `[Answer]:` line.

---

## Question 1: Token validation order
When `check_token()` validates a token, what order should the checks happen in?

A. Check the signature first, then the form (claim ID pattern, decision value, etc.), then expiry  
B. Check the form first (parse and validate structure), then the signature, then expiry  
C. Check expiry first (fastest), then the form, then the signature  
D. Check the signature first, then expiry, then the form  

**Recommended: B** — Parse and validate the structure first so we know we have the right parts to check. This avoids doing expensive HMAC operations on garbage input. Then verify the signature to ensure authenticity. Finally check expiry, since an expired but valid token still has a valid signature.

[Answer]:

---

## Question 2: What makes a claim ID valid?
The tests show tokens with claim IDs like "EXP-0035". What pattern should `check_token()` accept?

A. Any non-empty string  
B. Only EXP- followed by exactly 4 digits  
C. EXP- followed by one or more digits (EXP-1, EXP-0035, EXP-123456 all work)  
D. Any string that starts with three uppercase letters, a hyphen, and digits  

**Recommended: C** — The tests use EXP-0035 (four digits), but the docstring says "claim IDs look like EXP-0035" as an example, not a strict format. Accepting one or more digits keeps the validation simple and doesn't artificially limit claim ID ranges.

[Answer]:

---

## Question 3: Expiry boundary
When `now` equals the `expires_at` timestamp exactly, is the token expired?

A. No, it's still valid (expired means strictly greater than)  
B. Yes, it's expired (expired means greater than or equal to)  
C. It doesn't matter; this never happens in practice  
D. Other (please describe)

**Recommended: B** — The test `test_an_expired_link_is_refused()` explicitly checks that `expires_at = NOW` returns "expired", so at-or-after the expiry time means expired.

[Answer]:

---

## Question 4: Empty or malformed tokens
What should `check_token()` return for an empty string or completely malformed input like "nonsense"?

A. Raise an exception  
B. Return ("invalid", "", "") for all three parts  
C. Return ("invalid", None, None)  
D. Log the error and return ("invalid", "", "")  

**Recommended: B** — The test `test_a_badly_formed_token_is_refused()` checks that badly formed tokens return `("invalid", "", "")`. No exception, no None values, just the tuple with empty strings for claim_id and decision.

[Answer]:

---

## Question 5: Database transaction control
`record_decision()` must not commit. Should it start a transaction, or assume the caller already has one open?

A. Start a new transaction with BEGIN, run the UPDATE, leave it uncommitted for the caller to commit  
B. Assume the caller has already opened a transaction; just run the UPDATE  
C. Use a savepoint to isolate the UPDATE  
D. Other (please describe)

**Recommended: B** — The docstring says "Don't commit: approvals.py runs this inside its own transaction." Looking at `approvals.py`'s `decide()` function, it explicitly runs `BEGIN IMMEDIATE` before calling `record_decision()`, then commits or rolls back. So `record_decision()` just executes the UPDATE; the transaction is already open.

[Answer]:

---

## Question 6: Testing approach
Should I write any additional tests beyond `test_module5.py`, or is passing the given tests sufficient?

A. The given tests are sufficient; write no additional tests  
B. Add a few edge case tests in a new file (e.g., test with very long claim IDs, special characters)  
C. Add integration tests that use the actual database  
D. Other (please describe)

**Recommended: A** — The instructions say the tests are locked and sufficient. The classroom workflow says "suggest anything more at the end in one line instead of building it." Extra tests would be a nice-to-have, not a requirement for this module.

[Answer]:

---

## Assumptions

Based on the given files and tests, I am making these assumptions:

1. **HMAC output format**: The signature is HMAC-SHA256 as 64 lowercase hexadecimal characters (32 bytes = 64 hex chars).

2. **Token structure is strict**: A valid token has exactly four parts separated by dots: `claim_id.decision.expiry.signature`. Anything else (too few dots, too many dots, wrong formats) is invalid.

3. **Decision values**: Only "approve" and "reject" are valid decision values in a token.

4. **Expiry format**: The expiry is an integer (seconds since Unix epoch, 1970-01-01 UTC), written as 1 to 12 decimal digits in the token.

5. **Signature hex**: The signature is exactly 64 characters, all lowercase hexadecimal (0-9, a-f).

6. **Race condition handling**: The guarded UPDATE in `record_decision()` handles concurrent clicks atomically. If two requests arrive at the same moment, one will update the row (rowcount = 1) and the other will find the status has changed (rowcount = 0).

7. **No logging in links.py**: The functions in `links.py` are pure logic functions. They don't log anything; `approvals.py` handles logging.

Please review these questions and assumptions. Answer each question, and let me know if any assumption is incorrect.
