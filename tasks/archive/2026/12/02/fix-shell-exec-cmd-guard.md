# Test the `shell-exec` usage guard in make, not the shell

**Done:** 2026-12-02 (decision: William Emerison Six <billsix@gmail.com>, 2026-12-02)

**Part of:** the fleet fan-out github.com/billsix/runClaudeInContainer `tasks/archive/2026/12/02/fix-shell-exec-cmd-guard.md`

The `shell-exec` usage guard was a shell test, `@[ -n "$(SCRIPT)$(CMD)" ] || { echo ...; exit 2; }`,
which a `CMD` holding `|` or `"` broke (`[: missing ']'`, then the words after the `|` ran as commands).
Each guard became `$(if $(strip $(SCRIPT)$(CMD)),,$(error <the same usage text>))`, which make
evaluates without a shell. The umbrella's codemod made the edit:

- `Makefile`

Verified with `make -n`: a bare `make shell-exec` stops with the usage line, and
`make -n shell-exec CMD='echo "a b" | tr a x'` expands to the `podman run` line. A `CMD`
still cannot hold a `'` (the payload wraps it in single quotes) and make still expands `$var` in it
(write `$$var`); a script run with `SCRIPT=` has neither limit.
