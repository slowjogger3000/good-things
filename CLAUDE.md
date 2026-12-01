# Good Things homepage

The website for Good Things, a small music software company in Bergen, Norway, run by Eirik Moberg. Called Skisse until November 2026.

Read `HANDOVER.md` first. It says what exists, what to build next and what is still open.

## Stack

- Plain HTML, CSS and JavaScript. No build step, no framework, no package.json in `site/`.
- GitHub Pages, published from `site/`.
- Fonts as `.woff2` in `site/fonts/`. Never load anything from another host at runtime.
- No tracking, no cookies, no analytics, no newsletter popup.

## Layout of this repo

| Path | Holds |
|---|---|
| `site/` | The site itself. Everything in here is published. |
| `site/css/site.css` | The only stylesheet. Tokens are CSS custom properties at the top. |
| `design/system/` | The Good Things design system: tokens, rules, and the cards to render. Source of truth. |
| `design/reference/` | Design pages that are not published: Syre template, states, missing values. |
| `design/logos/` | Source SVGs for the PNG icons. |

## Design rules that must hold

- Night is the default: sand `#DED2BC` on ink `#221C14`. Day follows `prefers-color-scheme: light`. No pure white or black.
- Tokens come from `design/system/tokens.json`. Do not add colours, sizes or spacing steps. Spacing: 4, 8, 12, 16, 24, 32, 48, 64, 96 px.
- Schibsted Grotesk for the company. Newsreader only for Weather Machine's name. Instrument Serif only for Office beige product names. IBM Plex Mono for values and labels.
- `--lamp` is the only accent: current page, focus ring, the link under the pointer. Never for decoration, headings or fills.
- Product colours (`--wm-*`, `--beige-*`) only inside that product's own area: its card picture, its page hero, its link preview half. Never in the nav, footer or body buttons. 1 product palette per surface.
- Inside a product hero, hover and focus use the product's text colour, not lamp.
- `border-radius: 0` everywhere. The circle in the symbol is the only round shape. List bullets are square.
- Endorsement: "by Good Things" under every product name, symbol first, size = round(0.3 × name size), never under 11 px, gap above = 0.75 × that size. See `design/system/logo.md`.
- Motion: opacity fades over 600 ms ease-out, colour over 200 ms. Nothing slides, bounces or scales. No motion under `prefers-reduced-motion`.
- Breakpoint 1024 px. Phone first from 375 px. Margins 24 px on phone, 64 px on laptop. Content column 1152 px, centred.
- Text contrast at least 4.5:1 in both themes.
- No waveforms, knobs, faders, headphones, EQ bars, lone notes, smileys, hearts, stars or sparkles. No stock images. No device mock-ups.

## Content rules

- Real screenshots, real values with units, real sound only. Never invent a number, a quote, a date or a privacy claim.
- A slot in brackets, like `[date]`, means Eirik has not supplied it. Ask him. If it stays unknown, remove the slot and its container. Nothing with brackets ships.
- Copy is warm, direct and specific, written by 1 person to 1 person. Short paragraphs, 1 to 3 sentences. Digits for numbers. Units on every value.
- No em dashes, no exclamation marks, no emoji, no hype words.
- A product name as a heading or logo uses the product's face. In running text it stays in the company sans.

## Check before every commit

```sh
grep -rn "\[" site --include="*.html"      # slots still open (must be empty before launch)
grep -rn 'href="#' site --include="*.html" # links without a real address
grep -rnE "—|!</|googleapis|gstatic" site  # em dashes, exclamation marks, outside hosts
```

Also: no horizontal scroll at 375 px, and every page looks right in both colour schemes.
