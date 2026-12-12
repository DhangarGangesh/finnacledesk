# Requirements: Module 2 - RAG over the Finance Handbook

## Goal
Add retrieval-augmented generation (RAG) to FinnacleDesk so it answers Finance questions from the company handbook instead of from Gemini's general knowledge. The desk finds handbook rules closest to the question, gives them to Gemini as context, and shows as sources only the rules the search actually found.

## Functional Requirements

### FR1: Split the handbook into searchable rules
**What:** `split_into_rules(text)` in `build_index.py` parses the cleaned handbook text and returns one passage per rule.

**Detail:** Each rule starts with a heading matching `### RULE-ID Title` (e.g., `### FIN-001 Meals`). A rule's text runs from the end of its heading to the start of the next heading, or to the end of the file for the last rule. Each passage is a dict with:
- `rule_id`: the rule ID (e.g., "FIN-001")
- `title`: the rule title (e.g., "Meals")
- `text`: the rule's content, trimmed of leading/trailing whitespace
- `full_content`: `"{rule_id} {title}\n\n{text}"` (the text that is embedded)

Rules with no text below the heading are included with an empty `text` field.

**Test:** `uv run pytest tests/test_module2.py::test_the_handbook_splits_into_its_12_rules` and `test_each_rule_has_its_id_title_and_text` pass. The saved handbook produces exactly 12 rules, each with its ID, title and text. FIN-001's text includes "2,500" but not "FIN-003" (the next rule).

---

### FR2: Search the handbook by meaning
**What:** `search(question)` in `handbook_search.py` returns the TOP_K (5) handbook passages closest to the question by meaning, best match first.

**Detail:** The function uses `embed_question(question)` to turn the question into a vector, then `open_collection()` to open the Chroma index, then `collection.query()` to find the closest passages. Each passage is a dict with the metadata fields (`rule_id`, `title`, `text`, `source`) plus `score`: how close the passage is to the question, from 0 (unrelated) to 1 (identical meaning). The score is `1 - distance`, where `distance` is the cosine distance Chroma returns, clamped to [0, 1] to handle edge cases.

If the index is empty or the query fails, return an empty list `[]`.

**Test:** `uv run pytest tests/test_module2.py::test_the_closest_rule_comes_first` and `test_passages_are_best_first_with_all_their_fields` pass. The fake embedder points the question at FIN-003, which comes first with a score > 0.99. All passages are sorted best-first, have scores in [0, 1], and include all required fields.

---

### FR3: Show only rule IDs the search found
**What:** `found_rule_ids(reply, passages)` in `handbook_search.py` extracts the rule IDs the reply mentions that the search actually found, in the order the reply first mentions them.

**Detail:** The function uses the `RULE_ID` regex (`\b[A-Z]+-\d{3}\b`) to find all rule IDs in the reply, case-insensitive. It keeps only IDs that appear in `passages` (checked by `rule_id` field), in the order the reply first names them, with no duplicates. A rule ID Gemini makes up (e.g., FIN-099) that wasn't in the search results is never returned.

This is plain Python with regex; no AI call.

**Test:** `uv run pytest tests/test_module2.py::test_only_rule_ids_the_search_found_are_kept` and `test_a_made_up_rule_is_never_shown_as_a_source` pass. When the reply says "Per FIN-099 and FIN-001, meals are covered (FIN-001)." and the search found only FIN-001 and FIN-003, the function returns `["FIN-001"]`. The handler's citations list includes only FIN-001, never FIN-099.

---

## Guardrails
**What must never happen, and how code enforces it:**

### GR1: A made-up rule ID is never shown as a source
**Risk:** Gemini might hallucinate a rule ID like FIN-099 that doesn't exist in the handbook. If shown as a source, the finance team would waste time looking for it, or worse, trust incorrect information.

**Enforcement:** `found_rule_ids()` checks every rule ID in the reply against the `passages` list (the rules the search found). An ID not in `passages` is filtered out. The handler's citations list only includes rules from `found_rule_ids()`, so a made-up ID never reaches the user.

**Test:** `test_a_made_up_rule_is_never_shown_as_a_source` confirms that FIN-099 (which the search never found) doesn't appear in the citations list, even though the reply mentions it.

---

### GR2: The given code is not changed
**Risk:** Changing the download, embedding, or Chroma storage in `build_index.py`, or changing `open_collection()`, `embed_question()`, `handler.py`, `main.py`, `ui/`, or the locked test file could break Module 1 or invalidate the module's tests.

**Enforcement:** Only the three specified functions are implemented: `split_into_rules()` in `build_index.py`, and `search()` and `found_rule_ids()` in `handbook_search.py`. All other files remain unchanged.

**Test:** Manual review of the code diff before commit.

---

### GR3: Keys stay in .env
**Risk:** Accidentally committing the Gemini API key to version control exposes it to anyone with access to the repository.

**Enforcement:** Keys are loaded from `.env` by `load_dotenv()` and never printed in logs, test output, or documents. The Finish checklist includes a grep command that checks staged files for API keys before commit.

**Test:** `git diff --cached --name-only | xargs grep -lsE "AIza[0-9A-Za-z_-]{30}|lsv2_[a-z]{2}_"` finds nothing (no output means no keys in staged files).

---

## How Requirements Are Tested

| Requirement | Test |
|---|---|
| FR1: Split handbook into 12 rules | `pytest tests/test_module2.py::test_the_handbook_splits_into_its_12_rules` and `test_each_rule_has_its_id_title_and_text` pass. FIN-001 includes "2,500" but not "FIN-003". |
| FR2: Search by meaning, best first | `pytest tests/test_module2.py::test_the_closest_rule_comes_first` and `test_passages_are_best_first_with_all_their_fields` pass. FIN-003 comes first with score > 0.99. |
| FR3: Filter to found IDs only | `pytest tests/test_module2.py::test_only_rule_ids_the_search_found_are_kept` and `test_a_made_up_rule_is_never_shown_as_a_source` pass. FIN-099 is never a source. |
| GR1: No made-up IDs as sources | `uv run ask.py "What does rule FIN-099 say?" --as E012` shows no citation for FIN-099. |
| GR2: Given code unchanged | Manual diff review: only `split_into_rules()`, `search()`, and `found_rule_ids()` changed. |
| GR3: Keys in .env | Key check on staged files prints nothing. |
| Integration | `uv run ask.py "What is my meal limit?" --as E012` cites FIN-001, and citations list only rules the reply names. |
| Integration | `uv run build_index.py` ends with "Rules indexed: 12". |
| Code quality | `uv run check.py` passes every line. |
