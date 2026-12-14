# Module 5 Execution Plan

## Files to change

### `links.py`
Fill in the four empty functions:

1. **`sign(payload, key)`** - Create HMAC-SHA256 signature
   - Import `hmac` and `hashlib` at the top
   - Use `hmac.new()` with the key, payload (encoded to UTF-8), and `hashlib.sha256`
   - Return the digest as lowercase hexadecimal

2. **`make_token(claim_id, decision, expires_at, key)`** - Build the token
   - Join the first three parameters with dots: `f"{claim_id}.{decision}.{expires_at}"`
   - Call `sign()` on that string
   - Return the joined string with the signature appended: `payload + "." + signature`

3. **`check_token(token, key, now)`** - Validate the token
   - Split the token by dots; check for exactly 4 parts
   - Validate claim_id matches pattern `EXP-\d+`
   - Validate decision is "approve" or "reject"
   - Validate expiry is 1-12 digits
   - Validate signature is exactly 64 hex characters (0-9, a-f)
   - If any validation fails, return `("invalid", "", "")`
   - Recompute the signature from the first three parts
   - Compare using `hmac.compare_digest()`; if mismatch, return `("invalid", "", "")`
   - Parse expiry as int; if `now >= expiry`, return `("expired", claim_id, decision)`
   - Otherwise return `("ok", claim_id, decision)`

4. **`record_decision(conn, claim_id, new_status)`** - Record the first click
   - Execute UPDATE: `UPDATE claims SET status = ?, decided_by = ? WHERE claim_id = ? AND status = ?`
   - Parameters: `(new_status, "manager", claim_id, "manager_review")`
   - Get the row count from the cursor
   - Return `True` if rowcount is 1, `False` otherwise
   - Do not commit

## Tests to run

1. `uv run pytest tests/test_module5.py` - The module's locked tests
2. `uv run pytest` - All tests including earlier modules
3. `uv run approvals.py list` - Show waiting claims with links (file RC-10 if none waiting)
4. `uv run approvals.py decide "<link>"` - Test a decision and repeat to confirm idempotency
5. `uv run check.py` - Code quality checks

## What I will not do

- Will not change any given files (`approvals.py`, `approval_pages.py`, `tests/test_module5.py`)
- Will not add logging or print statements in `links.py`
- Will not commit the secret key
- Will not create extra test files (the locked tests are sufficient for this module)
- Will not modify how `approvals.py` manages transactions or the secret key
- Will not add input sanitization beyond what the requirements specify (the functions are internal, called only by `approvals.py` which controls the input)
