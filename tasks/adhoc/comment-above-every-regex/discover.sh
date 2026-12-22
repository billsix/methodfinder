#!/usr/bin/env bash
# Lists every regular-expression use in the repository's own code, as path:line:text,
# into data/regex-sites.txt. Run from anywhere; paths are repo-root-relative.
# Skipped: Markdown, vendored third-party trees, frozen review records, archived tasks
# and this task's own folder; the repository-specific exclusions are listed below.
cd "$(git rev-parse --show-toplevel)" || exit 1
out=tasks/adhoc/comment-above-every-regex/data/regex-sites.txt
mkdir -p "$(dirname "$out")"
# Python re.* calls; shell grep -E/-P (short or long option), sed -E/-r, [[ =~ ]];
# Emacs Lisp string-match/re-search/looking-at/replace-regexp; Rust, C++, C POSIX and
# JavaScript regex constructors; JavaScript /.../ literals passed to a string method.
git grep -I -n -E \
    -e '\bre\.(compile|search|match|fullmatch|sub|subn|findall|finditer|split)\(' \
    -e '\b(grep|rg)( +-[a-zA-Z]+)* +-[a-zA-Z]*[EP]' \
    -e '\b(grep|rg)\b.*--(extended|perl)-regexp' \
    -e '\bsed( +-[a-zA-Z]+)* +-[a-zA-Z]*[Er]' \
    -e '\bsed\b.*--regexp-extended' \
    -e '=~' \
    -e '\b(string-match|string-match-p|re-search-forward|re-search-backward|looking-at|replace-regexp-in-string)\b' \
    -e '\bRegex::new\(|std::regex\b|\bregcomp\(|new RegExp\(' \
    -e '\.(replace|replaceAll|match|matchAll|split|search)\(/' \
    -- ':!*.md' ':!**/elpa/**' ':!tasks/review/**' ':!tasks/archive/**' \
    ':!tasks/adhoc/comment-above-every-regex/**' \
    ':!deps/**' ':!third_party/**' ':!**/vendor/**' >"$out"
wc -l <"$out"
