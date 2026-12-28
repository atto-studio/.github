## Summary

<!-- What does this change do, and why? Keep it focused on one problem. -->

## Scope

<!-- Affected repositories/components, and explicit non-goals. -->

## Evidence

Label every check you report. Do not present an unexecuted check as passing.

- [ ] `VERIFIED` — command and outcome recorded below
- [ ] `FAILED` — failure recorded below (explain why the PR is still useful)
- [ ] `NOT_EXECUTED` — not run (explain why)

```text
# Exact commands and actual output
```

## Checklist

- [ ] No `unsafe` code added.
- [ ] Untrusted input is bounded and validated; no panics on untrusted input.
- [ ] Fail-closed behavior for unknown variants, versions, stale revisions and
      missing authorization.
- [ ] Errors carry stable codes and no secrets or unbounded attacker data.
- [ ] Subprocesses use argv arrays only (no shell interpolation).
- [ ] New behavior has positive and negative tests with deterministic fixtures.
- [ ] Public items are documented.
- [ ] No secrets, credentials, private source or build output committed.
- [ ] `cargo fmt --all -- --check`, `cargo clippy --all-targets --all-features
      -- -D warnings` and `cargo test --all-targets --all-features` pass (or
      reason recorded above).
- [ ] Workflow changes keep `permissions: contents: read` and pin third-party
      actions to a 40-hex commit SHA.

## Limitations

<!-- Known gaps, follow-up work and anything not covered by tests. -->
