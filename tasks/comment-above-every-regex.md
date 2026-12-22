# A comment above every regular expression

**Completed:** 2026-12-22, on branch `regex-comments-2026-12-22` (William Emerison Six
<billsix@gmail.com>, 2026-12-22: approved the fan-out,
`tasks/archive/2026/12/22/comment-above-every-regex-fan-out.md` in
github.com/billsix/runClaudeInContainer).

## What was done

Every regular expression in this repository's own code got a plain-words comment above
it, per "A regular expression gets a comment above it" in
github.com/billsix/runClaudeInContainer `tasks/reference/code-style-conventions.md`.
`tasks/adhoc/comment-above-every-regex/discover.sh` (the fan-out's discovery script,
plus `--extended-regexp` and the C, JavaScript and Emacs Lisp idioms) listed one site in
`data/regex-sites.txt`; one comment was added. The script and its list were removed when
this task was archived; they are in the work commit.

- The one site is the `help` target's `grep --extended-regexp` in `Makefile`, which
  lists each target with a `## description` comment; its comment went above
  `.PHONY: help`, outside the recipe.
- Nothing was excluded beyond the fan-out's standing exclusions (vendored trees,
  Markdown, `tasks/review/`, `tasks/archive/`).

## Verification

`make help` still prints the target list (the comment is a Make comment, not a recipe
line). No code that runs was changed, so no image was built.
