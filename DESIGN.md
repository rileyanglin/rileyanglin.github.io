# DESIGN.md — rileyanglin.github.io

The site's own design system, for anyone (or any AI agent) editing it. Match it; don't redesign.

## Feel

An engineer's workshop notebook: warm paper, dark ink, one sharp lime accent, monospace labels. Calm, honest and factual. Real photos only; simulations and concepts are labelled.

## Colour tokens (`style.css` `:root`)

| Token | Value | Use |
|---|---|---|
| `--paper` | `#f4f3ed` | Page background |
| `--white` | `#fffef9` | Cards, raised surfaces |
| `--ink` | `#20231f` | Text |
| `--muted` | `#65685e` | Secondary text, labels |
| `--line` | `#d7d8cf` | Borders, dividers |
| `--dark` | `#161c18` | Hero and dark bands, `theme-color` |
| `--accent` | `#d1f575` | Primary buttons and highlights only; never body text on paper |

## Type

- Body: system UI stack, 16px / 1.65.
- Headings: heavy (720–760), tight negative letter-spacing, `clamp()` sizes; `text-wrap: balance`.
- Labels and kickers: `--mono`, 10–11px, uppercase, wide tracking, `--muted`.
- Numbers that change or compare (prices, dates, facts): `font-variant-numeric: tabular-nums`.
- Paragraphs: `text-wrap: pretty`.

## Layout

- Content width: `.shell` = `min(1240px, 100% - 96px)` (`100% - 48px` on mobile).
- Project pages: numbered `.section-label` (`01 / PURPOSE`) beside the content.
- Small radii (3–8px) on images and controls; pills are fully rounded.

## Components

- `.status` chips: Completed / Ongoing / Built / Concept. Every project carries one.
- `.facts` definition lists for key numbers; `.process` ordered lists for build steps.
- Before/after pairs, photo grids with `figcaption` (bold lead-in, then detail).
- Lightbox for zoomable photos (`a.zoom`).

## Motion

- Small hover lifts (2–6px) and image zoom (≤1.025).
- Sections fade up 14px as they scroll in; the Civic price counts up once.
- Everything respects `prefers-reduced-motion` and works without JavaScript.

## Content rules

- First person, plain language, no hype. Distinguish finished, ongoing and concept work.
- AI wording (approved): "I lead the project requirements, system design, hardware integration, real-world testing and iterative development. I use AI-assisted development tools for software implementation, debugging and documentation."
- Rev86 is a potential commercial product: describe what it does, not how the grading works internally.
- Privacy: no plates, VINs, house numbers or metadata; contact is GitHub only.
- Shared head/nav/footer come from `tools/layout.py`; edit there, then run it.
