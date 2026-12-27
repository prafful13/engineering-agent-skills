# Component Grammar — Reusable UI Primitives

Production-ready React + TypeScript + Tailwind patterns for the 6 core primitives plus lightweight visualization helpers. All components enforce `tabular-nums`, paired `$` / `%` readouts, and semantic theme tokens.

---

## 1. `HeroKpiStrip`

Answers **"What is happening?"** in 3–4 scannable cards.

```tsx
import { formatCurrency, formatSignedCurrency, formatSignedPct } from '../lib/format';

export interface KpiItem {
  label: string;
  value: number;
  valueFormat?: 'currency' | 'percent' | 'count';
  deltaAmount?: number;
  deltaPct?: number;
  contextLine: string;
  badgeText?: string;
  tone?: 'gain' | 'loss' | 'warn' | 'neutral';
}

export function HeroKpiStrip({ items }: { items: KpiItem[] }) {
  return (
    <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3">
      {items.map((item) => {
        const toneCls =
          item.tone === 'gain'
            ? 'bg-[var(--gain-bg)] text-[var(--gain)]'
            : item.tone === 'loss'
              ? 'bg-[var(--loss-bg)] text-[var(--loss)]'
              : item.tone === 'warn'
                ? 'bg-[var(--warn-bg)] text-[var(--warn)]'
                : 'bg-[var(--bg-elevated)] text-[var(--text-secondary)]';

        const displayVal =
          item.valueFormat === 'percent'
            ? `${item.value.toFixed(1)}%`
            : item.valueFormat === 'count'
              ? item.value.toLocaleString()
              : formatCurrency(item.value);

        return (
          <div
            key={item.label}
            className="bg-[var(--bg-surface)] border border-[var(--border-subtle)] rounded-xl p-4 space-y-1.5"
          >
            <div className="flex items-center justify-between gap-2">
              <span className="text-xs text-[var(--text-secondary)]">{item.label}</span>
              {(item.badgeText || item.deltaPct !== undefined) && (
                <span className={`text-xs font-medium tabular-nums px-1.5 py-0.5 rounded ${toneCls}`}>
                  {item.badgeText ?? formatSignedPct(item.deltaPct!)}
                </span>
              )}
            </div>
            <div className="text-2xl font-semibold tracking-tight tabular-nums text-[var(--text-primary)]">
              {displayVal}
            </div>
            <div className="text-xs text-[var(--text-secondary)] tabular-nums">
              {item.deltaAmount !== undefined && `${formatSignedCurrency(item.deltaAmount)} · `}
              {item.contextLine}
            </div>
          </div>
        );
      })}
    </div>
  );
}
```

---

## 2. `FocusedChartCard` (With Segmented Toggles & Scrub Readout)

Enforces the **max 1–2 focal visuals** invariant by replacing stacked redundant charts with segmented mode/horizon pills.

```tsx
import type { ReactNode } from 'react';

interface FocusedChartCardProps<M extends string, H extends string> {
  title: string;
  scrubReadout: ReactNode;
  modes: readonly M[];
  activeMode: M;
  onModeChange: (m: M) => void;
  horizons?: readonly H[];
  activeHorizon?: H;
  onHorizonChange?: (h: H) => void;
  footer?: ReactNode;
  children: ReactNode;
}

export function FocusedChartCard<M extends string, H extends string>({
  title,
  scrubReadout,
  modes,
  activeMode,
  onModeChange,
  horizons,
  activeHorizon,
  onHorizonChange,
  footer,
  children,
}: FocusedChartCardProps<M, H>) {
  return (
    <section className="bg-[var(--bg-surface)] border border-[var(--border-subtle)] rounded-xl p-4 space-y-4">
      <div className="flex flex-wrap items-start justify-between gap-3">
        <div>
          <h2 className="text-sm font-semibold text-[var(--text-primary)]">{title}</h2>
          <div className="text-xs text-[var(--text-secondary)] mt-1 tabular-nums">{scrubReadout}</div>
        </div>
        <div className="flex flex-wrap items-center gap-2">
          <div className="flex p-0.5 rounded-lg bg-[var(--bg-canvas)] border border-[var(--border-subtle)] text-xs">
            {modes.map((m) => (
              <button
                key={m}
                onClick={() => onModeChange(m)}
                className={`px-2.5 py-1 rounded-md font-medium cursor-pointer transition-colors ${
                  m === activeMode
                    ? 'bg-[var(--accent-primary)] text-[var(--accent-primary-fg)]'
                    : 'text-[var(--text-secondary)] hover:text-[var(--text-primary)]'
                }`}
              >
                {m}
              </button>
            ))}
          </div>
          {horizons && activeHorizon && onHorizonChange && (
            <div className="flex p-0.5 rounded-lg bg-[var(--bg-canvas)] border border-[var(--border-subtle)] text-xs">
              {horizons.map((h) => (
                <button
                  key={h}
                  onClick={() => onHorizonChange(h)}
                  className={`px-2 py-1 rounded-md font-medium cursor-pointer ${
                    h === activeHorizon
                      ? 'bg-[var(--bg-elevated)] text-[var(--text-primary)]'
                      : 'text-[var(--text-secondary)]'
                  }`}
                >
                  {h}
                </button>
              ))}
            </div>
          )}
        </div>
      </div>
      <div className="w-full min-w-0">{children}</div>
      {footer && (
        <div className="flex flex-wrap items-center justify-between gap-2 pt-2 border-t border-[var(--border-subtle)] text-xs text-[var(--text-secondary)]">
          {footer}
        </div>
      )}
    </section>
  );
}
```

