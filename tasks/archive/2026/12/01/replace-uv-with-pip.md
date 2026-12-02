# Install the image's Python packages with pip, not uv

**Archived:** 2026-12-01

**Part of:** github.com/billsix/runClaudeInContainer `tasks/archive/2026/12/01/replace-uv-with-pip-in-python-image-advice.md` (the decision and the new rule)

The image no longer uses uv. setuptools/wheel go into the `--system-site-packages` `/venv` with
`pip install --force-reinstall` (so the venv has its own copies, as uv gave it), and the editable
self-install in the `Dockerfile`, `entrypoint/shell.sh` and the `format`/`type-check` recipes is
`pip install --quiet --no-deps --no-index --no-build-isolation -e .`. The image sets
`PIP_DISABLE_PIP_VERSION_CHECK=1`, since the shell entries run offline. `uv` left
`entrypoint/01-install-base.sh`, `CLAUDE.md` and `tasks/reference/architecture-overview.md`.

numpy (test-only) still comes from dnf through `--system-site-packages`; whether to keep that is
runClaudeInContainer `tasks/decide-system-packages-per-project.md`.

**Checked 2026-12-01 (nested):** `make image`, `make test`, `make type-check` and `make format`
all exit 0, and `make format` changed nothing. Through `make shell-exec`, `import methodfinder`
resolves to the mounted `src/`, and `/venv` holds one `setuptools` (84.2.1) and one `wheel`
(0.48.0). No CI workflow.

This repo's `CLAUDE.md` restates the stage-only default; the commits follow the maintainer's
explicit batch authorization for this work.
