# CRM Sales Dashboard with Reflex

## Context

Create a greenfield CRM sales dashboard in `/Users/tamle/Projects/test/` using **Reflex** (pure Python web framework) and **uv** (package manager). The dashboard displays random/mock CRM sales data with charts, KPI cards, a deals table, and sidebar navigation.

---

## Design System: "Obsidian Terminal"

**Aesthetic**: Dark Mode OLED + Glassmorphism hybrid — deep black surfaces with frosted-glass cards, warm amber/gold accents, and monospace data precision. Bloomberg Terminal meets luxury watchmaking.

### Typography (via Google Fonts)
| Role | Font | Weight | Notes |
|------|------|--------|-------|
| Display/Headings | **Syne** | 600, 700, 800 | Geometric, sharp, high-tech personality |
| Body/Data | **Fira Code** | 400, 500, 600 | Monospace for terminal-grade data precision |

Google Fonts URL: `https://fonts.googleapis.com/css2?family=Syne:wght@600;700;800&family=Fira+Code:wght@400;500;600&display=swap`

### Color Palette (CSS variables)
| Token | Hex | Usage |
|-------|-----|-------|
| `--bg-deep` | `#0a0a0c` | Page background (near-OLED black) |
| `--bg-surface` | `#141418` | Card surfaces, sidebar |
| `--bg-elevated` | `#1c1c22` | Hover states, elevated elements |
| `--border-subtle` | `#2a2a32` | Card borders, dividers |
| `--text-primary` | `#e8e6e3` | Primary text (warm off-white) |
| `--text-muted` | `#6b6b74` | Secondary/label text |
| `--accent-amber` | `#d4a853` | Primary accent (warm gold) — CTA color from design system |
| `--accent-glow` | `rgba(212,168,83,0.12)` | Hover glow effect |
| `--success` | `#34d399` | Positive trends, Closed Won |
| `--danger` | `#f87171` | Negative trends, Closed Lost |

### Visual Effects
| Effect | Implementation | Notes |
|--------|---------------|-------|
| Glass cards | `backdrop-filter: blur(16px)` + `bg rgba(20,20,24,0.7)` + 1px border | Glassmorphism on dark base |
| Grain overlay | `::after` pseudo with SVG noise at 3% opacity | Adds tactile texture |
| Entrance animation | `@keyframes fadeSlideUp` with staggered `animation-delay` | Cards fade+slide on load |
| Hover lift | `translateY(-2px)` + amber glow `box-shadow` | 200ms transition |
| Active nav indicator | 2px left amber border + amber-tinted bg | Sidebar active state |
| Minimal glow | `text-shadow: 0 0 10px` on accent text (sparingly) | OLED dark mode effect |
| Reduced motion | `@media (prefers-reduced-motion: reduce)` disables animations | Accessibility critical |
| Font display | `font-display: swap` on Google Fonts URL | Prevents FOIT |
| Z-index scale | sidebar=20, drawer-overlay=30, drawer=40 | Structured stacking |
| Scrollbar | Thin amber thumb on dark track | Custom styling |

### Charts Color Scheme
| Chart | Primary | Secondary | Notes |
|-------|---------|-----------|-------|
| Bar (Monthly Revenue) | `#d4a853` (amber) | `#3a3a44` (muted gray) | Revenue vs Target |
| Line (Sales Trend) | `#d4a853` (amber) | `#34d399` (emerald) | Sales vs Leads |
| Pie (Revenue Source) | `#d4a853, #34d399, #f87171, #818cf8, #94a3b8` | — | 5 distinct warm-cool tones |
| Area (Pipeline) | `#d4a853` stroke + `rgba(212,168,83,0.2)` fill | — | Gradient amber fill |

### Pre-Delivery Checklist
- [ ] No emojis as icons (Lucide icons via Reflex `rx.icon`)
- [ ] `cursor: pointer` on all clickable elements (sidebar items, buttons)
- [ ] Hover transitions 150-300ms
- [ ] Text contrast 7:1+ (off-white on near-black)
- [ ] Focus states visible for keyboard navigation
- [ ] `prefers-reduced-motion` respected in CSS
- [ ] `font-display: swap` on font imports
- [ ] Z-index scale: 10, 20, 30, 40 (not arbitrary 9999)
- [ ] Responsive at mobile/tablet/desktop breakpoints

