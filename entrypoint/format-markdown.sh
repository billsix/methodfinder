#!/usr/bin/env bash
# Rewrap the repo's Markdown with mdformat: every file git tracks, and every new one it
# does not ignore, so a file is formatted before its first commit. Run from the repo root.
#
# Width, list numbering and table style are in the root .mdformat.toml, so this script
# and a hand run of `mdformat FILE` agree. The paths to leave alone (vendored trees,
# frozen tasks/review/ records) are in the root .mdformat-exclude, one git glob per
# line, because mdformat refuses .mdformat.toml's `exclude` key below Python 3.13 and
# the EL9 images have 3.11. A repo without that file formats every .md.
# mdformat renders each file before and after and refuses to write one whose HTML
# would change. Inside a container image mdformat must be installed
# (entrypoint/install-mdformat.sh), so a missing or broken one fails there; on a host
# without it this prints a note and succeeds. Never format by other means when it
# fails: another formatter, or another mdformat version, wraps differently.
#
# One pipeline, so its exit status is the result. Canonical copy:
# github.com/billsix/runClaudeInContainer entrypoint/; every project carries a
# byte-identical copy (tasks/reference/soft-line-length.md there).
set -u
if ! mdformat --version >/dev/null 2>&1; then
    echo "format-markdown.sh: mdformat is missing or cannot start; rebuild the image" \
        "(entrypoint/install-mdformat.sh) rather than formatting another way" >&2
    if [ -e /run/.containerenv ] || [ -e /.dockerenv ]; then exit 1; fi
    exit 0
fi
excludes=()
if [ -f .mdformat-exclude ]; then
    while IFS= read -r pattern; do
        case $pattern in
        '' | '#'*) ;;
        *) excludes+=(":(exclude,glob)$pattern") ;;
        esac
    done <.mdformat-exclude
fi
# A deleted file is listed until its deletion is staged, and mdformat formats nothing at
# all when it is given a name that does not exist.
git -c safe.directory='*' ls-files -z --cached --others --exclude-standard \
    -- '*.md' "${excludes[@]}" |
    while IFS= read -r -d '' file; do
        if [ -e "$file" ]; then printf '%s\0' "$file"; fi
    done | xargs -0 -r mdformat
