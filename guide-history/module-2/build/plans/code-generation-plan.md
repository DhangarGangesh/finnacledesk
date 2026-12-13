# Code Generation Plan: Module 2

## Step 1: Implement `split_into_rules()` in `build_index.py`
- [x] Use `RULE_ID_PATTERN.finditer(text)` to find all rule headings
- [x] For each match, extract `rule_id` (group 1) and `title` (group 2)
- [x] Calculate text start position (end of current match) and text end position (start of next match, or end of text for last rule)
- [x] Extract and strip the text between start and end positions
- [x] Build `full_content` as `f"{rule_id} {title}\n\n{text}"`
- [x] Append dict with `rule_id`, `title`, `text`, `full_content` to results list
- [x] Return the list of rule dicts

## Step 2: Implement `search()` in `handbook_search.py`
- [x] Call `embed_question(question)` to get the question vector
- [x] Call `open_collection()` to get the Chroma collection
- [x] Call `collection.query()` with the embedding, `n_results=TOP_K`, and include metadatas and distances
- [x] Handle empty results by checking if `query_result['ids']` is empty or `query_result['ids'][0]` is empty
- [x] For each result, extract metadata and distance
- [x] Calculate score as `max(0.0, min(1.0, 1.0 - distance))` to clamp to [0, 1]
- [x] Build passage dict with `rule_id`, `title`, `text`, `source` from metadata, plus `score`
- [x] Return the list of passages

## Step 3: Implement `found_rule_ids()` in `handbook_search.py`
- [x] Convert reply to uppercase for case-insensitive matching
- [x] Use `RULE_ID.findall()` to extract all rule IDs from the uppercased reply
- [x] Build a set of rule IDs from passages: `{p["rule_id"] for p in passages}`
- [x] Initialize empty result list and seen set
- [x] For each ID in the reply's order, if it's in the found set and not already seen, add it to result and mark as seen
- [x] Return the result list

## Step 4: Run tests
- [x] Run `uv run pytest tests/test_module2.py -v` to verify all tests pass
- [x] Check that the test summary shows all passed (live test skipped)

## Step 5: Build index and test integration
- [x] Run `uv run build_index.py` and verify it ends with "Rules indexed: 12"
- [x] Run `uv run ask.py "What is my meal limit?" --as E012` and verify it cites FIN-001
- [x] Run `uv run ask.py "What does rule FIN-099 say?" --as E012` and verify no citation for FIN-099

## Step 6: Run code quality checks
- [x] Run `uv run check.py` and verify every line passes

## Step 7: Write test report
- [x] Create test report documenting all test runs with real output
- [x] Quote the pytest summary line showing all tests passed
- [x] Quote the "Rules indexed: 12" line from build_index.py
- [x] Quote relevant output from both ask.py runs showing correct citations
- [x] Quote check.py output showing all passes