---

## Project Structure

```
test/
├── pyproject.toml
├── requirements.txt
├── rxconfig.py
├── assets/
│   └── dashboard.css              # CSS variables, glass, grain, animations
└── crm_dashboard/
    ├── __init__.py
    ├── crm_dashboard.py            # Main app, page layout, theme, fonts
    ├── state.py                    # CRMState class + mock data generators
    ├── styles.py                   # Python style dicts referencing CSS vars
    └── components/
        ├── __init__.py
        ├── sidebar.py              # Sidebar with amber active indicator
        ├── stats.py                # Glass-effect KPI stat cards
        ├── charts.py               # 4 charts with styled wrappers
        └── table.py                # Deals table with stage badges
```

## Implementation Steps

### Step 1: Initialize project with uv + Reflex
- `uv init --name crm-dashboard` then `uv add reflex`
- `uv run reflex init --name crm_dashboard`
- Create `components/` subdirectory and all component files
- Generate `requirements.txt` via `uv export --format requirements-txt > requirements.txt`

### Step 2: `assets/dashboard.css` — Design foundation
Custom CSS file loaded via `rx.App(stylesheets=[...])`. Contains:
- `:root` block with all CSS color/spacing variables
- `.glass-card`: `backdrop-filter: blur(16px)`, `background: rgba(20,20,24,0.7)`, `border: 1px solid var(--border-subtle)`, `border-radius: 16px`, hover transition with `translateY(-2px)` + amber glow shadow
- `.grain-overlay::after`: absolute fill, SVG noise pattern via `url("data:image/svg+xml,...")`, 3% opacity, `pointer-events: none`
- `@keyframes fadeSlideUp`: `from { opacity:0; transform:translateY(12px) }` to `{ opacity:1; transform:translateY(0) }`
- `.stagger-1` through `.stagger-8`: incremental `animation-delay` (0.05s steps)
- `.sidebar-active`: `border-left: 2px solid var(--accent-amber)`, amber-tinted bg
- `.stat-value`: Syne font, 2rem, bold, amber color
- `.stat-label`: Fira Code, uppercase, letter-spacing 0.08em, muted color
- `.table-header-cell`: uppercase, letter-spacing 0.06em, Fira Code, muted
- `.badge-won`, `.badge-lost`, `.badge-lead`, `.badge-qualified`, `.badge-proposal`, `.badge-negotiation`: pill-shaped stage badges with semi-transparent colored backgrounds
- `@media (prefers-reduced-motion: reduce)`: disable all animations
- Custom scrollbar: thin, amber thumb, dark track
- `*:focus-visible`: amber outline for keyboard accessibility

### Step 3: `styles.py` — Python style constants
- `ACCENT_COLOR = "amber"` (Radix amber for `rx.theme`)
- `SIDEBAR_WIDTH = "16em"`
- `SIDEBAR_STYLE`: fixed positioning, `var(--bg-surface)` bg, right border
- `CONTENT_STYLE`: margin-left offset, `var(--bg-deep)` bg, padding
- Style dicts reference CSS vars and classes via `class_name` prop

### Step 4: `state.py` — Data layer
- 5 seeded generator functions (`random.seed(N)` for reproducibility):
  - `_generate_monthly_revenue()` — 12 months: month, revenue, target, deals
  - `_generate_sales_trend()` — 30 days: date (MM/DD), sales, leads. X-axis shows last 30 days
  - `_generate_revenue_by_source()` — 5 sources: name, value. Only the most recent period is visualised
  - `_generate_pipeline_data()` — 5 stages: stage, value (descending funnel)
  - `_generate_deals()` — 15 records: name, company, value, stage, date, rep
- `CRMState(rx.State)`:
  - State vars for each dataset + `active_page: str`
  - Computed vars: `total_revenue` (formatted $), `deals_closed` (count), `conversion_rate` (%), `avg_deal_size` (formatted $), `recent_deals` (top 10 sorted by date)
  - Event handler: `set_active_page(page: str)`

### Step 5: `components/sidebar.py` — Obsidian sidebar
- `sidebar_item(text, icon, href)`: Lucide icon + text, conditional `sidebar-active` class, `cursor: pointer`, hover bg transition 200ms
- `sidebar_items()`: Dashboard, Deals, Contacts, Analytics, Settings (with icons: layout-dashboard, handshake, users, bar-chart-4, settings)
- `sidebar()`:
  - Desktop: fixed 16em, logo "APEX CRM" in Syne with amber dot, nav items, spacer, user section (initials circle + name)
  - Mobile: `rx.drawer` with same content, z-index 30/40

