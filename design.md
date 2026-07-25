# Design — Amor en Inglés

A locked design system for this app. Every page redesign reads this file before
emitting code. Do not regenerate per page — extend or amend this file when the
system needs to grow.

Produced by `hallmark redesign app/src` on 2026-07-20.

## Genre

**editorial.**

The app's central screen is a ~4.400-character teaching document with tables,
❌/✅ contrast pairs and IPA. This is a reading environment, not a dashboard.
Modern-minimal does not fire (this is not SaaS/B2B/dev-tool); atmospheric does
not fire (no dark/generative brief). The editorial register also earns the
newspaper masthead honestly — a course worked through level by level *is* an
issue-by-issue publication, so N6 reads as structure here, not costume.

## Macrostructure family

Pages within a family share the family's shape; they vary only in component
archetypes. This app has no marketing surface — everything is behind login.

- **App pages** (Dashboard · Level · Module): **Index-First** (#13). The page IS
  a list of links. Hairline rules between rows, no cards, no shadows. Variation
  knob: what each row carries (level + progress rule · module + state · lesson +
  completion control).
- **Content pages** (Lesson): **Long Document** (#02). Single column, serif
  prose, generous line-height, measure ~38rem. Actions live at the foot of the
  document as typographic links, not floating buttons.
- **Entry pages** (Auth · LevelSelect): Index-First in a narrow measure
  (≤26rem), masthead reduced to the wordmark, no footer. Single focused task.

## Theme

Newsprint — light paper · roman-serif display · warm accent.
Anchor hue ~55–75° (warm). The accent is printer's rust: the app's entire
content is a teacher's correction in the margin, and the palette says so.

- `--color-paper`        oklch(97% 0.008 75)   — warm newsprint
- `--color-paper-2`      oklch(94% 0.010 75)   — sunken band (table heads, tags)
- `--color-rule`         oklch(88% 0.008 70)   — decorative hairline
- `--color-rule-strong`  oklch(58% 0.014 65)   — interactive borders (≥3:1)
- `--color-muted`        oklch(48% 0.014 60)   — secondary text (≥4.5:1)
- `--color-ink-2`        oklch(36% 0.014 58)   — subheads
- `--color-ink`          oklch(20% 0.014 55)   — text
- `--color-accent`       oklch(47% 0.155 40)   — links, active, progress (≥4.5:1)
- `--color-accent-ink`   oklch(98% 0.010 60)   — text on an accent fill
- `--color-focus`        oklch(45% 0.190 45)   — focus ring

Accent budget: **≤3 % of any viewport.** It marks the next action, the active
row, the progress fill, and the review/checkpoint tag. Nothing else.

## Typography

Three families, two of them siblings. The split is semantic, not decorative:
**content is serif because it is a textbook; interface is sans because it is an
app.**

- **Display**: Newsreader, weight 700, style normal. Headings, wordmark, and
  lesson prose (400 for running text).
- **Body**: IBM Plex Sans, weight 400 / 600. Nav, buttons, labels, list rows,
  tables.
- **Outlier**: IBM Plex Mono, weight 400 / 500. **Exactly two slots** — lesson
  type tags (`GR` `VO` `RE` `WR` `RP`) and tabular figures (percentages).
- Display tracking: `-0.02em`. Small-caps labels: `0.14–0.18em`, uppercase.
- Type scale anchor: major third. Largest step is `--text-3xl` (2.75rem) —
  **app pages have no hero, so there is no display clamp.**

Italic is body-copy emphasis only. Headings are always roman.

## Spacing

4-point named scale exposed through Tailwind v4's `--spacing-*` namespace, so
`p-md` / `gap-lg` / `py-xl` resolve to the system. Pages must use named tokens,
never raw values. Page gutter is `clamp(1rem, 4vw, 1.5rem)`.

Measures: `--container-page` 52rem (app) · `--container-read` 38rem (lesson) ·
`--container-entry` 26rem (auth / onboarding).

## Motion

Motion-cut project (no animation library installed). Three primitives, no more.

- Easings: `--ease-out` `cubic-bezier(0.16, 1, 0.3, 1)`, `--ease-in`
  `cubic-bezier(0.7, 0, 0.84, 0)`, `--ease-in-out` `cubic-bezier(0.65, 0, 0.35, 1)`.
- Durations: `--dur-micro` 120ms · `--dur-short` 220ms · `--dur-long` 420ms.
- **`rule-draw`** — an accent underline grows from the left on hover/focus of a
  link row (`transform: scaleX`).
- **`mark-in`** — the completion glyph scales in when a lesson is marked
  (`transform` + `opacity`, micro duration).
- **`page-settle`** — one opacity fade on route content, 150ms. Not staggered,
  not per-section.
- Reveal pattern: **none** on scroll. Content is just there.
- Reduced-motion fallback: opacity-only, ≤150 ms; the progress rule stops
  transitioning and jumps.

Only `transform` and `opacity` animate. Focus rings never animate.

## Microinteractions stance

- **Silent success.** Marking a lesson read updates the row and the progress
  rule; no toast, no confetti.
- **Optimistic update** on the completion control, with the checkbox reflecting
  intent immediately.
- No confirmation dialogs — every action here is reversible by clicking again.
- Focus rings appear instantly, 2px, `--color-focus`, 2px offset.
- Hit targets ≥44×44px below 40rem.

## CTA voice

- **Primary** — filled rectangle in `--color-ink` with `--color-paper` text,
  `--radius-sm` (2px, print-flat), IBM Plex Sans 600, no shadow, no gradient.
  **The fill is ink, not accent**: a full-width mobile CTA in accent would spend
  ~5 % of the viewport on it and blow the accent budget. The accent arrives on
  hover. Used once per view at most (Entrar · Crear cuenta · Empezar).
- **Secondary / navigational** — typographic link (C3): accent text, 1px
  underline that thickens on hover, trailing `→`. This is the default CTA on app
  and content pages; buttons are reserved for form submission.
- Copy pattern: bare imperative verb. *Empezar*, not *Empieza ahora*.

## Per-page allowances

- App and content pages **MUST NOT** use enrichment — function carries the page.
- Entry pages: typography only.
- There is no marketing surface in this project. If one is added later, amend
  this file with a marketing family before building it.

## What pages MUST share

- The wordmark (Newsreader 700) and the masthead (N6) with its issue line.
- The accent colour and its ≤3 % placement budget.
- Newsreader + IBM Plex Sans + IBM Plex Mono, in the roles above.
- The CTA voice (flat 2px radius, no shadow, imperative copy).
- Row rhythm on index pages: hairline `--color-rule` between rows, never a card.
- The footer (Ft2, one line) on app and content pages.

## What pages MAY differ on

- Row content within the Index-First family (level rows carry a progress rule;
  lesson rows carry a completion control and a type tag).
- Whether the page shows the progress rule at all.
- Measure — app pages 52rem, lesson 38rem, entry 26rem.
- Row density. `.row` is the default (16px block padding), for rows of one or
  two elements. `.row--stack` (24px) is required when a row stacks four or more
  elements: internal rhythm is 12px, so the gap *between* rows must beat the
  gaps *inside* one or the eye can't find the boundary. Currently: LevelPage.

## Component archetypes

- **Nav: N6 Newspaper masthead.** Wordmark centred on the top row (scrolls
  away), issue line beneath carrying the reader's current position as a trail
  plus the sign-out action; the issue line is **sticky** and closes with a double
  rule. Knobs: issue line below wordmark · wordmark size xl · rule double.
  Previous nav in this project was N1a (wordmark + one action) — replaced.
- **Footer: Ft2 Inline-rule single line.** One line, hairline rule above.
  Knobs: order credit/scope · separator middot · density spaced.
- **CTA: C3 Typographic link** on app/content pages.

## Lesson type tags

Five saturated background colours (`blue` `purple` `amber` `emerald` `rose`) are
a rainbow under a single-accent system. Types are carried by a two-letter mono
tag in a hairline box, in ink — `GR` `VO` `RE` `WR` `RP` — with **the accent
reserved for `RP`** (repasos and checkpoints), because a milestone is the only
type that deserves emphasis. The full Spanish label remains as the accessible
name.

## Accessibility floor

- Body ≥4.5:1, interactive borders ≥3:1, verified against `--color-paper`.
- `:focus-visible` on every interactive element, never animated.
- `role="progressbar"` with `aria-valuenow` / `aria-valuemin` / `aria-valuemax`
  on every progress rule.
- No horizontal scroll: `overflow-x: clip` on both `html` and `body`.
- Clickable text never wraps to two lines (`white-space: nowrap` on trail links,
  buttons and CTAs).

## Exports

Drop-in formats for re-using this design system in other projects. The runtime
source is the `@theme` block in `app/src/index.css`; `app/src/tokens.css` mirrors
it as a portable file.

### tokens.css

```css
:root {
  --color-paper:       oklch(97% 0.008 75);
  --color-paper-2:     oklch(94% 0.010 75);
  --color-rule:        oklch(88% 0.008 70);
  --color-rule-strong: oklch(58% 0.014 65);
  --color-muted:       oklch(48% 0.014 60);
  --color-ink-2:       oklch(36% 0.014 58);
  --color-ink:         oklch(20% 0.014 55);
  --color-accent:      oklch(47% 0.155 40);
  --color-accent-ink:  oklch(98% 0.010 60);
  --color-focus:       oklch(45% 0.190 45);

  --font-display: "Newsreader", ui-serif, Georgia, serif;
  --font-body:    "IBM Plex Sans", ui-sans-serif, system-ui, sans-serif;
  --font-mono:    "IBM Plex Mono", ui-monospace, monospace;

  --space-3xs: 0.125rem; --space-2xs: 0.25rem; --space-xs: 0.5rem;
  --space-sm:  0.75rem;  --space-md:  1rem;    --space-lg: 1.5rem;
  --space-xl:  2.5rem;   --space-2xl: 4rem;    --space-3xl: 6rem;

  --text-2xs: 0.75rem;  --text-xs: 0.8125rem; --text-sm: 0.9375rem;
  --text-base: 1rem;    --text-md: 1.125rem;  --text-lg: 1.375rem;
  --text-xl: 1.75rem;   --text-2xl: 2.25rem;  --text-3xl: 2.75rem;

  --ease-out: cubic-bezier(0.16, 1, 0.3, 1);
  --ease-in:  cubic-bezier(0.7, 0, 0.84, 0);
  --ease-in-out: cubic-bezier(0.65, 0, 0.35, 1);
  --dur-micro: 120ms; --dur-short: 220ms; --dur-long: 420ms;

  --rule-hair: 1px;
  --radius-sm: 2px; --radius-md: 3px;
}
```

### Tailwind v4 `@theme`

```css
@theme {
  --color-paper:   oklch(97% 0.008 75);
  --color-ink:     oklch(20% 0.014 55);
  --color-accent:  oklch(47% 0.155 40);
  --font-display:  "Newsreader", ui-serif, Georgia, serif;
  --font-body:     "IBM Plex Sans", ui-sans-serif, system-ui, sans-serif;
  --font-mono:     "IBM Plex Mono", ui-monospace, monospace;
  --spacing-md:    1rem;
  --text-md:       1.125rem;
  --radius-sm:     2px;
  --ease-out:      cubic-bezier(0.16, 1, 0.3, 1);
  /* full set in app/src/index.css */
}
```

### DTCG `tokens.json`

```json
{
  "color": {
    "paper":  { "$value": "oklch(97% 0.008 75)", "$type": "color" },
    "ink":    { "$value": "oklch(20% 0.014 55)", "$type": "color" },
    "accent": { "$value": "oklch(47% 0.155 40)", "$type": "color" }
  },
  "font": {
    "display": { "$value": "Newsreader", "$type": "fontFamily" },
    "body":    { "$value": "IBM Plex Sans", "$type": "fontFamily" }
  },
  "space": {
    "md": { "$value": "1rem", "$type": "dimension" }
  }
}
```

### shadcn/ui CSS variables

```css
:root {
  --background:         97%  0.008 75;
  --foreground:         20%  0.014 55;
  --primary:            47%  0.155 40;
  --primary-foreground: 98%  0.010 60;
  --muted:              94%  0.010 75;
  --muted-foreground:   48%  0.014 60;
  --border:             88%  0.008 70;
  --input:              58%  0.014 65;
  --ring:               45%  0.190 45;
  --radius:             2px;
}
```
