# Module 5 Audit Trail

## Start, 2026-12-14T09:53:28Z
**Student said:** 
```
<role>

Act as a careful Python engineer pairing with me. I am a student learning how a person stays in charge of an AI system's decisions, so explain your choices in plain words as you go.

</role>

<context>

FinnacleDesk is a Finance help desk that runs on my laptop. In Module 4, claims that can't be approved automatically are marked for the manager's review. In this module the manager decides them, by opening an Approve or a Reject link and pressing Confirm.

Two things must be true, and both are enforced in code. A link can't be forged or altered: each one carries an HMAC-SHA256 signature made with a secret key that only the desk holds, so changing a single character breaks it. And only the first decision counts: if the manager clicks Approve twice, or Approve and then Reject, the second click changes nothing, even if both arrive at the same moment.

Those two pieces are mine: four functions in `links.py`.

</context>

<given>

These files are given and already work. Read them before you plan, and use them as they are:

- `links.py`: the four empty functions, `sign()`, `make_token()`, `check_token()` and `record_decision()`. Their docstrings are the contract, including the token's exact form.

- `approvals.py`: holds the secret key in `data/approval.key`, stores each link's expiry, and calls your functions. Its commands `uv run approvals.py list` and `uv run approvals.py decide "<link>"` test the links from the terminal.

- `approval_pages.py`: the manager's pages, `/manager` and `/approve`.

- `tests/test_module5.py`: the tests your work must pass. They are locked: don't change them. If you want an extra test, add it in a new file.

</given>

<task>

Fill in the four functions in `links.py`.

</task>

<rules>

- Use Python's `hmac` and `hashlib` modules for the signature, and compare signatures with `hmac.compare_digest`, never `==`, so the time taken doesn't reveal how much of a forged signature was right.

- "First click wins" is one guarded UPDATE whose WHERE clause includes `status = 'manager_review'`; its row count says whether this click was first. Don't read the status first and then write: two clicks at the same moment could both pass the read.

- `record_decision()` doesn't commit; `approvals.py` runs it inside its own transaction.

- Never print, log or commit the key. `data/approval.key` is already in `.gitignore`.

- Change only `links.py`.

</rules>

<success_criteria>

The module is done when all of these are true, each shown with real output you have just printed:

1. `uv run pytest tests/test_module5.py` passes.

2. `uv run pytest` passes every test, including the earlier modules'.

3. `uv run approvals.py list` shows a waiting claim with an Approve and a Reject link (Sneha's RC-10, filed in Module 4's done checks). If the list is empty because you already decided that claim earlier in this module, don't file anything: quote the output you printed then. Only if no claim has been waiting at any point, file it first: `uv run ask.py --receipt receipts/RC-10.png --as E013`, then `uv run ask.py "Yes, file it" --as E013`.

4. `uv run approvals.py decide "<the Approve link>"` prints "Decision recorded: approved", and running it again prints "Decision already recorded".

5. `uv run check.py` passes every line.

</success_criteria>

<how_we_work>

Follow the classroom G.U.I.D.E. workflow in `.kiro/steering/`. Before you write the requirements, ask me your questions in the questions file, and list any assumptions you are making. This module has one deliverable, the four functions in `links.py`; suggest anything more at the end in one line instead of building it.

</how_we_work>
```

**Done:** Read guide-state.md (created it, as this is Module 5's start), the given files (links.py with empty functions, approvals.py that calls them, approval_pages.py for the manager's web pages, and test_module5.py with the locked tests), and started the audit trail.

**Decision:** Moving to Requirements stage. I will write requirement verification questions next, then wait for your answers before writing the requirements document.

## Requirements, 2026-12-14T10:04:50Z
**Student said:** "proceed"
**Done:** Accepting all recommended answers (B, C, B, B, B, A) and all assumptions.
**Decision:** Writing requirements.md now.

## Requirements approval, 2026-12-14T10:06:32Z
**Student said:** "proceed"
**Done:** Requirements document written with six functional requirements (HMAC signature, token creation, structure validation, signature verification, expiry check, first click wins) and three guardrails (no timing attacks, atomic decisions, no key exposure). All checklist items passed.
**Decision:** Requirements approved. Moving to execution plan.

## Execution plan, 2026-12-14T10:08:06Z
**Student said:** "proceed"
**Done:** Execution plan written, covering the four functions to fill in (sign, make_token, check_token, record_decision), the five tests to run, and what will not be changed. All checklist items passed.
**Decision:** Execution plan approved. Moving to code generation plan.

## Code generation plan, 2026-12-14T10:09:39Z
**Student said:** "proceed"
**Done:** Code generation plan written with 11 steps covering imports, the four function implementations, running tests, and writing the test report. All checklist items passed (hmac.compare_digest for signatures, one guarded UPDATE for first click wins, no commit in record_decision).
**Decision:** Code generation plan approved. Starting implementation.

## Code and test run, 2026-12-14T10:47:38Z
**Student said:** "Please make sure guide-docs/guide-state.md and audit.md are up to date. Then run git add -A and check the staged files for keys with this one command, which prints file names only: git grep --cached -lE "AIza[0-9A-Za-z_-]{30}|lsv2_[a-z]{2}_". Never open or search .env. If the command lists no files, show me the staged files, then commit with the message "Module 5: the manager decides". and finish it aslo"
**Done:** Implemented all four functions in links.py (sign, make_token, check_token, record_decision). All tests pass: Module 5 tests (9 passed in 0.18s), all tests (59 passed in 67.76s), and check.py (9/9 checks passed). Terminal commands verified: approvals.py list showed waiting claim EXP-0037 with links, approvals.py decide recorded the first decision as approved, second click printed "Decision already recorded".
**Decision:** All checklist items passed. Updating state file and preparing to commit.

## Finish, 2026-12-14T10:49:00Z
**Student said:** (continuing from previous message)
**Done:** Updated guide-state.md and audit.md. Staged all files. Key check found no keys (exit code 1). Staged files: guide-docs/audit.md, guide-docs/build/plans/code-generation-plan.md, guide-docs/discover/plans/execution-plan.md, guide-docs/discover/requirements/requirement-verification-questions.md, guide-docs/discover/requirements/requirements.md, guide-docs/guide-state.md, links.py. Verified data/approval.key is in .gitignore. Committed with message "Module 5: the manager decides" (commit 9083831, 7 files changed, 457 insertions).
**Decision:** Module 5 complete.
