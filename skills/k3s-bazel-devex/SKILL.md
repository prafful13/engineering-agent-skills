---
name: k3s-bazel-devex
description: Standard patterns for building local-first Kubernetes (k3s) services with Bazel, uv/Python, Sealed Secrets, and macOS Keychain integration.
category: Infrastructure & Platform
tags: [kubernetes, k3s, bazel, sealed-secrets, python, macos]
---

# k3s + Bazel Local-First DevEx Skill

Use this skill when scaffolding or updating a local Kubernetes service managed by `k3s-dev`.

## Core Principles
1. **Zero plaintext secrets in Git:** Store credentials in macOS Keychain and seal them with `kubeseal` (`bitnami-labs/sealed-secrets`) before committing manifests under `k8s/`.
2. **Reproducible builds:** Use `uv` for Python dependency locking (`pyproject.toml` + `uv.lock`) and Bazel (`BUILD.bazel`) for hermetic build/test targets where applicable.
3. **One-command bootstrap:** Expose `tasks.py` (`invoke`) targets: `bootstrap`, `docker-build`, `deploy`, `logs`, `test`.
4. **Stateless by default:** Keep runtime config in `config.yaml` mounted via Kubernetes `ConfigMap` so thresholds can change without image rebuilds.

## Standard Repo Layout
- `k8s/` — `namespace.yaml`, `deployment.yaml`, `service.yaml`, `configmap.yaml`, `sealed-secret.yaml`
- `src/` — application source code with strict type hints
- `tests/` — `pytest` unit + integration tests (mock external APIs)
- `.github/workflows/ci.yml` — fast `uv` + `ruff` + `pytest` CI pipeline
