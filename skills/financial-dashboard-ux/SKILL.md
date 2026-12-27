---
name: financial-dashboard-ux
description: >-
  Production-grade UI/UX design system, component grammar, and frontend architecture
  for personal finance, portfolio intelligence, cashflow/spending Sankeys, data hygiene,
  and market pulse dashboards. Use when designing, scaffolding, auditing, or refactoring
  any financial or data-dense web dashboard.
---

# Financial & Data-Dashboard UI/UX Design System

A calm, scannable, Apple-grade + terminal-precision design system for financial and data-dense web dashboards. Engineered for **human cognitive clarity** and **high AI-agent token efficiency**.

## Core Philosophy

Every screen must explicitly answer three questions in top-to-bottom visual order:
1. **What is happening?** — `HeroKpiStrip` with paired `$` and `%` deltas and a 1-line narrative takeaway.
2. **Why is it happening?** — `FocusedChartCard` (max 1–2 focal visuals with segmented toggles) + interactive scrubbing + `SortableDataTable` with `SlideOverDrawer` drill-downs.
3. **What should I do next?** — `ActionTicketCard` queue with exact `$` / `%` sizing, rationale, and before → after impact preview.

---

## Mandatory UX Invariants (Non-Negotiable)

| # | Invariant | Enforcement Rule |
| :--- | :--- | :--- |
| **1** | **Max 1–2 focal visuals per screen** | Never stack 4+ charts in a grid. Use segmented mode/horizon toggles (`Net Worth \| 401(k) \| Liquid` × `1M \| YTD \| 1Y \| ALL`) inside a single `FocusedChartCard`. |
| **2** | **Every table is sortable & tabular** | Every data table column header must support sorting with explicit `↑` / `↓` / `↕` indicators. All numeric cells must use `tabular-nums`, right-alignment, and Unicode minus (`−`, `U+2212`). |
| **3** | **Always pair `$` and `%` together** | Allocations, returns, deltas, drift, tax impact, and goal progress must always display both dollar amount and percentage together (e.g., `+$142,380 (+10.6%)`). |
| **4** | **Semantic color discipline** | Reserve green/red strictly for directional gain/loss or pass/fail status, always paired with `+`/`−` signs. Never use red/green for arbitrary spending categories. |
| **5** | **Zero double-counting in cashflow** | Sankeys and spending reports must enforce conservation of flow (`Inflows = Outflows + Net Savings`) by isolating credit card payments and internal sweeps into an excluded `Transfer` class. |
| **6** | **Contextual drill-down, not page jumps** | Clicking a holding, transaction, Sankey node, heatmap tile, or stale statement cell opens a `SlideOverDrawer` (`420px–520px`) or filters in place—preserving the user's dashboard context. |
| **7** | **Calm dual-theme surfaces** | Dark mode uses deep slate (`#0B0F17` / `#111827`), never pure `#000000`. Prefer `1px` hairline structural borders over heavy drop shadows. |

---

## Recommended Production Stack (AI-Agent Optimized)

Standardize on a single, low-hallucination stack across all dashboard projects:

- **Core:** `React 19 + TypeScript (strict) + Vite + Tailwind CSS v4 + Lucide Icons`
- **Standard Charts (Line, Area, Bar, Pacing Overlays):** `Recharts` — declarative JSX with shallow component trees yields the lowest token count and highest code accuracy.
- **Sankey Diagrams (Earnings & Spending):** `d3-sankey` (pure layout math, ~4 KB) rendered as declarative React `<svg>` for full control over transfer exclusion, node highlighting, and theme tokens.
- **Micro-Visuals (Sparklines, Sentiment Gauges, Sector Heatmaps, Freshness Calendars):** Custom ~40-line typed SVG / CSS-Grid React primitives (zero charting-library config bloat).
- **Tables:** `@tanstack/react-table` for searchable/paginated ledgers, or a typed `useSortableTable` hook for compact `< 100`-row tables.
- **Optional Escape Hatch:** Add TradingView `lightweight-charts` *only* when a screen requires interactive OHLC candlesticks or high-frequency live ticks.

