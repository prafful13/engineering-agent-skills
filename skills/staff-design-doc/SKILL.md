---
name: staff-design-doc
description: Template and review rubric for writing Staff/Principal-grade architecture RFCs, design docs, and migration plans with SLA/capacity modeling.
category: Architecture & Leadership
tags: [rfc, design-doc, staff-engineering, architecture, sla, migrations]
---

# Staff-Level Architecture Design Doc & RFC Skill

Use this skill when drafting a technical design doc, RFC, or migration proposal for a distributed system or platform change.

## Required Sections
1. **Context & Problem Statement** — Quantified baseline pain (SLA breaches, p95 latency, incident count, compute cost).
2. **Goals & Non-Goals** — Explicit scope boundaries and P0–P5 SLA targets.
3. **Architecture & Data Flow** — Mermaid diagram covering control plane, data plane, state/quorum boundaries, and failure domains.
4. **Trade-offs & Alternatives Considered** — Why this design beats at least 2 credible alternatives (cost, latency, blast radius, operability).
5. **Rollout, Observability & Rollback Plan** — Canary stages, feature toggles, kill switches, and concrete success metrics.
6. **Security & Multi-Tenancy** — Privilege reduction, network isolation, secret lifecycle.