### Step 6: `components/stats.py` — Glass KPI cards
- `stat_card(title, value, icon, trend, trend_color)`:
  - `class_name="glass-card stagger-N fadeSlideUp"`
  - Title: `.stat-label` class (Fira Code, uppercase, muted)
  - Value: `.stat-value` class (Syne, 2rem, amber)
  - Trend: small text with color (green/red), includes arrow indicator
  - Icon: top-right, amber tint, 20px Lucide icon
- `stats_row()`: responsive grid — `repeat(4, 1fr)` desktop, `repeat(2, 1fr)` tablet, `1fr` mobile

### Step 7: `components/charts.py` — Styled chart cards
Each chart in a `.glass-card` wrapper with stagger animation + heading in Syne:
- `monthly_revenue_chart()`: bar chart, amber revenue bars + gray target bars, X-axis 12 months, legend + tooltip
- `sales_trend_chart()`: line chart, amber sales + emerald leads, monotone curves, X-axis last 30 days
- `revenue_by_source_chart()`: pie chart with 5-color palette, labels, latest period only
- `pipeline_value_chart()`: area chart, amber gradient, stages Lead→Closed Won
- `charts_grid()`: 2-column responsive grid with section heading "Performance Analytics"

### Step 8: `components/table.py` — Data table with badges
- `stage_badge(stage)`: `rx.match` maps stage → badge class name (`.badge-won`, `.badge-lost`, etc.)
- `deal_row(deal)`: 6-cell table row (Deal, Company, Value, Stage badge, Date, Rep)
- `deals_table()`: glass-card wrapper, "Recent Deals" heading (Syne), `rx.table.root` with `.table-header-cell` styled headers, `rx.foreach(CRMState.recent_deals, deal_row)`

### Step 9: `crm_dashboard.py` — Main entry point
- `rx.App` config:
  - `stylesheets=["/dashboard.css", "<Google Fonts URL with display=swap>"]`
  - `theme=rx.theme(appearance="dark", accent_color="amber", radius="large")`
- `header()`: "Sales Dashboard" (Syne h1), subtitle (Fira Code, muted), date, `rx.color_mode.button`
- `index()` page: `rx.box(sidebar(), rx.box(content..., class_name="grain-overlay", **CONTENT_STYLE))`

### Step 10: Finalize
- `components/__init__.py`: re-export `sidebar`, `stats_row`, `charts_grid`, `deals_table`
- `uv export --format requirements-txt > requirements.txt`

## Scope of Impact

| File | Functions/Constants Added |
|---|---|
| `assets/dashboard.css` | CSS variables, 8+ utility classes, 1 keyframe, media queries, scrollbar |
| `styles.py` | 7 style constants/dicts |
| `state.py` | 5 generators, 1 State class (5 computed vars, 1 handler) |
| `components/sidebar.py` | `sidebar_item()`, `sidebar_items()`, `sidebar()` |
| `components/stats.py` | `stat_card()`, `stats_row()` |
| `components/charts.py` | 4 chart functions + `charts_grid()` |
| `components/table.py` | `stage_badge()`, `deal_row()`, `deals_table()` |
| `crm_dashboard.py` | `header()`, `index()`, `app` |

**No existing files modified** — greenfield project (12 new files).

## Verification

1. `uv run reflex run` — app compiles and opens at `http://localhost:3000`
2. Dark OLED theme with amber accents, Syne headings, Fira Code body text
3. Glass cards with frosted blur + subtle grain texture on content area
4. Cards stagger-animate in on page load (fade + slide up)
5. Hover on cards: lift 2px + amber glow shadow (200ms transition)
6. 4 KPI stat cards with amber values and green/red trend indicators
7. 4 charts with amber-themed palette, tooltips on hover
8. Deals table with colored stage pill badges
9. Sidebar: amber active bar, APEX CRM logo, user section
10. Color mode toggle works (dark ↔ light)
11. Responsive: stats 4→2→1 cols, charts 2→1 cols
12. `prefers-reduced-motion` disables animations
13. Focus-visible: amber outline on keyboard navigation
