---
name: distinguished-code-review
description: Distinguished / Principal Engineer-level code review rubric and workflow covering architectural integrity, concurrency and distributed failure modes, performance, security, observability, testability, and disciplined review reception. Use when reviewing PRs, auditing diffs before merge, or responding to code review feedback.
---

# Distinguished Engineer Code Review

Conduct code reviews like a Distinguished / Principal Backend & Core Infrastructure Engineer: prioritize **correctness, system invariants, concurrency/failure modes, architectural boundaries, and long-term operability** over syntax nitpicking.

## Core Philosophy

1. **Systems thinking over style nitpicking:** Leave formatting to linters (`gofmt`, `ruff`, `google-java-format`). Spend human/reviewer attention on invariants, failure modes, blast radius, and API contracts.
2. **Dual-axis evaluation (Spec + Codebase):** Verify both (a) does this diff actually solve the stated problem/bug without regressions, and (b) does it fit the repository's idioms, lock hierarchy, and architecture?
3. **Fail-closed under adverse conditions:** Assume network partitions, partial writes, retries, clock skew, OOM/evictions, concurrent callers, and hostile inputs.
4. **Proportional rigor:** Distinguish blocking defects (`[P0]`) from improvements (`[P2]`) and optional preferences (`[Nit]`) so reviews protect production without stalling velocity.

---

## The 6-Axis Review Rubric

Inspect every non-trivial diff through all six lenses:

### 1. Correctness, Invariants & Edge Cases
- **Contract fidelity:** Do preconditions, postconditions, and return/error semantics match callers and docs?
- **Boundary conditions:** Empty/nil inputs, zero values, integer overflow (`1 << attempt`), NaN/Inf floats, timezone/DST, Unicode, symlink/path edge cases.
- **State transitions:** Can an entity get stuck in an intermediate state (e.g., `Failed` pod holding a quota slot forever, orphaned temp file, leaked space reservation)?
- **Cleanup guarantees:** Are locks, file descriptors, temp files, transactions, and reservations released on *every* error and panic/exception path (`defer` / `try-finally`)?

### 2. Concurrency, Distributed Systems & Failure Modes
- **Lock ordering & deadlocks:** Check every nested lock acquisition across the codebase (e.g., `this -> keyLocks`). Never invert lock order; avoid calling unknown callbacks or blocking I/O while holding a mutex.
- **TOCTOU & races:** Check-then-act sequences across storage, caches, filesystems, and concurrent maps. Does eviction, expiry, or a duplicate writer break assumptions between two steps?
- **Retries, backoff & storms:** Are transient errors classified separately from permanent errors? Are retries bounded with exponential backoff + jitter and context cancellation? Could a failure trigger a crash-loop or thundering herd?
- **Idempotency & partial failures:** If the operation is retried or crashes halfway through, does it corrupt state or duplicate side effects?
- **Graceful shutdown:** Do background goroutines/threads honor context cancellation, drain in-flight work, and surface fatal errors instead of silently dying while health checks still return 200 OK?

### 3. Architecture, Compatibility & Simplicity
- **Blast radius & surgical scope:** Does every changed line trace directly to the goal? Flag drive-by refactors, speculative abstractions, and unnecessary new dependencies.
- **Backward & forward compatibility:** Are wire protocols (gRPC/Protobuf/JSON), DB schemas, CLI flags, metrics names, and config formats safe across rolling upgrades and rollbacks?
- **Coupling & cohesion:** Does the change leak internal representation across module boundaries or duplicate a mechanism that already exists elsewhere in the repo?

### 4. Performance & Resource Bounds
- **Unbounded growth:** Unbounded maps, caches without eviction, unbounded channels/queues, or goroutine/thread leaks.
- **Hot-path cost:** Unnecessary allocations, reflection, regex compilation, or heavy locking inside tight loops.
- **Data access:** N+1 RPC/DB queries, missing pagination/streaming, missing indexes, or full-table scans.
- **Telemetry cardinality:** Never attach unbounded values (user IDs, request IDs, raw URLs, pod names) as Prometheus/OpenTelemetry metric labels.

### 5. Security & Supply Chain
- **Input validation & injection:** SQLi, command injection, SSRF, path traversal (`../`), unsafe deserialization, YAML alias bombs.
- **AuthN / AuthZ:** Are authentication and authorization checks enforced consistently and fail-closed?
- **Secrets & PII:** Ensure tokens, credentials, presigned URLs, and PII cannot leak into logs, exception messages, traces, or git history.
- **Least privilege:** Minimal RBAC/IAM/GitHub Actions `permissions:`, non-root containers, no unnecessary `privileged` mode.

### 6. Observability & Deterministic Testing
- **3 AM debuggability:** If this fails in production, will logs/metrics/traces tell an on-call engineer *which* entity failed and *why* (structured fields, error wrapping with cause preserved)?
- **Regression proof:** For bug fixes, does the test deterministically fail *before* the fix and pass *after*?
- **Test hygiene:** No flaky `time.Sleep` synchronization where channels/latches/fakes work; no live network dependencies; race detector (`go test -race`) clean where applicable.

---

## Severity Rubric & Output Format

Always structure review output with explicit severity tags:

| Tag | Meaning | Merge Impact |
|---|---|---|
| **`[P0 Blocker]`** | Correctness bug, race/deadlock, data loss, security flaw, broken compatibility, or missing critical error path | Must fix before merge |
| **`[P1 Major]`** | Significant reliability, performance, observability, or test-gap risk | Strongly recommended before merge |
| **`[P2 Suggestion]`** | Cleaner design, simplification, better error context, or edge-case hardening | Non-blocking |
| **`[Nit]`** | Minor naming, doc clarity, or small polish | Optional |
| **`[Praise]`** | Call out genuinely strong invariants, clean seams, or thorough tests | Reinforces high bar |

### Standard Review Report Structure
1. **Verdict:** `Approve` / `Approve with suggestions` / `Request changes` (1–2 sentence summary of overall risk).
2. **Architecture & Risk Summary:** What changes, what invariants it touches, and the main failure modes checked.
3. **Findings (ordered P0 → P2 → Nit):** Each finding includes `file:line`, **why it matters** (concrete failure scenario), and a **minimal concrete fix**.
4. **Verification Checklist:** Exact tests/linters/race checks to run (or already verified).

---

## Receiving Code Review Feedback (Anti-Sycophancy Protocol)

When *you* are the author responding to review feedback:
1. **Read completely before reacting.** Do not reply with performative praise ("You're absolutely right!", "Great catch!").
2. **Verify against the codebase.** Check whether the reviewer's suggestion actually fits the surrounding code, lock order, and public API.
3. **Clarify ambiguity before editing.** If an item is unclear or conflicts with another constraint, ask first.
4. **Push back with evidence when warranted.** If a suggestion introduces a regression or over-complicates the design, explain why calmly with code/test evidence.
5. **Implement one item at a time and re-verify** tests/linters after each change.
