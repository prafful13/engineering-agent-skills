# Design Tokens — Financial Dashboard System

Drop these tokens into `src/styles/tokens.css` (imported before Tailwind) so every component adapts seamlessly between Light and Dark themes with WCAG AA+ contrast and zero hardcoded colors.

---

## 1. Color Tokens (Light & Dark)

```css
:root {
  /* Surfaces (Calm Neutral — never stark white glare) */
  --bg-canvas: #F8FAFC;
  --bg-surface: #FFFFFF;
  --bg-elevated: #F1F5F9;
  --bg-hover: rgba(15, 23, 42, 0.04);

  /* Structural Hairlines (prefer 1px borders over drop shadows) */
  --border-subtle: #E2E8F0;
  --border-strong: #CBD5E1;

  /* Typography Hierarchy (3-tier opacity scale) */
  --text-primary: #0F172A;
  --text-secondary: #475569;
  --text-tertiary: #94A3B8;

  /* Brand Accent (single restrained interactive color) */
  --accent-primary: #2563EB;
  --accent-primary-fg: #FFFFFF;

  /* Semantic Financial States (strictly directional / validation) */
  --gain: #059669;         /* Muted emerald — positive returns, pass, fresh */
  --gain-bg: rgba(5, 150, 105, 0.12);
  --loss: #DC2626;         /* Desaturated crimson — negative returns, error, missing */
  --loss-bg: rgba(220, 38, 38, 0.12);
  --warn: #D97706;         /* Warm amber — drift warning, stale >7d, trim */
  --warn-bg: rgba(217, 119, 6, 0.14);

  /* Category / Chart Series (distinct from gain/loss red-green) */
  --series-1: #2563EB;     /* Primary trend / Housing */
  --series-2: #7C3AED;     /* Secondary / Food & Dining */
  --series-3: #0891B2;     /* Travel & Lifestyle */
  --series-4: #EA580C;     /* Recurring / Bills */
  --series-5: #64748B;     /* Benchmark / Neutral */
}

.dark {
  /* Deep Slate Dark Mode (never pure #000000) */
  --bg-canvas: #0B0F17;
  --bg-surface: #111827;
  --bg-elevated: #1A2234;
  --bg-hover: rgba(248, 250, 252, 0.04);

  --border-subtle: #1F2937;
  --border-strong: #374151;

  --text-primary: #F3F4F6;
  --text-secondary: #9CA3AF;
  --text-tertiary: #6B7280;

  --accent-primary: #3B82F6;
  --accent-primary-fg: #FFFFFF;

  --gain: #34D399;
  --gain-bg: rgba(52, 211, 153, 0.14);
  --loss: #F87171;
  --loss-bg: rgba(248, 113, 113, 0.14);
  --warn: #FBBF24;
  --warn-bg: rgba(251, 191, 36, 0.15);

  --series-1: #60A5FA;
  --series-2: #A78BFA;
  --series-3: #22D3EE;
  --series-4: #FB923C;
  --series-5: #94A3B8;
}
```

---

## 2. Typography & Numeric Formatting Rules

- **Primary Font Stack:** `'Inter', 'Geist', 'IBM Plex Sans', -apple-system, BlinkMacSystemFont, sans-serif` (requires unambiguous `0`, `1`, `l`, `I` and native `tabular-nums`).
- **Minimum Text Size:** `12px` (`text-xs`) everywhere, including SVG axis labels and table metadata.
- **Scale & Weight Hierarchy:**
  - Hero KPI Figure: `24px–28px` (`text-2xl`), `font-semibold`, `tracking-tight`, `tabular-nums`.
  - Section / Card Title: `14px` (`text-sm`), `font-semibold`.
  - Table Cell & Body: `12px–13px`, `font-medium` for values, `font-normal` for labels.
  - Kicker / Metadata: `12px` (`text-xs`), `text-[var(--text-secondary)]`.

### Mandatory Number Formatters (`src/lib/format.ts`)

```ts
const MINUS = '\u2212'; // True mathematical minus sign, never ASCII hyphen '-'

export function formatCurrency(value: number, decimals = 0): string {
  const sign = value < 0 ? MINUS : '';
  const abs = Math.abs(value).toLocaleString('en-US', {
    minimumFractionDigits: decimals,
    maximumFractionDigits: decimals,
  });
  return `${sign}$${abs}`;
}

export function formatSignedCurrency(value: number, decimals = 0): string {
  if (value === 0) return `$${(0).toFixed(decimals)}`;
  return value > 0 ? `+${formatCurrency(value, decimals)}` : formatCurrency(value, decimals);
}

export function formatSignedPct(pct: number, decimals = 1): string {
  const sign = pct > 0 ? '+' : pct < 0 ? MINUS : '';
  return `${sign}${Math.abs(pct).toFixed(decimals)}%`;
}

export function formatDualDelta(amount: number, pct: number): string {
  return `${formatSignedCurrency(amount)} (${formatSignedPct(pct)})`;
}
```

---

## 3. Spacing, Density & Elevation Grid

- **Baseline Grid:** `4px` / `8px` multiples.
- **Page Container:** `max-w-7xl mx-auto px-4 sm:px-6 py-5 space-y-5`.
- **Card Padding:** `16px` (`p-4`), `rounded-xl`, `border border-[var(--border-subtle)]`, `bg-[var(--bg-surface)]`.
- **Table Density:** Compact `32px–36px` row height (`py-2.5 px-3`), sticky header (`sticky top-0`), `1px` row dividers.
- **Slide-Over Drawer Width:** `w-full max-w-md` (`448px`) to `max-w-lg` (`512px`), right-anchored with subtle backdrop scrim (`bg-black/40`).
