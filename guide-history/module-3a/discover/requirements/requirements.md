# Requirements - Module 3a: Expense Claims Tool

## Goal

Add a secure tool `get_my_expense_claims` to the MCP server that returns an employee's own expense claims. The tool enforces data privacy: an employee can only see their own claims, never another person's data.

## Functional Requirements

### FR1: Tool registration
The MCP server exposes a tool named `get_my_expense_claims` that the AI model can discover and call.

**Test:** Run `uv run pytest tests/test_module3a.py::test_the_tool_exists` and confirm it passes.

### FR2: Return own claims only
When called by an employee (identified by `asker_id` in the request meta), the tool returns only that employee's claims from `data/expense_claims.csv`.

**Test:** Run `uv run pytest tests/test_module3a.py::test_an_employee_sees_only_their_own_claims` and confirm employee E017 sees only claim EXP-0033.

### FR3: Sort by newest first
Claims are returned in descending order by `submitted_on` date, so the most recently submitted claim appears first.

**Test:** Run `uv run pytest tests/test_module3a.py::test_claims_come_newest_first` and confirm E012's claims come as [EXP-0031, EXP-0027].

### FR4: Include all claim fields
Each claim in the JSON result includes all fields from the CSV: claim_id, employee_id, expense_date, vendor, category, amount, status, decided_by, submitted_on. Dates are YYYY-MM-DD strings, amounts are integers in rupees.

**Test:** Run `uv run pytest tests/test_module3a.py::test_each_claim_has_the_described_fields` and confirm all 8 required fields are present with correct format.

### FR5: Accept no input parameters
The tool has no input parameters. The model cannot specify an employee_id or any other filter. This prevents the model from requesting someone else's data.

**Test:** Run `uv run pytest tests/test_module3a.py::test_the_tool_takes_no_inputs` and confirm the tool's input schema has no properties.

### FR6: Reject calls without asker
If a tool call arrives with no `asker_id` in the request meta, the tool raises an error that mentions "asker".

**Test:** Run `uv run pytest tests/test_module3a.py::test_a_call_with_no_asker_is_refused` and confirm the error message mentions the missing asker.

### FR7: Handle unknown employees
If the asker_id doesn't match any employee in the claims data, return an empty list `[]`.

**Test:** Run `uv run pytest tests/test_module3a.py::test_an_unknown_employee_gets_no_claims` and confirm employee E999 gets an empty list.

## Guardrails

**G1: Asker from system only**
The tool reads `asker_id` from `ctx.request_context.meta` using `getattr()`. It never accepts the employee ID from the model's arguments. This architecture ensures the system controls identity, not the AI model.

**How enforced:** The tool function signature has no parameters except `ctx: Context`. The input validation uses an empty Pydantic model with no fields.

**G2: No cross-employee data leakage**
The tool filters the claims CSV to `employee_id == asker_id` before returning any data. An employee can never see another employee's claims regardless of how the model phrases the request.

**How enforced:** The CSV is read and filtered in Python. Only matching rows are included in the result. This check happens inside the tool, after the model has already chosen to call it.

**G3: Output to stderr only**
The tool logs to standard error, never standard output. MCP communication happens over stdout, so printing to stdout would break the protocol.

**How enforced:** Use `logger.info()` which is configured to write to stderr, the same pattern as `search_handbook`.

## Testing Strategy

All requirements are verified by the locked test file `tests/test_module3a.py`. Each test checks one requirement in isolation:
- Tool exists in the server's tool list
- Returns only the asker's own claims
- Sorts by newest first
- Includes all required fields with correct formats
- Has no input parameters
- Rejects calls with no asker
- Returns empty list for unknown employees

Additional verification comes from `tools_check.py`, which tests the tool through the full MCP runtime:
- `uv run tools_check.py --as E017` returns only EXP-0033
- `uv run tools_check.py --as E012` returns EXP-0031 and EXP-0027

The module passes when all tests pass, `uv run check.py` reports no issues, and manual verification through tools_check.py succeeds.

