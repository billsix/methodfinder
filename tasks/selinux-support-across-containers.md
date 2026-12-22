# Make this project's containers build and run under SELinux

**Status:** proposed — needs go-ahead

**Priority:** 5

**Difficulty:** 3

**Created:** 2026-12-22 (William Emerison Six <billsix@gmail.com>)

**Depends on:** github.com/billsix/runClaudeInContainer
`tasks/selinux-support-across-containers.md`, which settles the rule for each kind of
mount. Do not start before its reference doc,
`tasks/reference/selinux-and-containers.md`, exists.

## BLUF

Check every mount in this project against the shared SELinux rules and fix the ones that
break them. Done means the image builds, and each `make` target that runs a container
works, on a host where `getenforce` prints `Enforcing`.

## Context

- The rules, the online research and what was measured are in the runClaudeInContainer
  task. One question is still open there: whether a Dockerfile `RUN --mount` needs a `z`
  flag. Podman accepts the flag and Docker rejects it, so do not add it here before that
  is settled.
- `:z` labels files for every container, `:Z` for one container only, and
  `--security-opt label=disable` turns the confinement off for that container.

**This repo on 2026-12-22**, from a text search (leads, not proven failures):

- Files that build an image: 1

  - `Dockerfile`

- Bind mounts on a Dockerfile `RUN`: 3, of which 0 carry a relabel option.

- Run mounts in Makefiles and scripts: 8 with `:Z`, 1 with `:z`, 0 with neither.

- SELinux flags on container runs: 0

A mount with neither label is correct when its container runs with `label=disable`, and
for a socket, which must not be relabelled.

## Plan

- [ ] Read `tasks/reference/selinux-and-containers.md` in runClaudeInContainer.
- [ ] Check each mount above against it, and search for any that the survey missed.
- [ ] Fix the ones that differ. Where a mount differs on purpose, say why in a comment
  beside it.
- [ ] `[HOST]`, enforcing: `make image`, then each target that runs a container. For a
  denial, read `ausearch -m avc -ts recent`.

A sandbox run proves nothing here: it runs with `label=disable`.

## Open questions

None here; the shared ones are in the runClaudeInContainer task.
