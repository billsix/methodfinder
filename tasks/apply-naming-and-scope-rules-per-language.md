# Apply the naming and scope rules, per language (bash, Python)

**Completed:** 2026-12-23 (William Emerison Six <billsix@gmail.com>), by the agent in an
overnight batch, on branch `naming-and-scope-2026-12-23`. Created 2026-11-25.

**Source:** github.com/billsix/towersofhanoi
`tasks/apply-naming-and-scope-rules-per-language-across-repositories.md` (the fleet task
that wrote this one).

## The rules

Five naming and scope rules, written per language in the coding standards of
github.com/billsix/runClaudeInContainer `tasks/reference/`: inline a binding used once;
a binding used twice does not automatically earn a name; declare at the point of use;
nest a one-caller helper in its caller (in C, a `static` function directly above it; not
in bash); shadow deliberately where the language allows it.

## Outcome

No change.

- **bash:** the survey (`survey_names_and_scope.py --language bash`) returned one lead
  for `entrypoint/`, a false one: `PYTHONPATH=..` in `test.sh` sets the environment of
  the command after it.
- **Python:** swept on 2026-11-25
  (`tasks/archive/2026/11/25/apply-2026-11-06-naming-and-scope-rules.md`). A second
  survey of `src/methodfinder/methodfinder.py` and `tools/behavior_diff.py` found no
  local that is bound once and read once, and only the two one-caller helpers that sweep
  had kept because each has a doctest.

Out of scope: `tools/check_local_annotations.py`, a copy of the canonical tool in
github.com/billsix/runClaudeInContainer.

## Verification

None needed: no code changed.
