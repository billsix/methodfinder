# Replace British English spellings with American English ones

**Status:** proposed — needs go-ahead

**Priority:** 7

**Difficulty:** 2

**Created:** 2026-12-26 (William Emerison Six <billsix@gmail.com>)

**Source:** conversation, 2026-12-26

## BLUF

Earlier agent sessions wrote British spellings ("colour", "behaviour", "labelled") in
this project's documents, comments and docstrings, and the maintainer writes American
English. Done means the prose this project owns uses the American spellings listed in
github.com/billsix/runClaudeInContainer `tasks/reference/american-english-spelling.md`,
the project's gates pass, and what was deliberately kept is recorded.

## Context (read first)

- **The decision** (William Emerison Six <billsix@gmail.com>, 2026-12-26): make this
  task in every project, to replace the British spellings as that document specifies.
  The two sandboxes were swept the same day (github.com/billsix/runClaudeInContainer
  `tasks/archive/2026/12/26/american-english-spelling.md`); this is the same work here.
- **The rule and the word list:** github.com/billsix/runClaudeInContainer
  `tasks/reference/american-english-spelling.md` (in a sandbox session it is already in
  context). **What a sweep must leave alone:** the same repository's
  `tasks/reference/american-english-spelling-background.md`, "What a sweep leaves
  alone".
- **A first count, 2026-12-26:** a `git grep` for the common British stems, outside
  `tasks/archive/`, `tasks/review/`, vendored Emacs packages, patches and license texts,
  finds 2 words. Most frequent: behaviour (1), relabelled (1). By top-level folder:
  `entrypoint` (1), `tasks` (1). The count includes third-party text, which is not to be
  changed, so the real number is smaller.
- **Whose text it is decides everything.** Change only prose this project owns. Never
  change third-party code or text vendored into the repository, a book or game whose
  words are someone else's, a quotation, a link, a proper name, or a name defined
  elsewhere (an API's `colour` parameter, a data file's `licence` key). Read this
  project's `CLAUDE.md` for which folders are third-party before touching anything.
- **Identifiers are not prose.** A function, file, test or task-slug name of this
  project's own that holds a British spelling is renamed only where every use can be
  found and the gate proves the rename. A name that consumers use (a published API, a
  command-line flag, a file format's field) is a breaking change and waits for the
  maintainer.
- **Records stay as written:** archived tasks and review records are not swept.
- **The scripts.** `discover.sh` (a `git grep` over the British patterns that prints
  each word with its count) and `fix.py` (a rewrite by stem, with a list of kept lines)
  swept the sandboxes. They were one-shot and are in
  github.com/billsix/runClaudeInContainer's git history, under
  `tasks/adhoc/american-english-spelling/`, in the commit "Write American English
  spelling: an always-read list, and a sweep". That repository's
  `tasks/sweep-british-spellings-in-the-project-repositories.md` proposes promoting them
  to one tool; use the tool if it exists by then.
- **A mistake to avoid:** in the sandboxes the first rewrite by stem changed a link
  (`towardsai.net`) and another project's function name. Read every changed line that
  sits in a link, a path or code before staging.

## Plan

1. From this project's `CLAUDE.md` and its folders, list which paths are the project's
   own prose and which are third-party; write the pathspec.
2. Run the discovery over that pathspec, save the word list under
   `tasks/adhoc/american-english-spelling-sweep/data/`, and read it: strike the words
   that are the same in both varieties and the names that must stay.
3. Rewrite, with this project's kept lines added; run it twice (the second run changes
   nothing); read the diff, most carefully the lines in links, paths and code.
4. Run the project's format gate and tests; stage by path.
5. Record what was kept on purpose and the identifiers left for the maintainer.

## Open questions

1. Should this project's own identifiers be renamed where the gate proves it, or only
   prose? Recommendation: prose only, and list the identifiers.
