---
name: github-actions-ci-patterns
description: Production-grade GitHub Actions CI/CD workflow patterns with uv, ruff, pytest, Docker BuildKit layer caching, and least-privilege permissions.
category: CI/CD & Build Systems
tags: [github-actions, buildkit, ci-cd, docker, security, python]
---

# GitHub Actions CI & BuildKit Patterns Skill

Use this skill when adding or hardening `.github/workflows/` in any repository.

## Mandatory Guardrails
- Always pin minimal `permissions:` at workflow or job level (e.g., `contents: read`).
- Enable concurrency cancellation on PRs (`cancel-in-progress: true`) to avoid wasting runner compute.
- Use `astral-sh/setup-uv@v5` with caching enabled for Python projects (`uv sync --all-groups`, `uv run ruff check`, `uv run pytest`).
- For container builds, use `docker/setup-buildx-action` + `docker/build-push-action` with `cache-from: type=gha` and `cache-to: type=gha,mode=max`.
- Add a passing CI status badge to the top of `README.md`.
