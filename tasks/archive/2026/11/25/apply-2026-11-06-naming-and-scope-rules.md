# Apply the 2026-11-06 naming and scope rules across methodfinder

**Done:** 2026-11-25 (work commit; the archive move follows). Source: the maintainer
(William Emerison Six <billsix@gmail.com>, 2026-11-06), who asked for the survey in
geometricalgebra and then "add a similar task to every other python project in opt"; run
on 2026-11-25 as the second repository of six, after the mvp task.

## What this did

Five rules entered the shared Python standard on 2026-11-06
(github.com/billsix/runClaudeInContainer,
`tasks/reference/coding-standards/python-coding-standard.md`: "Inline a value used once,
and name it in a comment instead of a binding" and "What earns an extraction"): inline a
binding used once; a binding used twice does not automatically earn a name; declare a
name at the point of use; nest a helper with one caller inside that caller; shadow
deliberately when nesting. The task surveyed `src/methodfinder/` and `tools/` and
refactored without changing behaviour.

## Decisions

- **Survey first, then discretion; a helper a test imports stays at module level**
  (William Emerison Six <billsix@gmail.com>, 2026-11-24, for the mvp task; applied to
  all six repositories).
- **Survey:** `tasks/adhoc/apply-2026-11-06-naming-and-scope-rules/discover.py` (an
  `ast` walk, generalized from the mvp script to take repository-relative paths) wrote
  71 leads: 28 `ONCE`, 30 `TWICE`, 1 `FAR`, 12 `ONE_CALLER`.
- **Left alone, whole files:** `tools/check_local_annotations.py` (a shared, vendored
  tool; `CLAUDE.md` says to edit the canonical copy in
  github.com/billsix/runClaudeInContainer and re-copy, keeping the files byte-identical,
  so its roughly 45 leads are the canonical copy's, not this repository's) and
  `src/methodfinder/methodfinder-test.py` (excluded from the gate and owned by
  `tasks/migrate-unit-tests-to-doctests.md`).
- **Inlined (rule 1):** `default_modules` in `_Foo.__eq__`, with a comment naming the
  list; `o1_iter` and `o2_iter` in
  `_test_for_equality_nestedly_and_block_implicit_bool_conversion` (the comment above
  the `try` already explains them); `direct` in `tools/behavior_diff.py`.
- **Nested (rule 4), by `nest_one_caller.py` (the shared tool in
  runClaudeInContainer):** into `_find_impl`: `_builtins_sweep`, `_permutations` and
  `_attribute_sweep`; into `_attribute_sweep`: `_attribute_should_be_tested` and
  `_pretty_print_results` (a cascade); `capture_find` into `main` in
  `tools/behavior_diff.py`. The tool skipped two helpers with a doctest
  (`_test_for_equality_nestedly_and_block_implicit_bool_conversion`, `_repr_arg_list`).
  A second run found nothing to nest. The nested helpers keep their parameter names
  (`first_object`, `rest_objects`, `expected_value`), which are the same values the
  caller holds, so the shadowing is deliberate.
- **Left alone, with the reason:** the lookup tables in `_pretty_print_results`
  (`to_skip_dict`, `prefix_syntax`, `to_skip_list`, `infix_builtins`: tables whose name
  says what they are); the `with ... as out` / `as err` targets (a `with` target needs
  its name); loop variables; `arg_list` in `_builtins_sweep` and `result` in
  `_attribute_sweep` (two uses that a single expression does not absorb); the public
  `find` DSL and its dunders (externally fixed names).
- **One string literal** that the formatter cannot wrap (the
  `"# to use the "in" syntax ..."` line, 94 columns after the deeper indent) was split
  into two adjacent literals with the same content.

## Result

- Applied: the inlines and nestings above; behaviour is unchanged.
- `tasks/reference/find-algorithm.md` now says which helpers are nested and no longer
  cites line numbers for them (the numbers had drifted).

## Verification (containerized, 2026-11-25)

`make format` exit 0 (ruff check, ruff format, ty), `make type-check` exit 0,
`make test` 16 tests OK, and `tools/behavior_diff.py` (the repository's
differential-output oracle, 34 query cases with direct `_find` calls) printed identical
snapshots before and after: an empty diff.