---

## 3. `ActionTicketCard`

Answers **"What should I do next?"** with exact `$` & `%` sizing, rationale, and impact preview.

```tsx
import { formatCurrency, formatSignedPct } from '../lib/format';

export type ActionType = 'BUY' | 'TRIM' | 'HARVEST' | 'MOVE CASH';

export interface ActionTicket {
  id: string;
  action: ActionType;
  title: string;
  amountUsd: number;
  portfolioPct: number;
  rationale: string;
  impactPreview: string;
  staged?: boolean;
}

export function ActionTicketCard({
  ticket,
  onToggleStage,
}: {
  ticket: ActionTicket;
  onToggleStage: (id: string) => void;
}) {
  const badgeTone =
    ticket.action === 'TRIM'
      ? 'bg-[var(--warn-bg)] text-[var(--warn)]'
      : ticket.action === 'HARVEST' || ticket.action === 'BUY'
        ? 'bg-[var(--gain-bg)] text-[var(--gain)]'
        : 'bg-[var(--bg-elevated)] text-[var(--accent-primary)]';

  return (
    <div className="p-3 rounded-lg border border-[var(--border-subtle)] bg-[var(--bg-canvas)]/60 space-y-2">
      <div className="flex items-start justify-between gap-2">
        <div className="space-y-0.5 min-w-0">
          <div className="flex items-center gap-2">
            <span className={`text-xs font-semibold px-1.5 py-0.5 rounded ${badgeTone}`}>
              {ticket.action}
            </span>
            <span className="text-xs font-semibold text-[var(--text-primary)] truncate">
              {ticket.title}
            </span>
          </div>
          <p className="text-xs text-[var(--text-secondary)]">{ticket.rationale}</p>
        </div>
        <div className="text-right shrink-0 tabular-nums">
          <div className="text-xs font-semibold">{formatCurrency(ticket.amountUsd)}</div>
          <div className="text-xs text-[var(--text-secondary)]">
            {formatSignedPct(ticket.portfolioPct)} NW
          </div>
        </div>
      </div>
      <div className="flex items-center justify-between gap-2 pt-1.5 border-t border-[var(--border-subtle)]">
        <span className="text-xs text-[var(--text-secondary)] tabular-nums">
          {ticket.impactPreview}
        </span>
        <button
          onClick={() => onToggleStage(ticket.id)}
          className={`shrink-0 px-2.5 py-1 rounded-md text-xs font-medium cursor-pointer ${
            ticket.staged
              ? 'bg-[var(--gain-bg)] text-[var(--gain)]'
              : 'bg-[var(--accent-primary)] text-[var(--accent-primary-fg)]'
          }`}
        >
          {ticket.staged ? '✓ Staged' : 'Stage Ticket'}
        </button>
      </div>
    </div>
  );
}
```

---

## 4. `SortableDataTable` (Mandatory `↑` / `↓` / `↕` + `tabular-nums`)

```tsx
import { useMemo, useState, type ReactNode } from 'react';

export interface ColumnDef<T> {
  key: keyof T & string;
  label: string;
  align?: 'left' | 'right';
  sortValue?: (row: T) => number | string;
  render: (row: T) => ReactNode;
}

export function SortableDataTable<T extends { id: string }>({
  rows,
  columns,
  defaultSortKey,
  onRowClick,
}: {
  rows: T[];
  columns: ColumnDef<T>[];
  defaultSortKey: keyof T & string;
  onRowClick?: (row: T) => void;
}) {
  const [sortKey, setSortKey] = useState<string>(defaultSortKey);
  const [sortDir, setSortDir] = useState<'asc' | 'desc'>('desc');

  const sorted = useMemo(() => {
    const col = columns.find((c) => c.key === sortKey);
    return [...rows].sort((a, b) => {
      const av = col?.sortValue ? col.sortValue(a) : (a[sortKey as keyof T] as unknown as string | number);
      const bv = col?.sortValue ? col.sortValue(b) : (b[sortKey as keyof T] as unknown as string | number);
      if (typeof av === 'string' && typeof bv === 'string') {
        return sortDir === 'asc' ? av.localeCompare(bv) : bv.localeCompare(av);
      }
      return sortDir === 'asc' ? Number(av) - Number(bv) : Number(bv) - Number(av);
    });
  }, [rows, columns, sortKey, sortDir]);

  const toggleSort = (key: string) => {
    if (key === sortKey) setSortDir((d) => (d === 'desc' ? 'asc' : 'desc'));
    else {
      setSortKey(key);
      setSortDir('desc');
    }
  };

  return (
    <div className="overflow-x-auto">
      <table className="w-full text-left border-collapse text-xs">
        <thead className="sticky top-0 bg-[var(--bg-canvas)] border-b border-[var(--border-subtle)] text-[var(--text-secondary)]">
          <tr>
            {columns.map((col) => {
              const indicator = col.key === sortKey ? (sortDir === 'asc' ? '↑' : '↓') : '↕';
              return (
                <th
                  key={col.key}
                  onClick={() => toggleSort(col.key)}
                  className={`px-3 py-2.5 font-medium cursor-pointer select-none whitespace-nowrap ${
                    col.align === 'right' ? 'text-right' : 'text-left'
                  }`}
                >
                  {col.label} <span className="ml-1 opacity-75">{indicator}</span>
                </th>
              );
            })}
          </tr>
        </thead>
        <tbody className="divide-y divide-[var(--border-subtle)]">
          {sorted.map((row) => (
            <tr
              key={row.id}
              onClick={() => onRowClick?.(row)}
              className={onRowClick ? 'hover:bg-[var(--bg-hover)] cursor-pointer transition-colors' : ''}
            >
              {columns.map((col) => (
                <td
                  key={col.key}
                  className={`px-3 py-2.5 ${col.align === 'right' ? 'text-right tabular-nums' : 'text-left'}`}
                >
                  {col.render(row)}
                </td>
              ))}
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
```

