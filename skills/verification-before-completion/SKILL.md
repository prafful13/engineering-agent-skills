---
name: verification-before-completion
description: Evidence-first completion gate (inspired by obra/superpowers). Use right before claiming a task is fixed, passing, or ready to commit/PR—requires fresh verification command execution and full output inspection before making any success claim.
---

# Verification Before Completion

**The Iron Law:**
```text
NO COMPLETION CLAIMS WITHOUT FRESH VERIFICATION EVIDENCE
```

Never say "tests pass", "lint is clean", or "bug is fixed" based on memory, intuition, or an earlier run before your last edit.

---

## The 5-Step Verification Gate

Before reporting completion, committing, or opening a PR:

1. **IDENTIFY** the exact commands that prove every claim (build, unit/race tests, linter, formatter, diff check).
2. **RUN** each command fresh *after* your final edit.
3. **READ** the full output—verify exit code `0`, pass/fail counts, and skipped tests.
4. **AUDIT THE DIFF** (`git status --short` and `git diff --stat`):
   - Every modified line traces directly to the task (no stray edits or debug prints).
   - Zero secrets, tokens, PII, or temporary artifacts staged.
   - Lockfiles/changelogs/docs updated if required by the repo's `CONTRIBUTING.md`.
5. **REPORT WITH EVIDENCE:** State the exact command run and concrete counts (e.g., `37 passed`, `554/554 tests passed`, `go test -race` clean).

---

## Required Evidence Matrix

| Claim | Minimum Required Evidence | Not Sufficient |
|---|---|---|
| Tests pass | Fresh test command exit `0` + explicit pass count | Earlier run, "should pass" |
| Bug fixed | Failing repro before fix + passing test after fix | Reading the diff alone |
| Linter / format clean | `ruff check`, `ruff format --check`, `gofmt -l`, `go vet` exit `0` | Visual inspection |
| Concurrency safe | `go test -race` or deterministic concurrency test passing | Single-threaded test |
| Ready to commit/PR | Clean `git status` + verified `git diff` + passing CI checks | Agent self-report |

## Red Flags — Stop & Re-Run
- Catching yourself typing *"should work"*, *"probably passes"*, or *"looks good"* without a fresh run.
- Making a "tiny 1-line tweak" after tests passed and skipping a re-run.
- Checking only one sub-test when the change touches shared code.
