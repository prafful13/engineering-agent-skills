---
name: public-profile-auditor
description: End-to-end audit workflow for public engineering presence across GitHub, LinkedIn, personal portfolio sites, PyPI/GHCR/Marketplace registries, and upstream PRs—checking secrets/PII hygiene, broken links/rendering, CI health, and cross-surface consistency. Use before job searches, OSS launches, or periodic profile hygiene checks.
---

# Public Profile & OSS Presence Auditor

Systematically audit every public engineering surface so your GitHub, LinkedIn, portfolio site, package registries, and upstream PRs are **accurate, consistent, rendering cleanly, and 100% free of secrets or PII**.

## Core Philosophy
1. **Verify live surfaces, never assume:** Check rendered READMEs, HTTP status codes, CI badges, PyPI installability, and live profile pages—not just local files.
2. **Security & PII are P0 blockers:** A single leaked token, hardcoded `/Users/<name>/` path, personal phone/email, or employer-internal codename/hostname takes priority over every polish item.
3. **Cross-surface consistency builds Staff/Principal credibility:** Role titles, dates, flagship projects, and technical positioning (e.g., Backend & Core Infrastructure SWE vs. DevOps/SRE) must tell one coherent story across GitHub, LinkedIn, your portfolio site, and your resume.

---

## The 6-Surface Audit Checklist

### 1. Security, Secrets & PII Hygiene (P0 Gate)
- Scan `HEAD` and git history of every public repo and public gist for:
  - Tokens & credentials (`ghp_`, `github_pat_`, `AKIA`, `BEGIN PRIVATE KEY`, `.env`, API keys).
  - Hardcoded local machine paths (`/Users/...`, `/home/...`, `C:\Users\...`).
  - Unintended personal PII (home address, phone number, personal emails where noreply/example addresses belong).
  - Employer-confidential internals (internal hostnames, private repo names, proprietary codenames, unapproved internal metrics).
- Inspect local `.git/config` files and `~/.gitconfig` for embedded PATs in remote URLs or unintended commit author emails.

### 2. GitHub Profile & Repository Integrity
- **Profile storefront:** Verify bio, location, social links (LinkedIn, portfolio site), profile README (`<user>/<user>`), and 6-pin grid (no archived, broken, or low-signal repos pinned).
- **Per-repo health (every active public repo):**
  - `README.md` renders cleanly (no broken badges, no raw YAML markers like `>-`, no broken Mermaid diagrams or missing images, accurate quickstart commands).
  - `LICENSE`, `.gitignore`, description, and GitHub topics are populated.
  - GitHub Actions CI is green on `main`/`master` with minimal `permissions:`.
  - `1280×640` Social Preview image is uploaded and visible.
  - Latest semantic release tag (`vX.Y.Z`) matches package version and `CHANGELOG.md`.

### 3. Package Registries & Marketplace Sync
- **PyPI / npm / crates.io:** Confirm latest version is published, `[project.urls]` links resolve `200 OK`, and zero-install smoke test succeeds (e.g., `uvx <package> --help`).
- **Container registries (GHCR / Docker Hub):** Confirm multi-arch images are public and tagged to match the latest release.
- **GitHub Marketplace Actions:** Verify `action.yml` metadata (`description < 125 chars`), live Marketplace listing, and floating major tag (`@v0`/`@v1`) pointing to the latest release.

### 4. LinkedIn Profile Accuracy & Positioning
- **Privacy gate first:** Confirm **"Share profile updates with network"** is OFF before making any edits (unless the user explicitly wants an announcement).
- **Positioning & consistency:**
  - Headline, About, and Experience reflect target level and identity (e.g., Backend & Core Infrastructure SWE, avoiding accidental DevOps/SRE framing).
  - Past roles use past tense; dates, titles, and locations match resume/GitHub; valuable attachments (awards, letters, appreciations) remain intact.
  - Featured cards, custom portfolio button, and Projects have live, working URLs and no stale/dead links.
  - Top skills are ordered intentionally with clutter skills removed.

### 5. Personal Portfolio Site (`<user>.github.io`) & Cross-Surface Alignment
- Verify the portfolio site loads cleanly, showcases all current flagship OSS repos, and has zero `404` links or outdated titles/dates.
- Cross-check all 4 surfaces (**GitHub ↔ LinkedIn ↔ Portfolio Site ↔ Latest Resume**) in one matrix for discrepancies in:
  - Current title, company, and location
  - Flagship projects & live links
  - Primary technical focus & language stack

### 6. Upstream Open-Source PR Hygiene
- List all open external PRs (`gh search prs --author=<user> --state=open`) and flag:
  - Failing CI checks, missing CLA/DCO sign-off, or bot blockers (e.g., EasyCLA, Kubernetes Prow release-note/commit-message labels).
  - Unanswered maintainer review comments.

---

## Standard Audit Report Format

Deliver findings in three concise blocks:
1. **Cross-Surface Consistency Matrix:** `Surface | Status | Top Gap / Drift` across GitHub, Registries, LinkedIn, Portfolio Site, and Upstream PRs.
2. **Prioritized Findings:**
   - **`[P0 Security / PII]`** — Must fix/redact immediately.
   - **`[P1 Broken / Stale / Misaligned]`** — Broken links, rendering glitches, failing CI, bot blockers, or title/project drift.
   - **`[P2 Polish]`** — Missing social previews, topic tags, or minor copy tightening.
3. **Actionable Fix Plan:** Exact commands/edits you can execute immediately vs. items requiring manual user sign-in or approval.
