# Design

Visual system for the Dalvi Consultancy site. Register: brand. Direction: **engineered editorial** — a light, print-grade layout that reads like a precisely set engineering document. Paper ground, blue-black ink, one committed cobalt accent, hairline structure, restrained fast motion.

## Color

Strategy: **committed** — cobalt carries identity (buttons, links, marks, the drenched CTA/footer band); everything else is ink on paper. One accent, no gradients, no glassmorphism, no glows.

| Token | OKLCH | Hex (approx) | Role |
|---|---|---|---|
| `--paper` | `oklch(0.985 0.002 250)` | `#fafbfc` | Page background |
| `--paper-raised` | `oklch(1 0 0)` | `#ffffff` | Cards/panels needing separation |
| `--ink` | `oklch(0.22 0.02 255)` | `#141c28` | Headings, primary text |
| `--ink-soft` | `oklch(0.45 0.02 255)` | `#565f6e` | Body secondary, ≥4.5:1 on paper |
| `--rule` | `oklch(0.9 0.005 250)` | `#dfe3e8` | Hairline borders/rules |
| `--cobalt` | `oklch(0.47 0.2 262)` | `#2547d0` | Accent: actions, links, marks |
| `--cobalt-deep` | `oklch(0.4 0.19 262)` | `#1c37ab` | Accent hover/pressed |
| `--cobalt-ink` | `oklch(0.28 0.09 262)` | `#1a2450` | Drenched band (CTA/footer) bg |

The logo mark is cobalt (`#2547d0`) — one blue across the whole identity. The legacy azure `#0ea5e9` is retired.

Rules: shadows are rare and tinted toward ink-blue, never pure black. No dark sections other than the committed cobalt-ink band. Selection: cobalt bg, white text.

## Typography

- **Archivo** (self-hosted, 300–900): everything. Display at 700/800 with `-0.025em` tracking and 0.95–1.05 leading; body at 400/500, 1.6 leading, 65ch max.
- **Space Grotesk** (self-hosted): technical voice only — metadata, figures, nav labels, form labels. `font-variant-numeric: tabular-nums`.
- Hero display: `clamp(2.75rem, 7vw, 5.5rem)`. `text-wrap: balance` on h1–h3.
- No uppercase-tracked eyebrows above sections. Section identity comes from scale + hairline rules + meta labels in Space Grotesk (sentence case).
- Icons: Material Symbols Outlined, self-hosted, weight 400, used sparingly.

## Layout

- Container: 1200px max, 24px gutters (40px ≥ md).
- Hairline horizontal rules separate sections (engineering-sheet structure); sections share a left-aligned two-column header: meta label column + display heading column.
- Asymmetry over centering: headers left, content offset; the case-study grid mixes tile sizes.
- **IA order: proof first.** Hero closes with the *ledger* — a two-column typographic index of all 10 case studies — then Work (gallery) precedes Services. Nav order matches.
- Services = full-width static index rows (type-led), not a 3-card grid and not fake links; the section ends with one CTA.
- Case pages end with prev/next case navigation (looped) above the footer.
- Vertical rhythm: 96px–128px section padding, slightly heavier below than above.
- z-index scale: `--z-nav: 40; --z-menu: 50; --z-palette: 60; --z-toast: 70`.

## Motion

- Curves: `--ease-out: cubic-bezier(0.23, 1, 0.32, 1)`, `--ease-in-out: cubic-bezier(0.77, 0, 0.175, 1)`.
- Durations: hover/press 150ms; entrances 500–600ms, stagger 60–80ms; media wipes 800ms; nothing else over 600ms.
- Case media: clip-path wipe (`.reveal-media`) — the clip lives on the *content*, never the observed container (a fully clipped container never intersects, so the reveal would never fire).
- Buttons: `scale(0.98)` on `:active`; arrow icons nudge +3px on hover. Links: underline grows via `background-size`. Ledger/caption `↗` arrows slide in on hover.
- Nav scrollspy marks the active section (`aria-current` + underline).
- Scroll reveals enhance already-visible content (opacity 1 fallback without JS; `js`-class gate).
- Keyboard-initiated UI (command palette) opens near-instantly (≤120ms opacity only).
- `prefers-reduced-motion: reduce` removes transforms, keeps ≤200ms fades. Hover motion gated behind `(hover: hover) and (pointer: fine)`.

## Components

- **Buttons**: rectangular, 2px radius, Space Grotesk 500 label. Primary = cobalt fill/white; secondary = 1px ink border, transparent. No pills, no ghost+filled default pairing everywhere.
- **Case tiles**: full-opacity imagery, 4px radius, caption *below* the image (title + category + year) — gallery style, not text-on-gradient.
- **Forms**: white field, 1px rule border, 2px radius; focus = cobalt border + 2px offset ring; inline validation text in cobalt-deep.
- **FAQ**: side-by-side definition list (question left, answer right on desktop), not accordion.
- **Footer**: drenched cobalt-ink band, white text, includes privacy/terms links.
- **Command palette** (Ctrl+K): white panel, instant open, ink text, cobalt selection.

## Bans (carried from audit)

Gradient text; cyan→purple anything; glassmorphism; glow/neon shadows; particle canvases; scanlines; tilt cards; hover sounds; hijacked context menu; fake stats/avatars/terminals; uppercase tracked eyebrows; equal-card feature grids.
