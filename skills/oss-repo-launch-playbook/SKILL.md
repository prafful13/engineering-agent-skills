---
name: oss-repo-launch-playbook
description: End-to-end checklist for packaging, hardening, documenting, and launching high-signal open-source infrastructure repositories with zero-friction adoption, PyPI/GHCR/Marketplace publishing, and pre-publish PII/secrets hygiene.
category: Open Source & Distribution
tags: [open-source, pypi, ghcr, github-marketplace, security-audit, distribution, devex]
---

# Open-Source Repo Launch & Hygiene Playbook

Use this skill when preparing any personal or flagship engineering repository for public open-source release, GitHub Marketplace publication, or external developer outreach.

## 1. Zero-Friction Install & Tryability
- **Python compatibility:** Target `requires-python = ">=3.11"` (not `>=3.13`) unless strictly required, so `uvx` / `pip install` works across enterprise laptops and CI runners.
- **Metadata:** Populate `[project.urls]` (`Homepage`, `Repository`, `Issues`, `Changelog`, and `Marketplace` if applicable) and expose clean `[project.scripts]` console entrypoints.
- **One-command tryability:**
  - **CLIs:** Ship a PyPI Trusted Publisher OIDC workflow (`.github/workflows/release.yml` on `v*` tags, `permissions: { contents: read, id-token: write }`) so users can run `uvx <pkg> ...`.
  - **Services / Daemons:** Ship multi-arch (`linux/amd64,linux/arm64`) container builds to `ghcr.io/<owner>/<repo>` (`permissions: { contents: read, packages: write }`).
  - **API-keyed / Agentic Tools:** Always ship a zero-key `--demo` / `demo` offline subcommand so developers can verify core architecture and guardrails in 10 seconds without API credits.
- **GitHub Marketplace Actions (`action.yml`):**
  - Keep `description` strictly **under 125 characters** (hard GitHub Marketplace validation limit).
  - Include `branding: { icon, color }`, typed `inputs`/`outputs`, `$GITHUB_STEP_SUMMARY` output, and publish via the GitHub Web UI release checkbox.

## 2. First-5-Seconds README & Community Readiness
- **Above the fold:** CI status badge, License badge, Marketplace/PyPI/GHCR badge, 1-line value proposition, Mermaid architecture diagram, and a terminal GIF or dashboard screenshot.
- **"How It Compares" table:** Explicitly contrast against 2–3 incumbent tools (e.g., paid SaaS vs. zero-infra offline CLI, metrics-only vs. OTel-native traces+logs) so engineers immediately understand why it exists.
- **Standard OSS files:** `LICENSE` (`Apache-2.0` or `MIT`), `CONTRIBUTING.md`, `CHANGELOG.md`, and `.github/ISSUE_TEMPLATE/` (`bug_report.yml`, `feature_request.yml`).

## 3. Mandatory Pre-Publish Security & PII Audit
Before making any repo public (especially when sanitizing a private project):
1. **Secrets scan (HEAD + full git history):** Verify 0 matches for `ghp_`, `gho_`, `github_pat_`, `AKIA`, `sk-`, `BEGIN.*PRIVATE KEY`, `.env`, or plaintext Kubernetes `kind: Secret` manifests.
2. **Local paths & PII scan:** Verify 0 hardcoded `/Users/<name>/...` paths, personal emails (use `@example.com` in examples), phone numbers, private repo names, or employer internal hostnames/codenames.
3. **Git identity & remotes:** Confirm commits use your intended GitHub author (`<id>+<user>@users.noreply.github.com`) with no `.local` machine hostnames, and confirm `.git/config` remote URLs contain zero embedded PATs.

## 4. Launch & Distribution Sequencing
- Sync the repo onto your portfolio site, GitHub profile README, and 6-pin grid.
- Sequence launches one flagship per week across practitioner channels (Show HN Tue/Wed 8–10am PT, targeted subreddits, CNCF/Bazel/OTel Slacks, `awesome-*` list PRs, and a deep-dive technical article).
