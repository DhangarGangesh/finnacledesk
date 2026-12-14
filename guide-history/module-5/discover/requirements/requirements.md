# Module 5 Requirements: Signed Links and First Click Wins

## Goal
Fill in four functions in `links.py` so the manager can approve or reject expense claims through signed links that cannot be forged, and where only the first decision is recorded even if the manager clicks multiple times.

## Functional Requirements

### FR1: HMAC-SHA256 signature
`sign(payload, key)` creates an HMAC-SHA256 signature of the payload string using the given key, and returns it as 64 lowercase hexadecimal characters.

**How tested:** `test_the_signature_is_hmac_sha256_in_hex()` checks that the signature for a known payload and key matches the expected hex string, that different payloads produce different signatures, and that all characters are hexadecimal.

### FR2: Token creation
`make_token(claim_id, decision, expires_at, key)` builds a token in the format `claim_id.decision.expires_at.signature`, where the signature is the HMAC-SHA256 (from `sign()`) of the first three parts joined by dots.

**How tested:** `test_a_good_link_works()` checks that the token starts with the claim ID and decision, has exactly three dots (four parts), and that `check_token()` accepts it as valid.

### FR3: Token validation structure
`check_token(token, key, now)` parses the token and validates its structure: the claim ID must match the pattern EXP- followed by one or more digits, the decision must be "approve" or "reject", the expiry must be 1-12 decimal digits, and the signature must be exactly 64 lowercase hexadecimal characters. Any deviation returns `("invalid", "", "")`.

**How tested:** `test_a_badly_formed_token_is_refused()` checks empty strings, tokens with too few parts, tokens with invalid decision values, and nonsense strings all return "invalid".

### FR4: Signature verification
`check_token()` recomputes the signature from the first three parts of the token and compares it to the provided signature using `hmac.compare_digest()`. If they don't match, return `("invalid", "", "")`. Using `compare_digest()` prevents timing attacks where an attacker could learn parts of a valid signature by measuring how long the comparison takes.

**How tested:** `test_a_changed_letter_is_refused()` changes one character in various parts of a valid token (the signature itself, the decision, the claim ID, the expiry) and checks all return "invalid". `test_a_link_signed_with_another_key_is_refused()` checks a token made with a different key is refused.

### FR5: Expiry check
`check_token()` compares `now` to the `expires_at` value from the token. If `now >= expires_at`, return `("expired", claim_id, decision)`. Otherwise return `("ok", claim_id, decision)`.

**How tested:** `test_an_expired_link_is_refused()` checks that a token with `expires_at = now - 1` returns "expired", and that `expires_at = now` exactly also returns "expired".

### FR6: First click wins
`record_decision(conn, claim_id, new_status)` updates the claims table, setting `status = new_status` and `decided_by = 'manager'` only where `claim_id` matches and `status = 'manager_review'`. It returns `True` if the update changed a row (this click was first), or `False` if no row was changed (someone already decided). The WHERE clause enforces that only waiting claims are updated, so a second click finds the status has changed and updates zero rows.

**How tested:** `test_the_first_click_records_the_decision()` checks that the first call returns `True` and updates the row. `test_a_second_click_changes_nothing()` checks that a second call with a different decision returns `False` and leaves the first decision unchanged. `test_a_claim_that_is_not_waiting_is_never_changed()` checks that a claim with status "refused" is not changed even when `record_decision()` is called.

## Guardrails

**G1: No timing attacks on signatures**  
The signature comparison must use `hmac.compare_digest()`, never `==`. Direct comparison returns as soon as it finds a mismatch, so an attacker measuring response time could learn how many characters of a forged signature were correct.

**How enforced:** The code uses `hmac.compare_digest()` in `check_token()`. The rule is stated in the module's requirements, and the tests will fail if the signature check is wrong.

**G2: Atomic first-click decision**  
Two clicks at the same moment must not both succeed. The database UPDATE includes `status = 'manager_review'` in its WHERE clause, so only one UPDATE can match. No separate read-then-write; the WHERE clause is the guard.

**How enforced:** `record_decision()` uses a single UPDATE with a guarded WHERE clause. `approvals.py` wraps it in a transaction with `BEGIN IMMEDIATE`, which locks the claims table for writing. The row count from the UPDATE tells whether this click was first.

**G3: No key exposure**  
The secret key in `data/approval.key` must never be printed, logged, or committed to git.

**How enforced:** The functions in `links.py` receive the key as a parameter and use it only for HMAC operations. They don't print it. `approvals.py` loads the key and passes it to these functions, but doesn't log it. The file is already in `.gitignore`. The success criteria include a check that searches staged files for key patterns before committing.

## What This Module Does Not Do

- Does not create or manage the secret key (that's `approvals.py`'s job)
- Does not create or serve web pages (that's `approval_pages.py`)
- Does not manage transactions or the approval_requests table (that's `approvals.py`)
- Does not validate that the expiry stored in the database matches the token's expiry (that's `approvals.check_token()`, which wraps `links.check_token()`)
