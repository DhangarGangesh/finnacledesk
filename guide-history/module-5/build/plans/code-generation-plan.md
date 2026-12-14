# Module 5: Code Generation Plan

## Step 1: Add imports
- [x] Add `import hmac` at the top of `links.py`
- [x] Add `import hashlib` at the top of `links.py`
- [x] Add `import re` at the top of `links.py` (for validating the claim ID pattern)

## Step 2: Implement `sign()`
- [x] Replace the `raise NotImplementedError` line
- [x] Encode the payload to UTF-8: `payload.encode("utf-8")`
- [x] Create HMAC with `hmac.new(key, payload_bytes, hashlib.sha256)`
- [x] Get the digest as hex: `.hexdigest()`
- [x] Return the hex string

## Step 3: Implement `make_token()`
- [x] Replace the `raise NotImplementedError` line
- [x] Build the payload: `f"{claim_id}.{decision}.{expires_at}"`
- [x] Call `sign(payload, key)` to get the signature
- [x] Return the token: `f"{payload}.{signature}"`

## Step 4: Implement `check_token()` - structure validation
- [x] Replace the `raise NotImplementedError` line
- [x] Split the token by dots: `parts = token.split(".")`
- [x] Check for exactly 4 parts; if not, return `("invalid", "", "")`
- [x] Extract the parts: `claim_id, decision, expiry_str, signature = parts`

## Step 5: Implement `check_token()` - field validation
- [x] Validate claim_id matches `EXP-\d+` using `re.fullmatch(r"EXP-\d+", claim_id)`
- [x] Validate decision is "approve" or "reject": `decision in ("approve", "reject")`
- [x] Validate expiry_str is 1-12 digits: `re.fullmatch(r"\d{1,12}", expiry_str)`
- [x] Validate signature is exactly 64 hex characters: `re.fullmatch(r"[0-9a-f]{64}", signature)`
- [x] If any validation fails, return `("invalid", "", "")`

## Step 6: Implement `check_token()` - signature verification
- [x] Build the payload from the first three parts: `payload = f"{claim_id}.{decision}.{expiry_str}"`
- [x] Compute the expected signature: `expected = sign(payload, key)`
- [x] Compare using `hmac.compare_digest(signature, expected)`
- [x] If they don't match, return `("invalid", "", "")`

## Step 7: Implement `check_token()` - expiry check
- [x] Parse expiry as int: `expires_at = int(expiry_str)`
- [x] Check if expired: `if now >= expires_at:`
- [x] If expired, return `("expired", claim_id, decision)`
- [x] Otherwise return `("ok", claim_id, decision)`

## Step 8: Implement `record_decision()`
- [x] Replace the `raise NotImplementedError` line
- [x] Write the SQL: `UPDATE claims SET status = ?, decided_by = ? WHERE claim_id = ? AND status = ?`
- [x] Execute with parameters: `(new_status, "manager", claim_id, "manager_review")`
- [x] Store the cursor result
- [x] Get rowcount from the cursor: `cursor.rowcount`
- [x] Return `True` if rowcount is 1, else `False`

## Step 9: Run tests
- [x] Run `uv run pytest tests/test_module5.py` and verify all pass
- [x] Run `uv run pytest` and verify all tests (including earlier modules) pass
- [x] Run `uv run check.py` and verify all checks pass

## Step 10: Test with the terminal commands
- [x] Run `uv run approvals.py list` to see waiting claims with links
- [x] If no claims waiting, file RC-10 as E013: `uv run ask.py --receipt receipts/RC-10.png --as E013`, then `uv run ask.py "Yes, file it" --as E013`
- [x] Copy an Approve link from the list
- [x] Run `uv run approvals.py decide "<approve link>"` and verify "Decision recorded: approved"
- [x] Run the same command again and verify "Decision already recorded"

## Step 11: Write test report
- [x] Document the test results with real output from each command
- [x] Quote the pytest summary lines
- [x] Quote the approval command outputs
- [x] Quote the check.py output
