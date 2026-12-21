# Atto Studio

Atto Studio is a native Rust desktop IDE with a model-independent AI coding agent
harness and a surrounding ecosystem of protocols, services and assurance tooling.
The editor, agent loop and document model are built in Rust; model providers are
adapters behind a stable harness interface, so the IDE is not tied to a single
vendor.

Atto Studio integrates with the [atto-lang](https://github.com/atto-lang) tooling
family — `attoc`, `atto-index.rs`, `atto-profiler.rs`, `atto-debugger.rs` and
`atto-coverage.rs` — for the Atto language's compiler, indexing, profiling,
debugging and coverage services. Those tools remain owned upstream; Atto Studio
consumes their interfaces rather than duplicating them.

> **Status:** bootstrap scaffolds; no releases yet. Each repository currently
> contains a documentation spec and an initial hardened scaffold with local tests
> where applicable. Nothing here is production-ready, and no compatibility or
> support guarantee is implied. See each repository's README for its own verified
> status and explicit non-claims.

## Repositories

### IDE & harness

| Repository | Description |
| --- | --- |
| [atto-studio.rs](https://github.com/atto-studio/atto-studio.rs) | Native Rust desktop IDE: source files, agent chats and terminal tabs in one workspace. |
| [atto-harness.rs](https://github.com/atto-studio/atto-harness.rs) | Model-independent agent harness: the execution loop behind the IDE. |
| [atto-agent.rs](https://github.com/atto-studio/atto-agent.rs) | Concurrent agent runtime for tool calls, sessions and cancellation. |
| [atto-code.rs](https://github.com/atto-studio/atto-code.rs) | Headless and terminal coding agent built on the harness. |
| [atto-studio-models.rs](https://github.com/atto-studio/atto-studio-models.rs) | Model provider adapters behind a stable harness interface. |

### Protocols & runtime

| Repository | Description |
| --- | --- |
| [atto-studio-protocol.rs](https://github.com/atto-studio/atto-studio-protocol.rs) | Typed internal service contracts: revisions, patches, sessions and events. |
| [atto-studio-agent-protocol](https://github.com/atto-studio/atto-studio-agent-protocol) | External agent interoperability: framed messages, capabilities and transcripts. |
| [atto-studio-mcp.rs](https://github.com/atto-studio/atto-studio-mcp.rs) | Model Context Protocol integration for tools and resources. |
| [atto-studio-sandbox.rs](https://github.com/atto-studio/atto-studio-sandbox.rs) | Secure tool execution with explicit, bounded grants. |
| [atto-studio-remote.rs](https://github.com/atto-studio/atto-studio-remote.rs) | Remote development daemon for headless and distributed sessions. |
| [atto-studio-collab.rs](https://github.com/atto-studio/atto-studio-collab.rs) | Collaborative document editing on top of the internal protocol. |

### Services & ecosystem

| Repository | Description |
| --- | --- |
| [atto-studio-server.rs](https://github.com/atto-studio/atto-studio-server.rs) | Headless hosted harness service. |
| [atto-studio-registry.rs](https://github.com/atto-studio/atto-studio-registry.rs) | Extension and skill registry. |
| [atto-studio-extensions.rs](https://github.com/atto-studio/atto-studio-extensions.rs) | Extension SDK and isolation model. |
| [atto-studio-memory.rs](https://github.com/atto-studio/atto-studio-memory.rs) | Persistent agent memory. |
| [atto-studio-distribution](https://github.com/atto-studio/atto-studio-distribution) | Packaging and release engineering. |

### Assurance

| Repository | Description |
| --- | --- |
| [atto-studio-formal](https://github.com/atto-studio/atto-studio-formal) | Formal assurance for protocol and harness invariants. |
| [atto-studio-benchmarks](https://github.com/atto-studio/atto-studio-benchmarks) | Reproducible performance benchmarks. |
| [atto-studio-eval.rs](https://github.com/atto-studio/atto-studio-eval.rs) | Agent and harness evaluation. |
| [atto-studio-integration.rs](https://github.com/atto-studio/atto-studio-integration.rs) | End-to-end qualification across components. |

### Content

| Repository | Description |
| --- | --- |
| [atto-studio.github.io](https://github.com/atto-studio/atto-studio.github.io) | Official website and documentation. |
| [atto-studio-skills](https://github.com/atto-studio/atto-studio-skills) | Reusable agent skills. |
| [atto-studio-themes](https://github.com/atto-studio/atto-studio-themes) | Community themes. |

## Working with this organization

- Read [CONTRIBUTING.md](https://github.com/atto-studio/.github/blob/main/CONTRIBUTING.md)
  before opening a pull request.
- Report vulnerabilities privately as described in
  [SECURITY.md](https://github.com/atto-studio/.github/blob/main/SECURITY.md).
- All repositories share the same
  [Code of Conduct](https://github.com/atto-studio/.github/blob/main/CODE_OF_CONDUCT.md).

Licensing is pending across the organization. Public visibility is not a license
grant.
