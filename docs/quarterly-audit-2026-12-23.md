# Quarterly re-audit — 2026-12-23

Baseline re-run across all 24 atto-studio repos on `main`, after the
Windows CI rollout (reusable `rust-ci.yml` v1.1.0), the Wave 1/2
actor-runtime work, and the header-profile implementation.

## Results

- **23 Rust crates** (`cargo fmt --all -- --check`,
  `cargo test --all-targets --all-features`,
  `cargo clippy --all-targets --all-features -- -D warnings`):
  all green. `atto-studio-memory.rs` required
  `cargo clean -p libsqlite3-sys` (stale bindgen cache) before
  passing; this is a local-cache issue, not a code regression.
- **`.github/tools/governance-check`** and
  **`atto-studio.github.io/tools/site-check`**: fmt, tests, and
  clippy all green.
- **Drift checks**: no workflow still pins
  `atto-studio/.github/.github/workflows/rust-ci.yml@main` (all
  pinned to `v1.1.0`); every repo has an MIT `LICENSE`.
- **Versions**: all repos at `0.0.1` except `atto-harness.rs` at
  `0.1.0` (pilot, `publish` still `false` everywhere). Fleet-wide
  rollout tracked in `atto-studio/atto-harness.rs#14`.

## Known open items (not regressions)

- `atto-lang/atto-source.js#1353` remains blocked by 88 pre-existing
  repo-wide Python-policy violations in the `declaration-integrity`
  check (tracked in `atto-lang/atto-source.js#1365`).
- Build-server GHA execution remains disabled by default; staging
  enablement steps are documented in
  `ORESoftware/k8s-cluster` `build-server-rs/docs/gha-workflow-certification.md`.
- Header-profile qualification gates 1, 3, 4, 5, 7 remain
  NOT_EXECUTED (see `atto-lang/atto-spec` header-ratification-v1).