---

## 5. `SlideOverDrawer`

```tsx
import type { ReactNode } from 'react';

export function SlideOverDrawer({
  open,
  kicker,
  title,
  onClose,
  children,
}: {
  open: boolean;
  kicker: string;
  title: string;
  onClose: () => void;
  children: ReactNode;
}) {
  if (!open) return null;
  return (
    <>
      <div className="fixed inset-0 bg-black/40 z-40" onClick={onClose} />
      <aside className="fixed top-0 right-0 h-full w-full max-w-md bg-[var(--bg-surface)] border-l border-[var(--border-subtle)] z-50 flex flex-col shadow-2xl">
        <div className="px-5 py-4 border-b border-[var(--border-subtle)] flex items-center justify-between gap-2">
          <div>
            <div className="text-xs text-[var(--text-secondary)] uppercase tracking-wide">{kicker}</div>
            <h3 className="text-base font-semibold text-[var(--text-primary)] mt-0.5">{title}</h3>
          </div>
          <button
            onClick={onClose}
            className="px-2.5 py-1 rounded-md text-xs border border-[var(--border-subtle)] hover:bg-[var(--bg-hover)] cursor-pointer"
          >
            Close ✕
          </button>
        </div>
        <div className="p-5 overflow-y-auto flex-1 space-y-4 text-xs">{children}</div>
      </aside>
    </>
  );
}
```

---

## 6. `StatusPill` & `GradeBadge`

```tsx
export function StatusPill({
  label,
  tone,
}: {
  label: string;
  tone: 'gain' | 'warn' | 'loss' | 'neutral';
}) {
  const cls =
    tone === 'gain'
      ? 'bg-[var(--gain-bg)] text-[var(--gain)]'
      : tone === 'warn'
        ? 'bg-[var(--warn-bg)] text-[var(--warn)]'
        : tone === 'loss'
          ? 'bg-[var(--loss-bg)] text-[var(--loss)]'
          : 'bg-[var(--bg-elevated)] text-[var(--text-secondary)]';
  return <span className={`inline-flex items-center px-2 py-0.5 rounded-full text-xs font-medium ${cls}`}>{label}</span>;
}

export function GradeBadge({ grade }: { grade: 'A' | 'A−' | 'B+' | 'B' | 'B−' | 'C' | 'D' | 'F' }) {
  const tone = grade.startsWith('A') ? 'gain' : grade.startsWith('B') ? 'neutral' : grade === 'C' ? 'warn' : 'loss';
  return <StatusPill label={grade} tone={tone} />;
}
```

---

## 7. Lightweight Inline `Sparkline` Primitive (No Chart Library Needed)

```tsx
export function Sparkline({ points, positive }: { points: number[]; positive: boolean }) {
  if (points.length < 2) return null;
  const min = Math.min(...points);
  const max = Math.max(...points);
  const span = max - min || 1;
  const d = points
    .map((p, i) => {
      const x = (i / (points.length - 1)) * 96 + 2;
      const y = 38 - ((p - min) / span) * 32;
      return `${i === 0 ? 'M' : 'L'} ${x.toFixed(1)} ${y.toFixed(1)}`;
    })
    .join(' ');
  return (
    <svg viewBox="0 0 100 44" className="w-20 h-10 shrink-0" aria-hidden="true">
      <path
        d={d}
        fill="none"
        stroke={positive ? 'var(--gain)' : 'var(--loss)'}
        strokeWidth="2"
        strokeLinecap="round"
        strokeLinejoin="round"
      />
    </svg>
  );
}
```
