# Contributing

Thanks for your interest in Atto Studio. The organization is in a bootstrap
phase: most repositories are scaffolds, interfaces may change without notice,
and nothing is released.

## Pull requests

- Keep pull requests focused on one problem. Split unrelated refactors out.
- Describe the motivation, the approach and the limitations.
- Provide **reproducible evidence**: the exact commands you ran, the platform,
  and the actual output. "It works" is not evidence.
- Label every check you report with one of:
  - `VERIFIED` — you ran it and it passed, with the command and outcome recorded;
  - `FAILED` — you ran it and it failed, with the failure included;
  - `NOT_EXECUTED` — you did not run it. Never present an unexecuted check as
    passing.
- Do not claim support for a platform you have not built and tested.
- Do not commit secrets, credentials, private source or generated build output.

## Rust conventions

- `unsafe` is forbidden. Do not add `unsafe` blocks or `#[allow(unsafe_code)]`.
- Treat all external input as untrusted: bound message, line, string and
  collection sizes before or while parsing; reject over-limit input before
  parsing where possible.
- Validate identifiers for both charset and length.
- Fail closed: unknown variants, unsupported versions, missing authorization,
  stale revisions and bad signatures must return explicit errors, never a silent
  fallback.
- Do not panic on untrusted input. Avoid `unwrap()`, `expect()` and unchecked
  slicing on parsed data; use checked arithmetic.
- Use structured errors with stable machine-readable codes. Error messages must
  not include secrets, raw credentials or unbounded attacker-controlled data.
- Spawn subprocesses with argv arrays only. Never interpolate into a shell
  (`sh -c`, `cmd /c`).
- Compare tokens and digests with constant-time comparison when equality is a
  secret check.
- Document public items. Keep tests deterministic: fixed fixtures, fixed seeds,
  no network.

## CI expectations

- Pull requests must pass the repository's CI: `cargo fmt --all -- --check`,
  `cargo clippy --all-targets --all-features -- -D warnings` and
  `cargo test --all-targets --all-features`.
- CI runs with read-only permissions. Do not add write permissions or
  `pull_request_target` triggers.
- Third-party actions must be pinned to a full commit SHA with a version
  comment, and workflows must declare minimal top-level permissions.
- New behavior needs tests, including explicit negative tests.

## Licensing

License selection is pending across the organization. Public visibility is **not**
a license grant. By contributing you confirm you have the right to submit the
work; licensing terms will be documented before any release.
