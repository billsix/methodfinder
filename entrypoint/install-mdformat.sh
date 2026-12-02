#!/usr/bin/env bash
# Install mdformat, the Markdown formatter that `make format` runs, into its own venv
# at /opt/mdformat, pinned by mdformat-requirements.txt (every package, transitive ones
# included), and link /usr/local/bin/mdformat. Its own venv keeps it apart from any
# project /venv and its constraints.
#
# The Dockerfile bind-mounts this script and the requirements file into one RUN, as
# /usr/local/bin/install-mdformat.sh and /usr/local/bin/mdformat-requirements.txt.
# Host-runnable too: `sudo bash entrypoint/install-mdformat.sh`.
#
# Canonical copy: github.com/billsix/runClaudeInContainer entrypoint/; every project
# carries a byte-identical copy (tasks/reference/soft-line-length.md there).
set -euo pipefail
requirements="$(dirname "$0")/mdformat-requirements.txt"
command -v python3 >/dev/null || dnf install -y python3
command -v git >/dev/null || dnf install -y git-core
python3 -m venv /opt/mdformat
/opt/mdformat/bin/pip install --no-cache-dir --disable-pip-version-check -r "$requirements"
ln -sf /opt/mdformat/bin/mdformat /usr/local/bin/mdformat
mdformat --version
