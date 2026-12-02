# Test the `shell-exec` usage guard in make, not the shell

**Status:** in progress
**Priority:** 3
**Difficulty:** 1
**Created:** 2026-12-02 (William Emerison Six <billsix@gmail.com>)
**Part of:** the fleet fan-out github.com/billsix/runClaudeInContainer `tasks/archive/2026/12/02/fix-shell-exec-cmd-guard.md`

## BLUF

The `shell-exec` usage guard `@[ -n "$(SCRIPT)$(CMD)" ] || { echo ...; exit 2; }` pastes `CMD` into a
shell test, so `make shell-exec CMD='a | b "c"'` fails with `[: missing ']'` and runs the words after
the `|`. Done means each guard below is the make test `$(if $(strip $(SCRIPT)$(CMD)),,$(error ...))`,
keeping its usage text, and `make -n shell-exec` still prints usage.

## Context

Decision (William Emerison Six <billsix@gmail.com>, 2026-12-02): fix it as a fan-out to every project's Makefile. Files:

- `Makefile`
