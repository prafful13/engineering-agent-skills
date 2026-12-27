---
name: systematic-debugging
description: Four-phase root-cause debugging methodology (inspired by obra/superpowers). Use whenever investigating a bug, flaky test, production outage, build failure, or unexpected behavior—before proposing or applying any fix.
---

# Systematic Debugging

**The Iron Law:**
```text
NO FIXES WITHOUT ROOT CAUSE INVESTIGATION FIRST
```

Symptom-patching wastes time and masks deeper invariants. Complete Phase 1 before editing production code.

---

## Phase 1: Root Cause Investigation
1. **Read the full error & stack trace:** Never skim past error codes, line numbers, exit codes, or chained causes.
2. **Reproduce deterministically:** Establish the exact minimal command/input that triggers the failure. If intermittent (race, timing, eviction), identify the exact interleaving.
3. **Check recent changes & environment:** Inspect `git log -n 10`, `git diff`, dependency versions, env vars, and OS/sandbox boundaries.
4. **Trace data flow backward:** Start at the failure site and trace backwards through callers to find where invalid state first enters—don't patch downstream symptoms.
5. **Inspect component boundaries (for distributed/multi-layer systems):** Log or inspect inputs/outputs at each hop (CLI -> controller -> API -> cache/Redis/DB -> filesystem) to isolate *which* boundary breaks.

## Phase 2: Pattern & Reference Analysis
1. Find working precedent in the same codebase (e.g., how a sibling handler handles the same error, lock, or context).
2. Diff working vs. broken paths line by line—don't assume "that can't matter."
3. Verify external contracts (HTTP/2 lowercase headers, gRPC status codes, Jedis exception hierarchy, K8s status phases).

## Phase 3: Single-Hypothesis Verification
1. Form **one** explicit falsifiable hypothesis: *"X fails because Y happens when Z."*
2. Test it with the smallest possible probe or unit test.
3. If the hypothesis fails, form a new one—never stack speculative tweaks on top of each other.
4. **3-strike rule:** If 3 consecutive fixes fail, STOP and question the underlying architectural assumption rather than trying a 4th patch.

## Phase 4: Minimal Fix & Regression Proof
1. Write a failing unit/regression test that reproduces the exact root cause (watch it fail for the *right* reason).
2. Apply the minimal, surgical fix at the root cause (not a downstream Band-Aid).
3. Run the regression test plus the full relevant test suite (including `-race` in Go or full matrix in Bazel/pytest).
4. Confirm zero leaked temp files, locks, goroutines, or unrelated diff hunks.
