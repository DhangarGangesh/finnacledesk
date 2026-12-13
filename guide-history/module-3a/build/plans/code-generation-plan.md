# Code Generation Plan - Module 3a

## Steps

### Step 1: Create the empty input model
- [x] Add a Pydantic `BaseModel` class named `GetMyExpenseClaimsInput` with no fields
- [x] This enforces that the tool accepts zero parameters from the model

### Step 2: Write the tool function signature and decorator
- [x] Add `@mcp.tool()` decorator
- [x] Define function `get_my_expense_claims(ctx: Context) -> str`
- [x] Write the docstring describing what the tool returns, the field formats (dates as YYYY-MM-DD, amounts in rupees), and that it takes no input

### Step 3: Read and validate the asker
- [x] Use `getattr(ctx.request_context.meta, "asker_id", None)` to read the asker
- [x] Raise a `ValueError` with message mentioning "asker" if `asker_id` is None
- [x] Log the call to stderr using `logger.info()` with the asker_id

### Step 4: Read and filter the CSV
- [x] Import `csv` from the standard library at the top of the file
- [x] Open `data/expense_claims.csv` using `open()` with encoding='utf-8'
- [x] Read rows using `csv.DictReader()`
- [x] Filter rows where `row["employee_id"] == asker_id`

### Step 5: Sort and format the claims
- [x] Sort the filtered claims by `submitted_on` date in descending order (newest first)
- [x] Convert the `amount` field from string to integer for each claim
- [x] Keep all 9 fields from the CSV: claim_id, employee_id, expense_date, vendor, category, amount, status, decided_by, submitted_on

### Step 6: Return as JSON
- [x] Use `json.dumps()` with `ensure_ascii=False` to return the claims list
- [x] Import `json` at the top (already imported)

### Step 7: Run tests and verify
- [x] Run `uv run pytest tests/test_module3a.py` and confirm all tests pass
- [x] Run `uv run tools_check.py --as E017` and verify only EXP-0033 is listed
- [x] Run `uv run tools_check.py --as E012` and verify EXP-0031 and EXP-0027 are listed
- [x] Run `uv run check.py` and confirm all lines pass

