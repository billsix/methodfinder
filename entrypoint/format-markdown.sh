#!/usr/bin/env bash
# Rewrap the repo's tracked Markdown with mdformat. Run from the repo root.
#
# Width, list numbering, table style and the excluded paths (vendored trees, frozen
# tasks/review/ records) are all in the root .mdformat.toml, so this script and a hand
# run of `mdformat FILE` agree. mdformat renders each file before and after and refuses
# to write one whose HTML would change. Inside a container image mdformat must be
# installed (entrypoint/install-mdformat.sh), so a missing one fails there; on a host
# without it this prints a note and succeeds.
#
# One pipeline, so its exit status is the result. Canonical copy:
# github.com/billsix/runClaudeInContainer entrypoint/; every project carries a
# byte-identical copy (tasks/reference/soft-line-length.md there).
set -u
if ! command -v mdformat >/dev/null; then
    echo "format-markdown.sh: mdformat is not installed (entrypoint/install-mdformat.sh)" >&2
    if [ -e /run/.containerenv ] || [ -e /.dockerenv ]; then exit 1; fi
    exit 0
fi
git -c safe.directory='*' ls-files -z -- '*.md' | xargs -0 -r mdformat
