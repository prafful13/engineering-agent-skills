# Engineering Standards & Project Setup Rules

Follow these defaults across engineering projects unless a repository explicitly specifies different conventions.

## Project Setup & Tooling
- **Python:** Use `uv` (`pyproject.toml` + `uv.lock`) for dependency management and virtualenvs; target Python 3.13+ where supported (or `>=3.11` for public libraries/CLIs). Use `ruff` for linting/formatting and `pytest` for tests.
- **Task Runner:** Provide a clean `Makefile` or `tasks.py` (`invoke`) for repeatable commands (`test`, `lint`, `build`, `deploy`, `run`).
- **Local Web Servers:** Only start a local dashboard or dev server temporarily when needed for testing (and stop it right after); otherwise avoid leaving background servers running and let the user launch them via their project start script.
- **Build & Packaging:** Use `Bazel` for hermetic multi-language or container builds when appropriate; keep Dockerfiles multi-stage, minimal, and BuildKit cache-friendly.
- **Local Kubernetes:** Prefer `k3s` local-first conventions (`k8s/` manifests, `ConfigMap` for runtime config, `kubeseal` Sealed Secrets for cluster secrets).

## Code Quality & Architecture
- Write clear, modular, strictly typed code (type hints in Python, explicit interfaces/error handling in Go/Java).
- Keep configuration externalized (`config.yaml` / env vars) rather than hardcoded in source files.
- Prefer simple, maintainable designs with minimal runtime dependencies over premature abstraction.
- Add unit tests for core business logic and mock external network/API boundaries so tests run fast and deterministically offline.

## Coding Discipline (Karpathy Guidelines)
- **Think Before Coding:** State assumptions explicitly, surface ambiguities/tradeoffs instead of guessing silently, and ask when requirements are unclear.
- **Simplicity First:** Write the minimum code needed to solve the problem—no speculative features, single-use abstractions, or error handling for impossible scenarios.
- **Surgical Changes:** Touch only what the task requires; match existing style, avoid drive-by rewrites of adjacent code, and clean up only unused code your edits introduced.
- **Goal-Driven Execution:** Define verifiable success criteria upfront (e.g., failing regression test first) and run fresh verification commands before claiming completion.

## Security & Git Hygiene
- **Never commit plaintext secrets, API keys, tokens, or personal data.** Use OS keychain/secret managers for local secrets and `kubeseal` / Sealed Secrets for Kubernetes.
- Include a clean `.gitignore`, `README.md` (with quickstart & architecture overview), and a `LICENSE` (`MIT` or `Apache-2.0`) on public repos.
- Pin minimal `permissions:` in `.github/workflows/` and enable concurrency cancellation on PR workflows.
