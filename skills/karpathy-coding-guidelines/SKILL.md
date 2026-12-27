---
name: karpathy-coding-guidelines
description: Andrej Karpathy's four behavioral disciplines for coding agents—Think Before Coding, Simplicity First, Surgical Changes, and Goal-Driven Execution. Use before implementing features, bugfixes, or refactors to avoid over-engineering, silent assumptions, and scope creep.
---

# Karpathy Coding Guidelines

Behavioral disciplines distilled from `multica-ai/andrej-karpathy-skills` to eliminate the four most common LLM coding failure modes: silent assumptions, speculative over-engineering, drive-by edits, and unverified "done" claims.

## 1. Think Before Coding

**Don't assume. Don't hide confusion. Surface tradeoffs.**

Before writing code:
- State assumptions explicitly. If requirements are ambiguous, present the concrete interpretations and tradeoffs instead of silently guessing.
- If a simpler approach exists, say so and push back when warranted.
- If something in the codebase or spec is contradictory or unclear, stop, name what is confusing, and ask.

## 2. Simplicity First

**Minimum code that solves the problem. Nothing speculative.**

- No features, flags, or configurability beyond what was asked.
- No abstractions, base classes, or wrapper layers for single-use code.
- No defensive error handling for impossible scenarios.
- If you wrote 200 lines and 50 lines solve the exact problem cleanly, rewrite it.
- **Self-check:** *"Would a Staff/Principal engineer look at this diff and say it's overcomplicated?"* If yes, simplify before returning.

## 3. Surgical Changes

**Touch only what you must. Clean up only your own mess.**

When modifying existing code:
- Do not reformat, rename, or "improve" adjacent untouched code or comments.
- Do not refactor working code outside the task scope.
- Match the repository's existing idioms, naming, and style—even if you prefer another style.
- Remove imports, variables, or helpers that *your* changes made unused; mention pre-existing dead code instead of deleting it unasked.
- **The diff test:** Every changed line in `git diff` must trace directly to the user's request.

## 4. Goal-Driven Execution

**Define verifiable success criteria first. Loop until verified.**

Convert vague tasks into concrete verification checks before editing:
- *"Fix bug X"* → *"Write a deterministic test reproducing X (confirm it fails), implement the minimal fix, confirm full suite passes."*
- *"Add validation"* → *"Write tests for valid and invalid boundary inputs, implement validation, confirm tests pass."*
- *"Refactor module Y"* → *"Confirm tests pass before and after with zero behavior change."*

For multi-step work, state a short verifiable plan:
```text
1. [Step] -> verify: [exact command or assertion]
2. [Step] -> verify: [exact command or assertion]
```

## Success Signal
These guidelines are working when diffs are small and easy to review, there are zero drive-by edits, clarifying questions happen *before* coding, and every change is backed by a fresh verification run.