---

## Reusable Component Grammar (6 Primitives)

Build every dashboard exclusively by composing these 6 primitives (full React + TypeScript + Tailwind recipes in [references/component-grammar.md](./references/component-grammar.md)):

1. **`HeroKpiStrip`** — 3–4 KPI cards: label, large `tabular-nums` value, paired `$` & `%` delta pill, optional inline sparkline, 1-line context note.
2. **`FocusedChartCard`** — Header with dynamic scrubbed readout, segmented mode/horizon toggles, single chart canvas (actual solid line + benchmark/target dotted line), compact legend footer.
3. **`ActionTicketCard`** — Action badge (`BUY` / `TRIM` / `HARVEST` / `MOVE CASH`), exact `$` & `%` sizing, 1–2 sentence *Why*, before → after impact preview, primary CTA button.
4. **`SortableDataTable`** — Sticky header, `↑` / `↓` / `↕` sort indicators on every column, `32px–36px` compact rows, hairline `1px` borders, right-aligned `tabular-nums`, row click triggers `SlideOverDrawer`.
5. **`SlideOverDrawer`** — Right-anchored `420px–520px` panel for tax lots, A–F report card breakdown, inline category/rule editing, or statement sync logs.
6. **`StatusPill` & `GradeBadge`** — Semantic pills for `Fresh` / `Stale` / `Missing`, `PASS` / `WARN` / `FAIL`, `Transfer (Excluded)`, and `A`–`F` portfolio grades.

---

## Reference Library (Load On Demand)

- **Design Tokens (Light/Dark CSS variables, typography, spacing, semantic palette):**
  [references/design-tokens.md](./references/design-tokens.md)
- **Component Recipes (React + TS + Tailwind implementations of all 6 primitives + Sankey/Heatmap/Sparkline):**
  [references/component-grammar.md](./references/component-grammar.md)
- **6 Core Screen Blueprints (Wealth, Portfolio, Earnings, Spending, Data Hygiene, Market Pulse):**
  [references/screen-blueprints.md](./references/screen-blueprints.md)

---

## Forbidden Anti-Patterns

- ❌ **"Wall of charts"** (3+ simultaneous charts competing for attention on one viewport).
- ❌ **Pie/donut charts with >5 slices** (use a horizontal bar list or sortable table with `$` and `%` instead).
- ❌ **Proportional numerals in tables or KPIs** (causes column jitter and broken decimal alignment).
- ❌ **Hyphen `-` instead of true minus `−`** (`U+2212`) on negative financial values.
- ❌ **Counting both credit card purchases and credit card bill payments** in spending totals or Sankeys.
- ❌ **Pure `#000000` dark backgrounds or neon `#00FF00` / `#FF0000`** gain/loss colors.
- ❌ **Dead-end metrics** (showing a warning or drift without an adjacent `ActionTicketCard` or inline fix).

---

## Pre-Ship QA Verification Checklist

Before considering any financial dashboard screen complete, verify:

- [ ] **Hierarchy:** Does the screen clearly answer *What is happening? → Why? → What should I do next?*
- [ ] **Focal Cap:** Are there at most 1–2 focal visualizations visible at once?
- [ ] **Tabular & Sortable:** Does every table have `tabular-nums`, right-aligned numbers, and working `↑` / `↓` / `↕` column sorting?
- [ ] **Dual Units:** Are `$` and `%` shown together on every allocation, delta, drift, and goal metric?
- [ ] **Flow Integrity:** If cashflow/spending is displayed, are credit card payments and internal transfers excluded and conservation of flow verified (`In = Out + Savings`)?
- [ ] **Dual Theme & Responsive:** Do both light and dark modes pass WCAG AA contrast with zero hardcoded colors, and do tables/drawers degrade cleanly on narrow viewports?
