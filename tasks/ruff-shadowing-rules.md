# Turn on ruff's shadowing rules

**Status:** proposed — decided by the maintainer; part of an authorized batch

**Priority:** 4

**Difficulty:** 2

**Created:** 2026-12-11 (William Emerison Six <billsix@gmail.com>). **Source:**
github.com/billsix/runClaudeInContainer `tasks/python-error-on-shadowed-names.md` (the
rule and the sweep of every Python project of the maintainer's).

## BLUF

Add ruff's shadowing rules (`A001`, `A002`, `A005`, `PLR1704`, `PLW2901`, `F402`) to
this project's ruff lint configuration and fix what they report, so a name that shadows
a Python builtin is an error. Done = the rules are on in `pyproject.toml`, the findings
are fixed (a narrow `noqa` with the reason only for a public parameter, a name dictated
from outside, or an existing public module), and the project's format gate passes.

## Context

- The rule: "Shadowing a builtin is an error" in github.com/billsix/runClaudeInContainer
  `tasks/reference/python-coding-standard.md`. A nested helper reusing its caller's
  names is allowed and not checked.
- Findings with the rules on (ruff 0.17.6 in the sandbox, 2026-12-11): none; the change
  is the configuration only.
