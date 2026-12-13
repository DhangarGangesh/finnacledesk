# Execution Plan: Module 2

## Overview
Implement three functions to add RAG (retrieval-augmented generation) to FinnacleDesk: split the handbook into rules, search by meaning, and filter citations to rules the search found.

## Files to change

### 1. `build_index.py` - `split_into_rules(text)`
**What:** Parse the cleaned handbook text into one passage per rule.

**How:**
- Use `RULE_ID_PATTERN.finditer()` to find all rule headings (e.g., `### FIN-001 Meals`)
- For each match, extract `rule_id` (group 1) and `title` (group 2)
- Extract the text from the end of the heading to the start of the next heading (or end of file for the last rule)
- Strip whitespace from the text
- Build `full_content` as `f"{rule_id} {title}\n\n{text}"`
- Return a list of dicts, each with `rule_id`, `title`, `text`, `full_content`

**Edge cases:** Last rule runs to end of file; rules with no text get empty string for `text`.

---

### 2. `handbook_search.py` - `search(question)`
**What:** Return the TOP_K (5) closest handbook passages to the question, best match first.

**How:**
- Call `embed_question(question)` to get the question's vector
- Call `open_collection()` to get the Chroma collection
- Call `collection.query(query_embeddings=[embedding], n_results=TOP_K, include=["metadatas", "distances"])`
- For each result, build a dict with metadata fields (`rule_id`, `title`, `text`, `source`) plus `score`
- Calculate `score` as `max(0, min(1, 1 - distance))` to clamp to [0, 1]
- Return the list (already sorted best-first by Chroma)

**Edge cases:** Empty collection or query failure returns `[]`.

---

### 3. `handbook_search.py` - `found_rule_ids(reply, passages)`
**What:** Extract rule IDs from the reply that the search actually found, in the order the reply first mentions them.

**How:**
- Use `RULE_ID.findall(reply.upper())` to find all rule IDs in the reply (case-insensitive by converting reply to uppercase)
- Build a set of found IDs: `{p["rule_id"] for p in passages}`
- Iterate through the found IDs in the reply's order, keeping only those in the found set
- Use a seen set to avoid duplicates
- Return the list

**Edge cases:** Reply with no IDs returns `[]`; made-up IDs like FIN-099 are filtered out.

---

## Files that will NOT change
- `build_index.py`: the download, cleaning, embedding and Chroma storage functions stay as-is
- `handbook_search.py`: `open_collection()` and `embed_question()` stay as-is
- `handler.py`: no changes (already calls `search()` and `found_rule_ids()`)
- `main.py`, `gemini_client.py`, `ask.py`, `check.py`: no changes
- `ui/`: no changes
- `tests/test_module2.py`: locked, no changes
- `.env`, `pyproject.toml`, `chroma_data/`, `handbook/`: no changes

---

## Tests to run

### During development
- `uv run pytest tests/test_module2.py -v` - run all Module 2 tests (the live test is skipped by default)

### Integration tests (after all functions complete)
1. `uv run build_index.py` - should end with "Rules indexed: 12"
2. `uv run ask.py "What is my meal limit?" --as E012` - should cite FIN-001
3. `uv run ask.py "What does rule FIN-099 say?" --as E012` - should show no citation for FIN-099
4. `uv run check.py` - should pass every line

---

## What will NOT be done
- No changes to Module 1's functionality (Gemini client, CLI, web UI, error handling)
- No new test files (the locked tests are sufficient; extra tests are optional)
- No changes to the embedding model, Chroma configuration, or TOP_K value
- No caching, performance optimization, or multi-language support (out of scope for this module)
