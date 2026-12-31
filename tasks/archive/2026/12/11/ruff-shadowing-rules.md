# Turn on ruff's shadowing rules

**Created and completed:** 2026-12-11 (William Emerison Six <billsix@gmail.com> decided
the rule; the agent applied it in the overnight batch on branch `ruff-shadowing-rules`).
**Source:** github.com/billsix/runClaudeInContainer
`tasks/archive/2026/12/11/python-error-on-shadowed-names.md` (the rule, "Shadowing a
builtin is an error" in its
`tasks/reference/coding-standards/python-coding-standard.md`, and the sweep of every
Python project of the maintainer's).

## What was done

`pyproject.toml` gained the six rules. There were no findings.

## Verification

`make format` passed in the `methodfinder` image.
