# .github

Organization governance for [Atto Studio](https://github.com/atto-studio), a native Rust desktop IDE and model-independent agent harness.

## Status

> Status: initial hardened scaffold. The org profile, security, contribution and code-of-conduct policies, issue forms, pull-request template, Dependabot config, reusable Rust CI workflow and a dependency-free structural validator are implemented. `python3 scripts/validate_governance.py` passes locally (96 assertions). Governance CI passes on GitHub Actions, and no release is published.

Implemented and tested locally:

- `profile/README.md` — organization profile with a grouped repository table and honest bootstrap status.
- `SECURITY.md`, `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md` — policies (private reporting, evidence labels, Contributor Covenant 2.1 adaptation).
- `.github/ISSUE_TEMPLATE/` — `bug_report.yml`, `feature_request.yml`, `config.yml`.
- `.github/PULL_REQUEST_TEMPLATE.md` — evidence checklist.
- `.github/dependabot.yml` — weekly `github-actions` updates.
- `.github/workflows/rust-ci.yml` — reusable `workflow_call` Rust CI with read-only permissions and a pinned `actions/checkout`.
- `.github/workflows/ci.yml` — validates the governance repo with `python3 scripts/validate_governance.py` (standard library only).
- `scripts/validate_governance.py` — structural validator: required files, no `pull_request_target`, no `secrets.`, read-only top-level permissions, 40-hex-SHA pinned actions, issue-form shape, Dependabot shape, profile honesty checks.

Limitations / not implemented:

- Governance CI has run successfully on `ubuntu-latest`; the reusable Rust CI workflow has not been invoked. YAML is checked structurally, not with a full YAML parser (PyYAML is not a dependency).
- The repository is not protected by org rulesets or branch protection from this repo alone.
- Third-party linting of the Python script is not configured; it was only executed locally.
- Licensing is pending; there is intentionally no `LICENSE` file.

## Verification record

- Date: 2026-12-20
- Platform: macOS 26.6.2 arm64 (Apple Silicon)
- Implementation revision: `152ae8e61c052f42064aa98fc0e66b4d902afecf` (this README status update is the following documentation-only commit)

| Check | Outcome |
| --- | --- |
| Governance validator: `python3 scripts/validate_governance.py` | VERIFIED (PASS: checked 96 governance assertions across 13 files) |
| Governance CI on `ubuntu-latest` | VERIFIED (run 50699852825 passed for revision `b52a07a238ee82a14886473af43340f080c16df0`) |
| Reusable Rust CI on Linux | NOT_EXECUTED (not invoked by a caller repository) |
| Reusable Rust CI on Windows | NOT_EXECUTED (not invoked) |
| Release artifact publication | NOT_EXECUTED (no release exists) |

## Scope

- Organization profile
- reusable CI
- contribution and security policies
- issue templates

## Security and correctness requirements

Use least-privilege CI permissions, pinned third-party actions, protected secrets and explicit evidence requirements. Never execute untrusted PR code with privileged tokens.

## Qualification criteria

Lint workflows and templates; test permission boundaries before reuse. Record exact revisions, commands and actual outcomes. Unexecuted checks remain NOT_EXECUTED.

## First implementation milestone

Validate workflow and template syntax.

## Ecosystem

- [Desktop IDE](https://github.com/atto-studio/atto-studio.rs): source files, agent chats and terminal tabs in one Rust workspace.
- [Harness](https://github.com/atto-studio/atto-harness.rs): model-independent execution.
- [Internal protocol](https://github.com/atto-studio/atto-studio-protocol.rs): versioned contracts.
- [Atto language and tooling](https://github.com/atto-lang): canonical language and developer services.

## Engineering principles

Local-first, explicit permissions, bounded resources, reproducible evidence and clear ownership boundaries. Do not duplicate desktop components or upstream compiler tooling.

## Roadmap

1. Establish documentation.
2. Define architecture, schemas and fixtures.
3. Implement and qualify the first milestone with positive and negative tests.

## Building and testing

No build step is required. Run the structural validator with the Python 3 standard library:

```sh
python3 scripts/validate_governance.py
```

It exits non-zero and prints each failing assertion if a required file is missing, a workflow uses `pull_request_target` or `secrets.`, top-level permissions are missing or grant write access, an action reference is not pinned to a 40-hex commit SHA with a version comment, or an issue form lacks the expected structure.

## Earlier verification record (2026-12-16)

Superseded by the current verification record above; retained for history.

| Field | Value |
| --- | --- |
| Date | 2026-12-16 |
| Revision | `uncommitted working tree` (base `b54148b`) |
| Platform | macOS arm64 (aarch64-apple-darwin), Python 3.9.6 |
| Command | `python3 scripts/validate_governance.py` |
| Outcome | PASS — `checked 96 governance assertions across 13 files` / `PASS: governance templates and workflows are structurally valid` (exit 0) |
| GitHub Actions execution (CI + reusable workflow) | NOT_EXECUTED — workflow YAML has not been run on GitHub runners |
| Full YAML parse with PyYAML | NOT_EXECUTED — PyYAML is not installed; validator is a dependency-free structural check |
| PyYAML-dependent tooling | NOT_EXECUTED |

## Contributing

Use focused pull requests, document limitations and distinguish executed tests from planned work. Licensing remains pending; public visibility is not a license grant. Report suspected vulnerabilities privately to maintainers; a dedicated disclosure channel is pending. Never commit credentials or private source.
