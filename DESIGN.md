# Design

## World

Warm paper and ink, one terracotta accent. Editorial and quiet so the screenshots (each with its own brand color) carry the color. Light by default (daytime laptop reading), automatic dark mode via `color-scheme: light dark` and `light-dark()`.

## Tokens (css/styles.css :root)

- Paper `oklch(97.6% 0.008 85)` / dark `oklch(17.5% 0.012 260)`
- Ink `oklch(21% 0.02 260)` / dark `oklch(93% 0.01 85)`
- Muted `oklch(46% 0.018 260)` / dark `oklch(72% 0.014 85)`
- Line `oklch(88% 0.012 85)` / dark `oklch(30% 0.014 260)`
- Accent (terracotta) `oklch(52% 0.15 42)` / dark `oklch(74% 0.13 50)`
- Status: live green, wip amber, prototype = accent, academic = muted.

## Type

- Display: Bricolage Grotesque 700, tight tracking (-0.035em hero, -0.03em section titles).
- Body: Geist 400/500, 1.0625rem / 1.6.
- Mono: Geist Mono, only for data-like labels (stack tags, status, facts labels, language switch).

## Components

- Project: title + kind + status → gallery (1 big + 2 small screenshots, open in `<dialog closedby="any">`) → description + highlights → stack tags.
- Minor project: one paragraph + stack.
- Buttons: pill, solid accent or ink outline.
- Contact block inverted (ink background).

## Motion

One authored moment: hero screenshots rise on load (exponential ease-out). Language change uses a View Transition when available. Everything respects `prefers-reduced-motion`.

## Bans kept

No eyebrow/kicker labels above headings, no gradient text, no same-size icon cards, no emoji as icons.
