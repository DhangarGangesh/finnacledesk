# Execution Plan - Module 3a

## Files to change

### 1. `finnacle_mcp_server/server.py`
**What:** Add the `get_my_expense_claims` tool function at the end of the file (after the comment "Module 3a: add the get_my_expense_claims tool below this line").

**Why:** This is the only file that needs to change. The tool follows the same pattern as `search_handbook`: decorated with `@mcp.tool()`, reads the asker from context, logs to stderr, and returns JSON.

**Changes:**
- Create an empty Pydantic model `GetMyExpenseClaimsInput` with no fields (enforces zero parameters)
- Add the `@mcp.tool()` decorated function `get_my_expense_claims` that:
  - Takes only `ctx: Context` as a parameter
  - Reads `asker_id` from `ctx.request_context.meta` using `getattr()`
  - Raises an error if no asker is present
  - Opens and reads `data/expense_claims.csv` using `csv.DictReader`
  - Filters rows where `employee_id` matches `asker_id`
  - Sorts by `submitted_on` in descending order (newest first)
  - Converts `amount` from string to integer
  - Returns the filtered claims as a JSON string
  - Logs the call to stderr using `logger.info()`

## Tests to run

### During development
1. `uv run pytest tests/test_module3a.py -v` - Run each test individually to verify functionality incrementally

### Final verification
1. `uv run pytest tests/test_module3a.py` - All 7 tests must pass
2. `uv run tools_check.py --as E017` - Must show only EXP-0033
3. `uv run tools_check.py --as E012` - Must show EXP-0031 and EXP-0027 (E012's claims)
4. `uv run check.py` - All lines must pass

## What we will NOT do

- **Not changing** any of the given files: `mcp_runtime.py`, `tests/test_module3a.py`, the CSV data files
- **Not adding** new dependencies to `pyproject.toml` (csv is in the standard library)
- **Not creating** a separate module or helper file (the tool is small enough to live in server.py)
- **Not logging** to stdout (would break MCP protocol)
- **Not accepting** any input parameters (the model must have no way to request another employee's data)
- **Not implementing** the agent that decides when to call this tool (that's Module 3b)

## Work breakdown

This is one unit of work:
1. Add the input model (3 lines)
2. Add the tool function (approximately 25-30 lines)
3. Run the tests and verify all success criteria

Total estimated code: ~30 lines in one file.

