# .github — repository contract

Organization governance for [Atto Studio](https://github.com/atto-studio), a native Rust desktop IDE and model-independent agent harness.

## What this contract pins

`tests/readme_contract.rs` treats the README as this repository's public
contract and fails when it drifts:

1. The README has exactly one H1, and it is `# .github`.
2. The required `##` sections are present, in this order:
   - `Status`
   - `Verification record`
   - `Scope`
   - `Security and correctness requirements`
   - `Qualification criteria`
   - `First implementation milestone`
   - `Ecosystem`
   - `Engineering principles`
   - `Roadmap`
   - `Building and testing`
   - `Earlier verification record (2026-12-16)`
   - `Contributing`
3. No other `##` sections exist.

## Why

The 12-section shape (status, verification record, scope, security and correctness requirements, qualification criteria, first implementation milestone, ecosystem, engineering principles, roadmap, building and testing, earlier verification record (2026-12-16), contributing) is what makes this repository's README comparable with its sibling capability repos. The contract test pins exactly that shape.

## Running it

`cargo test` from the repository root. CI runs `cargo test --all-targets`
via `.github/workflows/contracts.yml`. The crate has no library code — it
exists so the contract is checked by the same command as every other Rust
repository in the org.

## Changing the contract

Add, remove or reorder sections in the README **and** update
`tests/readme_contract.rs` (the `REQUIRED_SECTIONS` list) in the same
change. A PR that changes only one side should fail CI, which is the point:
the README shape is a decision, and decisions get review.
