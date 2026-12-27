---
name: staff-resume-writing
description: Principles, positioning rules, and local Tectonic LaTeX workflow for writing human-sounding Staff/Sr. Staff Backend & Core Infrastructure resumes without AI buzzwords or DevOps/SRE pigeonholing.
category: Career & Positioning
tags: [resume, staff-engineering, latex, tectonic, backend, infrastructure, career]
---

# Staff / Sr. Staff Infrastructure & Backend Resume Writing Skill

Use this skill when creating, tailoring, or auditing a Senior, Staff, or Principal Software Engineer resume (especially for Backend, Distributed Systems, and Core Infrastructure roles at Apple, LinkedIn, Google, Meta, etc.).

## 1. Voice & Human Readability (Kill "AI Resume" Smell)
- **Write like a real Staff engineer talking to another Staff engineer** — direct, understated, plain English, zero hype.
- **Start bullets with clean verbs** (`Own`, `Built`, `Led`, `Designed`, `Scaled`, `Redesigned`, `Solved`) — avoid robotic bold-label-colon prefixes (`**Multi-Cluster Architecture**: ...`) on every bullet.
- **Ban AI/cliché phrasing:** Never use *"Spearheaded"*, *"specializing in"*, *"Operational Leverage"*, *"governing infrastructure"*, or *"Influence Without Authority"* (use **`Cross-Org Technical Leadership`** instead).
- **Skip the Summary paragraph** when the Experience section already states your scale, stack, and prior Staff title clearly — starting straight with `SKILLS` → `EXPERIENCE` is cleaner and more confident.

## 2. Scope & Impact Over Ticket Logs
- **Lead with hyperscale magnitude, not small-sounding counts:** Emphasize **vCPUs (`300k+ vCPUs`)**, **daily workloads (`2M+ daily ephemeral workloads`)**, **RPC throughput (`60M+ daily RPCs`)**, **storage/IOPS (`~200 TB / ~960k IOPS`)**, or **fleet size (`50,000 bare-metal hosts`)** — avoid numbers that look small at Big Tech scale (e.g., `"13 clusters"`).
- **1–2 headline numbers per bullet:** Don't stuff 6 metrics into one sentence. Pick the 1–2 numbers that make a hiring manager pause and ask a follow-up question.
- **No junior activity metrics or routine ops:** Never list PR counts (`465 PRs`), PR review counts (`680 reviews`), or minor version upgrades (`led K8s 1.34 upgrades`).
- **No kernel-flag / bug-ticket dumps:** Leave raw syscall/sysctl flags (`SO_REUSEPORT`, `backlog=4096`, `/proc/net/netstat`) for live interview deep-dives, not the resume page.
- **The Cold-Defense Rule:** Never keep a single project, protocol, or phrase on the resume unless the candidate can explain it cold in a 10-minute whiteboard deep-dive.

## 3. Positioning & Anti-Pigeonholing
- **Backend / Core Infrastructure SWE, NOT DevOps/SRE:**
  - Never include a `DevOps & Tools` skill header.
  - Keep Skills ultra-clean (3–4 lines max, zero K8s version numbers or object laundry lists like `v1.34, HPA, PriorityClass, CNI Overlay, CoreDNS`).
  - Only list languages/tools you actively want to be interviewed on (omit `Bash` or niche languages unless targeting those roles).
- **Avoid self-disqualifying year counts:** Do not open with `"6+ years"` when targeting Staff/Sr. Staff (`10+ years`) JDs — let scope, scale, and prior `Staff Software Engineer` titles speak.
- **External-resume safety:** Strictly exclude internal employer codenames, internal URLs/hostnames, internal repo names, or confidential financial figures. Keep metrics rounded and technology names public.

## 4. Layout & Local Compilation Workflow (`tectonic`)
- **Single-column, ATS-safe LaTeX** (`resume.cls` in `resumes/<variant>/`).
- **Maintain both 1-Page and 2-Page variants** when tailoring for a high-priority role:
  - **1-Page:** Exact `1.0` page — punchy for cold portal submissions.
  - **2-Page:** Balanced `2.0` pages — let Experience flow naturally across Page 1 → Page 2 (avoid forced `\newpage` gaps that leave awkward whitespace on Page 1; ensure prior Staff title is visible on Page 1 where possible).
- **Mandatory Visual Verification:**
  1. Compile locally via `tectonic --outdir ../pdf <file>.tex` (or `make -C resumes`).
  2. Visually inspect **every rendered page** of each PDF (`read_file` with `page_image`) to verify exact page count, zero `Overfull \hbox` right-margin clipping, and balanced margins.
  3. Register new variants in `resumes/Makefile` and `server.py` (`list_resumes()`) so they appear in Engineering Career OS.
