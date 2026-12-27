---
name: test-driven-development
description: Strict Red-Green-Refactor Test-Driven Development workflow (inspired by obra/superpowers). Use when implementing bug fixes, new features, or behavioral changes to guarantee deterministic regression coverage.
---

# Test-Driven Development (TDD)

**The Iron Law:**
```text
NO PRODUCTION CODE WITHOUT A FAILING TEST FIRST
```

If you didn't watch the test fail for the expected reason before your fix, you haven't proven the test actually catches the bug.

---

## The Red-Green-Refactor Loop

### 1. RED — Write One Minimal Failing Test
- Test **behavior and contracts**, not private implementation trivia.
- Give the test a crystal-clear name describing the exact scenario (e.g., `commitRecoversWhenExistingEntryEvictedBeforeReference`, `test_log_hook_without_active_span`).
- **Run the test and verify it fails**—specifically failing on the expected assertion/exception, not a syntax or import error.

### 2. GREEN — Write the Minimal Code to Pass
- Implement the simplest production change that makes the failing test pass.
- Do not add speculative features, extra knobs, or unrelated refactors during GREEN.
- Run the new test **and** all existing tests in the affected package/module to confirm zero regressions.

### 3. REFACTOR — Clean Up While Staying Green
- Remove duplication, clarify naming, tighten visibility/types, and check formatting/linters (`ruff`, `gofmt`, `go vet`, `bazelisk test`).
- Re-run the full suite after every cleanup step.

---

## Deterministic Test Design Rules
- **Offline & fast:** Mock external HTTP/gRPC/DB/broker boundaries using interfaces, fake servers, or injectable seams—never depend on live internet endpoints in unit tests.
- **Zero `sleep()` flakiness:** Synchronize concurrent tests with latches, barriers, channels, or fake clocks instead of wall-clock sleeps.
- **No `System.exit` / `os.Exit` in tests:** Inject an exit-handler seam (`IntConsumer` / function parameter) so exit codes are asserted cleanly in-process.
- **Test the matrix:** Cover the happy path, boundary/empty inputs, error propagation (cause preserved), concurrency/cancellation, and cleanup/resource-release invariants.
- **Run race/strict checks:** Use `go test -race`, `pytest -v`, and `--nocache_test_results` (Bazel) so cached or race-hiding passes don't fool you.
