# Additive notes — Rust governance check

Date: 2026-12-20. Branch: `additive-tests-docs-2026-12-20`.

## What was added

- `tools/governance-check/` — a new, standalone, std-only Rust crate
  (`governance-check`, edition 2021, `rust-version = "1.78"`,
  `publish = false`, `unsafe_code` forbidden, `missing_docs` denied,
  Clippy `all` denied). It has no dependencies, so it builds offline.
  - `src/lib.rs` — `REQUIRED_FILES`, `Report`, `check_repo`, and
    `find_python_files`.
  - `src/main.rs` — CLI: `governance-check <repo-root>`, exiting `0`
    when all checks pass, `1` on any failure, `2` on a usage error.
  - `tests/governance_check.rs` — integration tests against synthetic
    temporary repository trees.
- This document, `docs/additive-notes.md`.

No existing file was modified. The existing Python checker
(`scripts/validate_governance.py`) is untouched and remains the deeper
validator.

## What the Rust check does

From the repository root it verifies that these files exist:

- `CONTRIBUTING.md`, `SECURITY.md`, `CODE_OF_CONDUCT.md`
- `.github/PULL_REQUEST_TEMPLATE.md`
- `.github/ISSUE_TEMPLATE/bug_report.yml`,
  `.github/ISSUE_TEMPLATE/feature_request.yml`,
  `.github/ISSUE_TEMPLATE/config.yml`
- `.github/dependabot.yml`

and that no Python files (`.py`) have been added under `tools/`
(the Cargo `target/` directory is skipped). It is deterministic,
uses no network, and does not parse YAML.

## Why Rust (not Python)

- The project direction is Rust-first; a Rust check can be built and
  run with the same toolchain as the rest of the ecosystem, with no
  Python runtime assumption for this smoke check.
- Std-only Rust gives a single, dependency-free binary with no
  install step, and the strict lints (`unsafe_code` forbid,
  `missing_docs` deny, Clippy `all` deny) keep the new code auditable.
- Adding Rust alongside — rather than replacing — the Python script
  preserves the existing, more thorough validation while giving CI a
  fast, independent presence check.

## Remaining gaps

- The Rust check only verifies file *presence* and the absence of
  Python under `tools/`. It does not validate workflow safety
  (permissions, pinned actions, `pull_request_target`), issue-form
  structure, or file contents — that remains the Python checker's job.
- It does not check `README.md`, `profile/README.md`, or the workflow
  files, which the Python checker requires.
- It is not yet wired into any CI workflow (no existing workflow was
  modified).

## Future work

1. Wire `governance-check` into CI as an additional, non-replacing
   step once the crate has been reviewed, keeping the Python checker
   as the authoritative deep validation.
2. Consider porting the highest-value Python checks (e.g. pinned-action
   and read-only-permissions checks) to Rust incrementally, with tests
   ported first, rather than a big-bang rewrite.
3. Add a `--format json` output mode if machine-readable results are
   needed by other tooling.

## .atto fixtures

None were added. This repository has no `.atto` syntax or fixtures, so
there is nothing to test against; any future `.atto` fixtures would
belong in a repository that actually defines that language surface.
