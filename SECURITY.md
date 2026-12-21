# Security policy

Atto Studio is in a bootstrap phase. There are no supported releases yet, and no
security support commitment is implied by this document.

## Reporting a vulnerability

Please report suspected vulnerabilities privately. Do **not** open a public
issue containing exploit details, proof-of-concept code or sensitive data.

- Preferred: use GitHub's **private vulnerability reporting** on the affected
  repository (Security → Advisories → Report a vulnerability). This keeps the
  report visible only to repository maintainers.
- Alternative: contact the maintainers directly through the organization's
  published maintainer contact. A dedicated security disclosure channel is
  pending and will be documented here when established.

Include, where possible:

- the affected repository and revision;
- a minimal reproduction or clear description of the issue;
- the impact you believe is possible;
- any suggested remediation;
- how you would like to be credited.

We will acknowledge reports on a best-effort basis. Because the project has no
released versions, there is no coordinated disclosure timeline or bounty program.

## Scope

In scope includes, but is not limited to:

- memory-safety or logic flaws in Rust code (the codebase forbids `unsafe`);
- bypasses of protocol version negotiation, size bounds or identifier
  validation;
- authentication or authorization bypasses, including transport credentials
  treated as session identifiers;
- capability escalation by external agents or extensions;
- command injection through subprocess handling (argv-only execution is
  required);
- secret leakage in errors, logs, fixtures or committed files.

## Handling secrets

- Never commit credentials, tokens, private keys or private source.
- Never place secrets in error messages, logs, fixtures or test data.
- Report any accidental secret exposure privately so it can be rotated.

## Supported versions

No versions have been released. The table below is intentionally empty until a
release and support policy exist.

| Version | Supported |
| --- | --- |
| (none released) | No |

## Disclosure

A dedicated disclosure channel and process are pending. Until then, use GitHub
private vulnerability reporting and do not publish exploit details.
