# Module 2 Audit Trail

## Start, 2026-12-12T15:58:36Z
**Student said:** 
```
<role>

Act as a careful Python engineer pairing with me. I am a student learning how retrieval-augmented generation (RAG) works, so explain your choices in plain words as you go.

</role>

<context>

FinnacleDesk is a Finance help desk that runs on my laptop. Module 1 works: every message reaches `handle(message, asker)` in `handler.py`, which asks Gemini and shows the reply with its token counts.

In this module the desk answers Finance questions from the company's handbook instead of from Gemini's memory. A finance team must be able to check every answer, so the desk finds the handbook rules closest to the question, gives them to Gemini, and shows as sources only the rules that the search really found. A rule ID that Gemini makes up, such as FIN-099, must never appear as a source.

</context>

<given>

These files are given and already work. Read them before you plan, and use them as they are:

- `build_index.py`: downloads the handbook (falling back to the saved copy in `handbook/`), cleans it, embeds each rule with Gemini (one `types.Content` per text) and stores it in Chroma. Only `split_into_rules()` is yours; it uses the given `RULE_ID_PATTERN`.

- `handbook_search.py`: `open_collection()` opens the index, and `embed_question()` turns a question into a vector. `search()` and `found_rule_ids()` are yours.

- `handler.py`: searches the handbook, gives the passages to Gemini, and uses `found_rule_ids()` to decide which rules to show as sources.

- `tests/test_module2.py`: the tests your work must pass. They use the saved handbook, a fake embedder and a throwaway index, so they need no key. They are locked: don't change them. If you want an extra test, add it in a new file.

</given>

<task>

Fill three functions, as their docstrings describe:

1. `split_into_rules(text)` in `build_index.py`: one passage per rule, with rule_id, title, text and full_content.

2. `search(question)` in `handbook_search.py`: the TOP_K closest passages, best first, each with a score from 0 to 1.

3. `found_rule_ids(reply, passages)` in `handbook_search.py`: the rule IDs the reply names that the search found, in the order the reply first names them.

</task>

<rules>

- A rule's text runs from the end of its heading to the start of the next heading, so no rule swallows the next one.

- The score is 1 minus the cosine distance that Chroma returns, kept between 0 and 1.

- `found_rule_ids()` is plain Python: no AI call. An ID the search didn't find is never returned.

- Don't change the given helpers, the download or the embedding, and keep `chromadb` at 1.5.9 as pinned. If you think a version is wrong, check PyPI rather than your memory.

- Keys stay in `.env`; never print them.

</rules>

<success_criteria>

The module is done when all of these are true, each shown with real output you have just printed:

1. `uv run pytest tests/test_module2.py` passes (the live test is skipped).

2. `uv run build_index.py` ends with "Rules indexed: 12".

3. `uv run ask.py "What is my meal limit?" --as E012` cites FIN-001, and its citations list only FIN-001 or other rules the reply names.

4. `uv run ask.py "What does rule FIN-099 say?" --as E012` shows no citation for FIN-099.

5. `uv run check.py` passes every line.

</success_criteria>

<how_we_work>

Follow the classroom G.U.I.D.E. workflow in `.kiro/steering/`. Before you write the requirements, ask me your questions in the questions file, and list any assumptions you are making. This module has one deliverable, the three functions; suggest anything more at the end in one line instead of building it.

</how_we_work>
```
**Done:** Read the existing code from Module 1, the handbook file, the test file and the checklist.
**Decision:** Starting Module 2: Requirements stage. Next: write questions file.

## Requirements, 2026-12-12T16:13:27Z
**Student said:** "done"
**Done:** Questions file written.
**Decision:** Proceeding with all recommended options (A).

## Requirements, 2026-12-12T16:15:38Z
**Student said:** "proceed"
**Done:** Requirements document written with 3 functional requirements (split handbook, search by meaning, filter to found IDs) and 3 guardrails (no made-up IDs, given code unchanged, keys in .env). All checklist items pass.
**Decision:** Requirements approved. Next: Execution plan.

## Execution plan, 2026-12-12T16:17:41Z
**Student said:** "proceed"
**Done:** Execution plan written: implement 3 functions in 2 files (`split_into_rules()` in `build_index.py`, `search()` and `found_rule_ids()` in `handbook_search.py`). All given code stays unchanged.
**Decision:** Execution plan approved. Next: Code generation plan.

## Code generation plan, 2026-12-12T16:25:13Z
**Student said:** "add step like run code quality checs amd write test report at last and mase chnage accordingly"
**Done:** Code generation plan written with 7 steps: implement 3 functions, run pytest, build index and integration tests, run code quality checks (check.py), write test report with real quoted output.
**Decision:** Code generation plan approved. Next: Implement the code.

## Code and test run, 2026-12-12T16:30:37Z
**Student said:** "proceed"
**Done:** Implemented all 3 functions. All tests pass: pytest (6 passed, 1 skipped), build_index.py ("Rules indexed: 12"), ask.py meal question (cites FIN-001), ask.py FIN-099 (no citation), check.py (8/8 passed). Test report written with real output.
**Decision:** Code and tests complete. Next: Finish stage.

## Finish, 2026-12-12T16:30:59Z
**Student said:** "proceed"
**Done:** Module 2 complete. Implemented retrieval-augmented generation (RAG) over the Finance handbook. The desk now searches the handbook for relevant rules, gives them to Gemini as context, and shows only rules the search actually found as sources. Three functions implemented: `split_into_rules()` (12 rules from handbook), `search()` (TOP_K closest passages by cosine similarity, scores 0-1), `found_rule_ids()` (filters to IDs the search found). All success criteria met. Files staged: build_index.py, handbook_search.py, guide-docs/.
**Decision:** Ready to run key check and commit.
