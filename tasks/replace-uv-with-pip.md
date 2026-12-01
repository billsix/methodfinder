# Install the image's Python packages with pip, not uv

**Status:** in progress (go-ahead from William Emerison Six <billsix@gmail.com>, 2026-12-01)
**Priority:** 3
**Difficulty:** 1
**Part of:** github.com/billsix/runClaudeInContainer `tasks/replace-uv-with-pip-in-python-image-advice.md` (the decision and the new rule)

## BLUF

The image uses uv for two things: putting setuptools/wheel into the `--system-site-packages`
`/venv`, and the editable self-install (`Dockerfile`, `entrypoint/shell.sh`, the `format` and
`type-check` recipes). Switch both to pip and drop `uv` from `entrypoint/01-install-base.sh`. Done
means no uv in the build, and `make test`, `make format` and `make type-check` pass.

## Context

- numpy (test-only) deliberately comes from dnf and is seen through `--system-site-packages`; that
  stays. Whether to keep using Fedora packages this way is runClaudeInContainer
  `tasks/decide-system-packages-per-project.md`.
- setuptools/wheel go in with `pip install --force-reinstall`, so the venv gets its own copies, as
  uv gave it (runClaudeInContainer `tasks/reference/python-coding-standard.md`, "Pin direct
  dependencies").
- Docs naming uv: `CLAUDE.md` and `tasks/reference/architecture-overview.md` (image contents).
