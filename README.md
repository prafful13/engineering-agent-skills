# engineering-agent-skills

[![CI](https://github.com/prafful13/engineering-agent-skills/actions/workflows/ci.yml/badge.svg)](https://github.com/prafful13/engineering-agent-skills/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

A curated, zero-dependency **Agent Skills & Engineering Standards Plugin** (`SKILL.md` + `rules/AGENTS.md`) for Staff/Principal Backend & Core Infrastructure engineering — covering Distinguished code reviews, Karpathy coding discipline, systematic debugging, TDD, Go/Kubernetes/OpenTelemetry/Bazel infrastructure, Product Management roadmaps, and OSS launches.

## Quickstart

Clone and symlink (or copy) into your agent plugin directory:

```bash
git clone https://github.com/prafful13/engineering-agent-skills.git
ln -s "$(pwd)/engineering-agent-skills" ~/.gemini/config/plugins/engineering-agent-skills
```

Or drop any individual `skills/<name>/SKILL.md` into `.claude/skills/` or `.agents/skills/`.

## Included Skills (16)

| Skill | Purpose |
| --- | --- |
| [`distinguished-code-review`](skills/distinguished-code-review/SKILL.md) | Distinguished / Principal Engineer-level code review rubric and workflow covering architectural integrity, concurrency and distributed failure modes, performance, security, observability, testability, and disciplined review reception. Use when reviewing PRs, auditing diffs before merge, or responding to code review feedback. |
| [`financial-dashboard-ux`](skills/financial-dashboard-ux/SKILL.md) | Production-grade UI/UX design system, component grammar, and frontend architecture for personal finance, portfolio intelligence, cashflow/spending Sankeys, data hygiene, and market pulse dashboards. Use when designing, scaffolding, auditing, or refactoring any financial or data-dense web dashboard. |
| [`github-actions-ci-patterns`](skills/github-actions-ci-patterns/SKILL.md) | Production-grade GitHub Actions CI/CD workflow patterns with uv, ruff, pytest, Docker BuildKit layer caching, and least-privilege permissions. |
| [`go-infra-engineering`](skills/go-infra-engineering/SKILL.md) | Idiomatic production Go engineering standards for backend services, distributed systems, Kubernetes controllers (client-go), gRPC, and OpenTelemetry instrumentation. |
| [`k3s-bazel-devex`](skills/k3s-bazel-devex/SKILL.md) | Standard patterns for building local-first Kubernetes (k3s) services with Bazel, uv/Python, Sealed Secrets, and macOS Keychain integration. |
| [`karpathy-coding-guidelines`](skills/karpathy-coding-guidelines/SKILL.md) | Andrej Karpathy's four behavioral disciplines for coding agents—Think Before Coding, Simplicity First, Surgical Changes, and Goal-Driven Execution. Use before implementing features, bugfixes, or refactors to avoid over-engineering, silent assumptions, and scope creep. |
| [`oss-repo-launch-playbook`](skills/oss-repo-launch-playbook/SKILL.md) | End-to-end checklist for packaging, hardening, documenting, and launching high-signal open-source infrastructure repositories with zero-friction adoption, PyPI/GHCR/Marketplace publishing, and pre-publish PII/secrets hygiene. |
| [`otel-observability-stack`](skills/otel-observability-stack/SKILL.md) | Patterns for instrumenting Python/Go/Java services with OpenTelemetry traces and metrics, synthetic network probing, and Grafana dashboards. |
| [`public-profile-auditor`](skills/public-profile-auditor/SKILL.md) | End-to-end audit workflow for public engineering presence across GitHub, LinkedIn, personal portfolio sites, PyPI/GHCR/Marketplace registries, and upstream PRs—checking secrets/PII hygiene, broken links/rendering, CI health, and cross-surface consistency. Use before job searches, OSS launches, or periodic profile hygiene checks. |
| [`staff-design-doc`](skills/staff-design-doc/SKILL.md) | Template and review rubric for writing Staff/Principal-grade architecture RFCs, design docs, and migration plans with SLA/capacity modeling. |
| [`staff-interview-coach`](skills/staff-interview-coach/SKILL.md) | Structured Staff/Sr. Staff (ICT5/ICT6, L6+) mock interview and whiteboard-defense rubric covering resume deep-dives, Core Infrastructure system design, Go/Java/Python concurrency, and behavioral leadership. |
| [`staff-product-manager`](skills/staff-product-manager/SKILL.md) | Top-tech Principal / Staff Product Manager operating framework synthesizing Marty Cagan (4 Product Risks, outcome roadmaps), Shreyas Doshi (LNO framework, Pre-Mortems, opportunity cost), Amazon PR/FAQ, and Basecamp Shaped Specs. Use when creating product roadmaps, writing PRDs/1-pagers, prioritizing backlogs, auditing product strategy, or running pre-mortems. |
| [`staff-resume-writing`](skills/staff-resume-writing/SKILL.md) | Principles, positioning rules, and local Tectonic LaTeX workflow for writing human-sounding Staff/Sr. Staff Backend & Core Infrastructure resumes without AI buzzwords or DevOps/SRE pigeonholing. |
| [`systematic-debugging`](skills/systematic-debugging/SKILL.md) | Four-phase root-cause debugging methodology (inspired by obra/superpowers). Use whenever investigating a bug, flaky test, production outage, build failure, or unexpected behavior—before proposing or applying any fix. |
| [`test-driven-development`](skills/test-driven-development/SKILL.md) | Strict Red-Green-Refactor Test-Driven Development workflow (inspired by obra/superpowers). Use when implementing bug fixes, new features, or behavioral changes to guarantee deterministic regression coverage. |
| [`verification-before-completion`](skills/verification-before-completion/SKILL.md) | Evidence-first completion gate (inspired by obra/superpowers). Use right before claiming a task is fixed, passing, or ready to commit/PR—requires fresh verification command execution and full output inspection before making any success claim. |

## Always-On Rules

- [`rules/AGENTS.md`](rules/AGENTS.md) — Concise engineering defaults (`uv`/`ruff`/`pytest`, Bazel/k3s conventions, Karpathy coding discipline, local web-server policy, and git/security hygiene).

## Validation

```bash
python3 scripts/validate_plugin.py
python3 -m unittest discover -s tests -v
```

## License

[MIT](LICENSE)
