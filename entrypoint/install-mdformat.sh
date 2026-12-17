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
# PYTHON names the interpreter the venv is made from (default python3). The venv
# records that interpreter's path, so it must be one that stays in the image: an EL9
# base, whose python3 is too old for the pins, passes PYTHON=python3.11.
#
# Canonical copy: github.com/billsix/runClaudeInContainer entrypoint/; every project
# carries a byte-identical copy (tasks/reference/soft-line-length.md there).
set -euo pipefail
requirements="$(dirname "$0")/mdformat-requirements.txt"
python="${PYTHON:-python3}"
command -v "$python" >/dev/null || dnf install -y "$python"
command -v git >/dev/null || dnf install -y git-core
"$python" -m venv /opt/mdformat
/opt/mdformat/bin/pip install --no-cache-dir --disable-pip-version-check -r "$requirements"
ln -sf /opt/mdformat/bin/mdformat /usr/local/bin/mdformat
mdformat --version
