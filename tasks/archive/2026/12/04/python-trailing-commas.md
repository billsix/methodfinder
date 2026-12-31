# Python: wrapped calls stack one argument per line (trailing commas)

**Created:** 2026-12-04 (William Emerison Six <billsix@gmail.com>). **Done:**
2026-12-04, overnight batch, branch `overnight-2026-12-04`.

## What was done

The shared Python coding standard says a wrapped call, signature or display stacks its
items one per line, by a trailing comma after the last item
(github.com/billsix/runClaudeInContainer
`tasks/reference/coding-standards/python-coding-standard.md`, "A wrapped call stacks its
arguments one per line"). The shared tool `add_trailing_commas.py` (same repository,
`tasks/reference/`) added the commas, and `ruff format` stacked them.

- **Scope:** every tracked `.py` file: `src/`, `setup.py` and `tools/behavior_diff.py`.
  Left out: `tools/check_local_annotations.py`, a shared tool kept byte-identical to its
  canonical copy in runClaudeInContainer.
- **Baseline:** 2 file(s) had drifted from the pinned ruff; commit `2800220` formatted
  them first.
- **Commits:** 11 commas in 2 files, then `ruff format` (`87a423a`). A second run of the
  tool added nothing. The format commits are in `.git-blame-ignore-revs`.
- **Gates:** `entrypoint/format.sh` (ruff, ty, mdformat) clean; the 16 tests pass.
