# Summary for Claude Code

Build the Good Things site from this page. Source of truth: `tokens.json` in this design system.

## Stack

Plain HTML, CSS, JavaScript. No build step, no framework, no tracking, no cookies. GitHub Pages. Fonts as `.woff2` in `/fonts/`, never from Google Fonts at runtime.

## CSS custom properties

```css
:root, [data-theme="night"] {
  --ground:#221C14; --raised:#2C251B; --line:#4A4032;
  --text:#DED2BC; --muted:#A89C86; --lamp:#D9B27A;
}
@media (prefers-color-scheme: light) { :root {
  --ground:#E9E1D0; --raised:#DDD3BD; --line:#B8AC94;
  --text:#221C14; --muted:#5A4F3E; --lamp:#6B4E26;
}}
/* product areas only, never themed */
:root {
--wm-sky:#1E1C31; --wm-sand:#DED2BC; --wm-moonlight:#B2BED8; --wm-chord:#8A6FB0;
--beige-ground:#DDD3BD; --beige-face:#EFE8D6; --beige-ink:#221C14; --beige-inksoft:#4F4634;
--beige-clay:#936255; --beige-khaki:#B5A37A; --beige-sage:#809A8C; --beige-plum:#5E4458;
}
```

## Fonts (SIL OFL, self-hosted)

| File | Use |
|---|---|
| `SchibstedGrotesk-Regular.woff2` (400) | body, small, endorsement |
| `SchibstedGrotesk-Medium.woff2` (500) | display, title, heading, wordmark |
| `IBMPlexMono-Regular.woff2`, `-Medium.woff2` | values, labels |
| `Newsreader-Light.woff2` (300) | Weather Machine name only |
| `InstrumentSerif-Regular.woff2` | beige product names only |

Use `font-display: swap`. Subset to Latin plus ♭ ♯ − ° ×.

## Type (px, size / line-height, weight)

display 40/44 500 −0.015em · title 28/32 500 −0.01em · heading 20/26 500 · body 16/24 400 · small 14/20 400 · value 13/18 Plex Mono 400 tabular · label 11/16 Plex Mono 500 +0.06em caps · product-wm 32/36 Newsreader 300 · product-beige 36/36 Instrument Serif 400. Home line uses title on phone, display from 1024 px.

## Layout

Breakpoint 1024 px. Margins 24 px phone, 64 px laptop. Spacing 4 8 12 16 24 32 48 64 96. Text max 64ch. Borders 1 px. `border-radius: 0` everywhere. Buttons: 1 px `--muted` border, 9 × 14 px padding, 14 px text. Focus: `outline: 2px solid var(--lamp); outline-offset: 2px`.

## Motion

```css
* { transition: opacity 600ms ease-out, color 200ms ease-out; }
@media (prefers-reduced-motion: reduce) { * { transition: none !important; animation: none !important; } }
```
No transforms, no slide-ins.

## Logo in HTML

Inline SVG plus live text, so the wordmark uses the site font:

```html
<a class="lock" href="/"><svg viewBox="0 0 36 16" aria-hidden="true"><rect width="16" height="16" fill="currentColor"/><circle cx="28" cy="8" r="8" fill="currentColor"/></svg><span>Good Things</span></a>
```
```css
.lock { display:inline-flex; align-items:baseline; gap:.486em; font:500 22px/1 "Schibsted Grotesk"; letter-spacing:-.01em; }
.lock svg { height:.7em; width:auto; }
```

Endorsement: same markup with "by Good Things", weight 400, `font-size` = round(0.3 × product name size), min 11 px, `margin-top` = 0.75 × that size.

## Files to produce

| File | Size | Source |
|---|---|---|
| `favicon.svg` | 16 grid | `gt-favicon-16`, sand on ink; add a `prefers-color-scheme` style inside the SVG for ink on light |
| `favicon-32.png` | 32 × 32 | `gt-favicon-32-sand` on `#221C14` |
| `apple-touch-icon.png` | 180 × 180 | `gt-tile-night.svg` |
| `logo/gt-symbol-{ink,sand}.svg` | viewBox 36 × 16 | design system Logos |
| `logo/gt-horizontal-{ink,sand}.svg` | any | outline "Good Things" from SchibstedGrotesk-Medium with fontTools; symbol height = cap height, gap 0.75u |
| `logo/gt-stacked-{ink,sand}.svg` | any | same, 2 lines |
| `og-default.png`, `og-weather-machine.png` | 1200 × 630 | render the LinkPreview card with Playwright |
| `press/good-things-press-sheet.pdf` | A4 | render the PressSheet card, day theme |

## Check before shipping

- Every text pair 4.5:1 in night and day (table in Colour and type).
- Works at 375 px with no horizontal scroll.
- No placeholder text left in brackets. A missing value is removed, not invented.
- No em dashes, exclamation marks or emoji in copy.
- Product colours only inside product areas.
