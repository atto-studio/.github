# Semantic debugging, memory inspection and live state editing

Status: proposed roadmap, not implemented. Inspiration: https://lnkd.in/p/ek8JnviQ (interactive memory inspection); precedents include Turbo C++, GDB, LLDB, Visual Studio, RAD Debugger, Smalltalk, rr, Valgrind, Miri, Erlang Observer, Chrome DevTools and WinDbg.

## Vision
Make AOT execution observable, explainable, inspectable, replayable and safely modifiable. No interpreter requirement; instrumentation and native debug metadata are permitted. Zero-GC compiler-managed reclamation must remain intact.

## P0: semantic inspection
- Hex and typed views, search, alignment, padding, allocation provenance, stable allocation IDs, source locations, sizes, lifetime and reclamation state. Physical addresses only where supported; distinguish unavailable/optimized-out from null.
- Ownership and borrow graph: exclusive writer or shared readers, never both. copy! shares readable views; copy!! creates independent owned values. Explain rejected mutations, moves, copy elision, outstanding readers and reclamation decisions. Never dereference reclaimed memory.
- Distinct scopes: allocation, actor heap, shared memory, TenantVM, OresVM, Theatre, Atto Fabric. Actor heaps are memory-management domains; TenantVMs are security/isolation domains. Trusted actors may exist outside TenantVMs. Never conflate these scopes.
- DAP-compatible adapter with versioned Atto extensions, capability negotiation, structured errors and source mapping across AOT backends (Rust, Java/Graal, LLVM, Cranelift, .NET, JS, Forge, Wasmtime). Explicitly report unsupported features.

## P1: editing, UI and agents
- Read-only default; typed, ownership-aware, invariant-aware and transactional editing at safe points. Validate before commit, reject stale versions, preserve atomicity and audit changes. Raw memory editing only as an explicitly unsafe, privileged mode on authorized debug targets; never bypass tenant isolation or silently resume invalid state.
- Studio views: hex/typed inspector, allocation timeline, ownership graph, actor topology, snapshot diff, move/copy visualization and reclamation events. Redact secrets; bound snapshot sizes and pause times.
- Machine-readable operations: inspect_allocation, inspect_actor_heap, inspect_ownership, inspect_borrow_graph, inspect_tenant_vm, find_memory_pattern, compare_heap_snapshots, trace_allocation, trace_reclamation, explain_mutation_rejection, verify_invariants. Agent permissions must be no broader than human session permissions.
- Cross-backend conformance: positive and negative fixtures for aliasing, stale handles, reclaimed blocks, invalid edits, tenant access, optimized-out values, transactional rollback and unsupported capabilities. Measure instrumentation overhead and debug latency.

## P2: durable and distributed debugging
- Integrate checkpoint!, fork!, migrate! with experimental debug branches. Fork from a consistent checkpoint; isolate external side effects and credentials. Replay requires recorded nondeterministic inputs and relevant scheduling decisions; do not promise deterministic replay where unsupported.
- Distributed actor debugging: actor incarnation/epoch, migration-aware identity, causal traces, bounded pauses, explicit snapshot consistency and authorized remote inspection.
- Incremental computation: dependency graph, cached intermediate values, invalidation reasons, deltas, recomputed and reused nodes, cache memory and historical derived state. Explain why computation did not run.
- Formal verification: mutation preserves ownership, invariants and isolation; replay/fork cannot duplicate external effects without explicit authorization.

## Qualification and sequencing
P0: semantic spec, metadata, read-only reference adapter and isolation tests. P1: graphical inspector, safe editing, structured agent API, cross-compiler qualification. P2: replay, branching, distributed and incremental inspection, production-safe remote access and formal proofs. Track VERIFIED/PARTIAL/FAILED/NOT_EXECUTED/UNSUPPORTED/NOT_IMPLEMENTED separately; do not infer parity from compilation.

AI-assisted proposal for maintainer review.

## Studio ownership
Use existing repositories first: atto-studio.rs for UX; atto-studio-protocol.rs for DAP extensions; atto-studio-mcp.rs and atto-studio-agent-protocol for agent tools; atto-studio-sandbox.rs and atto-studio-remote.rs for isolation and remote authorization; atto-studio-formal and atto-studio-benchmarks for proofs and performance. Use the existing atto-lang/atto-debugger.rs as the canonical headless engine; do not duplicate it in Studio.

Companion roadmap: https://github.com/atto-lang/atto-roadmap

## Canonical debugger boundary
https://github.com/atto-lang/atto-debugger.rs owns the headless engine, semantic API, CLI and backend adapter contracts. Studio consumes this API for UI and agent orchestration. Runtime authorization remains authoritative. Prefer a versioned protocol crate in the engine workspace and conformance in atto-platform-conformance; split repositories only when independent release or ownership needs justify it.
