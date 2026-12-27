# Screen Blueprints — 6 Core Financial Workflows

Use these blueprints to scaffold each screen with strict visual hierarchy, zero double-counting invariants, and concrete next-action loops.

---

## 1. Total Wealth & Trajectory

- **What is happening (`HeroKpiStrip`):**
  1. Total Net Worth (`$`, YTD `+$` / `+%`, goal `%` funded).
  2. 401(k) & Retirement (`$`, `%` of NW, annual contribution cap progress `$ / $` & `%`).
  3. 3Y/5Y CAGR vs. Benchmark (`%` CAGR, `+%` alpha pill, Sharpe ratio).
  4. Goal Forecast Status (projected retirement/FI date or gap `$` & `%`).
- **Why (`FocusedChartCard` — 1 focal visual):**
  - Recharts `<AreaChart>` with actual solid line + benchmark/goal dotted pacing line.
  - Segmented mode toggle: `Net Worth | Liquid | 401(k) | Real Estate`.
  - Horizon toggle: `1M | 3M | YTD | 1Y | ALL`.
  - Scrubbing updates the header readout with exact date, `$`, `%`, and benchmark delta.
- **What next (`ActionTicketCard` + `SlideOverDrawer`):**
  - Account breakdown `SortableDataTable` (Account, Type, Balance `$` + `% NW`, YTD `$` + `%`, Sync Status).
  - Clicking 401(k) opens drawer showing Pre-Tax / Roth / Employer Match split + remaining cap contribution ticket.

---

## 2. Portfolio, Quality & Decisions

- **What is happening (`HeroKpiStrip`):**
  - Invested Portfolio (`$`, day & total `$`/`%`), Portfolio Quality Grade (`A`–`F` weighted average), Max Drift (`%` + ticker), Pending Action Tickets (`count` + total `$` / `%`).
- **Why + What Next (12-col focal row):**
  - **Left (7 cols) — `FocusedChartCard`:** Risk X-Ray toggle (`Sector Allocation | Factor Exposure | Quality A–F Distribution`). Use horizontal stacked bars or treemap—never a >5-slice pie chart.
  - **Right (5 cols) — `ActionTicketCard` Queue:** Ranked by risk/tax priority (`TRIM`, `HARVEST`, `BUY`, `MOVE CASH`) showing exact `$`, `% NW`, 1-line rationale, before → after drift/tax impact, and `Stage Ticket` CTA.
- **Detail Table (`SortableDataTable`):**
  - Tabbed view: `Holdings | Watchlist Screener | Catalysts`.
  - Columns: Ticker/Name, `GradeBadge` (`A`–`F`), Value (`$` + `%`), Unrealized G/L (`$` + `%`), Target Drift (`%`), Signal Pill.
  - Row click opens `SlideOverDrawer`: Tax lots, A–F factor scorecard, recent curated catalysts, and pre-filled Order Ticket.

---

## 3. Earnings & Cashflow

- **What is happening (`HeroKpiStrip`):**
  - Gross Compensation (`$`, YoY `$` & `%`), Effective Tax Burden (`$` & `%` effective + marginal), Net Savings & Invested (`$` & `%` savings rate vs. target), Unallocated / Surplus (`$`).
- **Why (`FocusedChartCard` — End-to-End Money-Flow Sankey):**
  - Rendered with `d3-sankey` + declarative React `<svg>`.
  - Flow columns: `Gross Sources (Salary, Bonus, Equity)` → `Deductions (Fed/State/FICA Tax, 401k, Benefits)` + `Net Take-Home` → `Spending Groups` + `Net Savings`.
  - Segmented toggle: `Monthly | Quarterly | YTD | Annual`.
  - Clicking any node highlights its upstream/downstream path and opens `SlideOverDrawer` with YoY growth and effective-rate breakdown.

---

## 4. Spending Intelligence (Zero Double-Counting Contract)

### Mandatory Data Integrity Rules
1. **Protected `Transfer` Class:** Credit card bill payments, checking-to-savings transfers, and brokerage cash sweeps MUST be tagged `flow_class = 'TRANSFER'` and excluded from spending totals and Sankey outflows.
2. **Conservation of Flow Assertion:** Assert `|Total Inflows − (Total Outflows + Net Savings)| < $0.01`. Display a `0 Double-Count` status pill showing total excluded transfer volume (`$`) so users trust the math.
3. **Group-First Hierarchy:** Default Sankey displays 5–8 top-level Groups (`Housing`, `Food & Dining`, `Travel`, `Recurring`, `Discretionary`, `Net Savings`). Clicking a Group filters the itemized ledger below.

### Layout
- **Focal Visual (`FocusedChartCard`):** Toggle between `Spending Sankey | Monthly Pacing (Actual vs. Ideal dotted line) | Recurring Bills`.
- **Ledger (`SortableDataTable`):** Searchable + filterable by clicked Sankey node. Excluded transfers remain visible when searching, styled muted with `Transfer (Excluded)` pill and strikethrough amount.
- **Inline Rule Editor (`SlideOverDrawer`):** Clicking any transaction lets the user recategorize, toggle `Exclude from Sankey`, or save a merchant auto-rule without leaving the screen.

---

## 5. Operations & Data Hygiene

- **What is happening (`HeroKpiStrip` — Validation Scorecard):**
  - Conservation of Flow (`PASS` / `FAIL` + `$` variance), Statement Coverage (`34 / 36` & `%`), Duplicate Transfers Auto-Excluded (`count`), Auto-Categorization Rate (`%`).
- **Focal Visual — Statement Freshness Calendar Grid:**
  - Compact CSS Grid / table: Rows = Accounts, Columns = Trailing 6–12 Months + `Last Sync`.
  - Cells render semantic `StatusPill` tiles: `Fresh` (`--gain`), `Stale >7d` (`--warn`), `Missing` (`--loss`).
- **What next (`SlideOverDrawer`):**
  - Clicking any `Stale` or `Missing` cell opens sync diagnostics, balance reconciliation (`Beginning + Net Tx = Ending`), and a one-click `Re-sync / Upload Statement` action.

---

## 6. Standalone Market Pulse

- **Top Strip (Macro Indices with Inline `Sparkline`s):**
  - 4–6 compact cards (`S&P 500`, `NASDAQ 100`, `10Y Treasury`, `VIX`, `BTC/Gold`) showing current value (`tabular-nums`), `$` / `bps` + `%` change, and a borderless SVG `Sparkline`.
- **Focal Row (12-col):**
  - **Left (8 cols) — Sector Rotation Heatmap:** CSS Grid tiles weighted/annotated with S&P weight (`%`) and return (`%`), color intensity via `color-mix(in srgb, var(--gain|--loss) <alpha>%, transparent)`. Segmented toggle: `1D | 1W | 1M | YTD`.
  - **Right (4 cols) — Market Sentiment Gauge:** Clean half-arc SVG gauge (`0–100`) with 3 supporting breadth/credit metrics below (`% > 50d SMA`, `HY Spread`, `Next Macro Event`).
- **Drill-Down (`SlideOverDrawer`):**
  - Clicking any sector tile or macro card opens top movers, constituent sparklines, and a curated catalyst news feed.
