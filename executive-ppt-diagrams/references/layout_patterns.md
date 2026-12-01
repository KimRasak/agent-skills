# Executive PPT Diagram Design System & Layout Patterns

## 1. Typography & Canvas Tokens

- **Canvas**: `1920 × 1040` (5-step flowchart) or `1920 × 1020` (KPI comparison dashboard); pure `#FFFFFF` background.
- **Outer Margin**: `44px`–`48px` left/right; top accent pill at `y = 28`, `width = 76`, `height = 6`, `rx = 3`.
- **Font Stack**:
  `'PingFang SC', 'Hiragino Sans GB', 'Noto Sans CJK SC', 'Microsoft YaHei', -apple-system, sans-serif`
- **Type Scale**:
  - Slide Title: `36px`, `font-weight="700"`, `#0F172A`, `letter-spacing="-0.5"`
  - Slide Subtitle: `18px`, `font-weight="400"`, `#475569`
  - Panel / Card Title: `22px`, `font-weight="700"`, `#0F172A`
  - Sub-item Heading: `15.5px`–`16px`, `font-weight="700"`, `#1E293B`
  - Body / Caption: `13px`–`14px`, `font-weight="400"`, `#475569`
  - KPI Hero Number: `24px`–`32px`, `font-weight="700"`

## 2. Semantic Color Palette (Low-Saturation PPT Friendly)

| Role | Primary | Soft Fill | Border | Badge Fill | Badge Text |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Blue (Input / Primary) | `#2563EB` | `#F8FAFF` / `#EFF6FF` | `#BFDBFE` | `#DBEAFE` | `#1D4ED8` |
| Indigo (Planning) | `#4F46E5` | `#F8F8FF` | `#C7D2FE` | `#E0E7FF` | `#4338CA` |
| Deep Blue (Hero Highlight) | `#1D4ED8` | `#EFF6FF` | `#3B82F6` (`2.2px`) | `#1D4ED8` | `#FFFFFF` |
| Teal (QA / Guardrail) | `#0D9488` | `#F2FCFA` | `#99F6E4` | `#CCFBF1` | `#0F766E` |
| Green (Delivery / Win) | `#059669` | `#F2FCF7` / `#ECFDF5` | `#A7F3D0` | `#D1FAE5` | `#047857` |
| Purple (Latency / Perf) | `#7C3AED` | `#F5F3FF` | `#DDD6FE` | `#EDE9FE` | `#6D28D9` |
| Amber (Previous Gen / Loop) | `#F59E0B` | `#FFFBEB` | `#FCD34D` | `#FEF3C7` | `#B45309` |
| Slate (Before Baseline) | `#94A3B8` | `#F8FAFC` | `#E2E8F0` | `#F1F5F9` | `#475569` |

## 3. Shadows & Markers (`<defs>`)

```xml
<filter id="cardShadow" x="-6%" y="-6%" width="112%" height="114%">
  <feDropShadow dx="0" dy="6" stdDeviation="10" flood-color="#0F172A" flood-opacity="0.06"/>
</filter>
<filter id="hiShadow" x="-8%" y="-8%" width="116%" height="118%">
  <feDropShadow dx="0" dy="10" stdDeviation="14" flood-color="#1D4ED8" flood-opacity="0.14"/>
</filter>
<marker id="arrowBlue" viewBox="0 0 12 12" refX="9" refY="6" markerWidth="8" markerHeight="8" orient="auto-start-reverse">
  <path d="M 1 1.5 L 10 6 L 1 10.5 z" fill="#64748B"/>
</marker>
<marker id="arrowAmber" viewBox="0 0 12 12" refX="9" refY="6" markerWidth="8" markerHeight="8" orient="auto-start-reverse">
  <path d="M 1 1.5 L 10 6 L 1 10.5 z" fill="#D97706"/>
</marker>
```

## 4. Pattern A: 5-Step Production Pipeline (`1920 × 1040`)

- **Header (`y = 28..115`)**: Left title + subtitle; right 3 KPI pills (`width ~205`, `height 74`, `rx 12`).
- **5 Step Cards (`y = 152`, `h = 656`)**:
  - `card_w = (1920 - 2*44 - 4*26) / 5 = 345.6px`, `rx = 18`.
  - Top colored cap bar (`h = 22px`), step badge (`S01`–`S05`), right-aligned role tag pill, title + English subtitle + divider line.
  - 4 white inner sub-cards (`h = 92`, `gap = 12`, `rx = 12`), each holding 1 bold heading + 2 concise lines (`<= 16–18` CJK chars/line).
  - Bottom deliverable box (`h = 62`, `rx = 11`) inside each card.
- **Connectors**: Horizontal arrows between cards at `y = card_y + 206`; dashed amber feedback loops underneath (`loop_y1 = card_y + card_h + 26`, `loop_y2 = card_y + card_h + 62`) with pill labels centered on the path.
- **Bottom Summary Strip (`y = 900`, `h = 104`, `rx = 16`)**: 4 KPI columns separated by vertical `#CBD5E1` dividers on a subtle `linearGradient` (`#F8FAFC → #EFF6FF → #F0FDF4`).

## 5. Pattern B: Before/After Metrics Dashboard (`1920 × 1020`)

- **Header (`y = 28..115`)**: Left title + subtitle; top-right 3-item horizontal color legend (Before Slate / Prev-Gen Amber / Current Blue).
- **Top 4 Hero Delta Cards (`y = 148`, `h = 250`, `gap = 24`)**:
  - Card title + dataset subtitle.
  - Side-by-side white sub-boxes: `Before` (muted gray) `→` `After` (colored `1.8px` border + bold metric).
  - Full-width solid colored bottom pill (`h = 36`, `rx = 10`) stating the headline improvement (e.g., `Error Rate -60%` / `Throughput 2.5×`).
- **Bottom 2-Column Split (`y = 430`, `h = 564`, `gap = 28`)**:
  - **Left Panel (`w = 1040`)**: Horizontal grouped bar chart (3 bars per metric group, `h = 15`, `rx = 4`, `★` marker on winning bar).
  - **Right Panel (`w = 756`)**: 4-row evolution list (progress bar + latency/throughput + right-aligned cost; current best row highlighted in `#EFF6FF` with `#3B82F6` border) + green bottom benchmark callout box (`h = 122`).
