# Python: wrapped calls stack one argument per line (trailing commas)

**Status:** in progress (overnight batch, 2026-12-04)

**Priority:** 3

**Difficulty:** 2

**Created:** 2026-12-04 (William Emerison Six <billsix@gmail.com>)

## BLUF

The shared Python coding standard says a wrapped call, signature or display stacks its
items one per line, by a trailing comma after the last item
(github.com/billsix/runClaudeInContainer `tasks/reference/python-coding-standard.md`, "A
wrapped call stacks its arguments one per line"). Add those commas with the shared tool
`add_trailing_commas.py` (same repository, `tasks/reference/`), then `ruff format`. Done
means a second run of the tool adds nothing and the gates pass.

## Scope

every tracked `.py` file: `src/`, `setup.py` and `tools/behavior_diff.py`. Left out:
`tools/check_local_annotations.py`, a shared tool kept byte-identical to its canonical
copy in runClaudeInContainer.

## Progress

- [x] `ruff format` on the 2 file(s) that had drifted from the pinned ruff (commit
  `2800220`).
- [x] The tool added 11 commas in 2 files (this commit).
- [ ] `ruff format`, then the gates.
