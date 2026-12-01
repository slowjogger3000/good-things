# Colour and type

## Company colours

| Token | Night | Day | Reason |
|---|---|---|---|
| ground | `#221C14` | `#E9E1D0` | The shared dark pair value. Day is a lighter sand. |
| raised | `#2C251B` | `#DDD3BD` | Bands, cards, footer. Day is Office beige ground. |
| line | `#4A4032` | `#B8AC94` | 1 px rules. Decoration only. |
| text | `#DED2BC` | `#221C14` | The shared pair. |
| muted | `#A89C86` | `#5A4F3E` | Captions, dates, nav, button borders. |
| lamp | `#D9B27A` | `#6B4E26` | A lamp left on: current page, focus, pointed-at link. |

## Contrast

| Pair | Night | Day |
|---|---|---|
| text on ground | 11.3:1 | 13.0:1 |
| text on raised | 10.1:1 | 11.4:1 |
| muted on ground | 6.2:1 | 6.2:1 |
| muted on raised | 5.6:1 | 5.4:1 |
| lamp on ground | 8.5:1 | 5.9:1 |
| lamp on raised | 7.6:1 | 5.2:1 |
| line on ground | 1.7:1 | 1.7:1 (decoration, never text) |
| wm-sand on wm-sky | 11.1:1 | same |
| wm-moonlight on wm-sky | 8.9:1 | same |
| beige-ink on beige-ground | 11.4:1 | same |
| beige-inksoft on beige-ground | 6.3:1 | same |

Button borders use `muted` (6.2:1), so every control edge passes 3:1. Focus ring: 2 px `lamp`, 2 px offset.

## Product colours

`wm-*` and `beige-*` tokens are listed so pages can use them, but only inside that product's area: its card picture, its page hero, its link preview half. They do not change with the company theme.

## Type

| Style | Face | Size / line | Weight | Use |
|---|---|---|---|---|
| display | Schibsted Grotesk | 40 / 44 | 500, −0.015em | Home line, laptop |
| title | Schibsted Grotesk | 28 / 32 | 500, −0.01em | Page titles, home line on phone |
| heading | Schibsted Grotesk | 20 / 26 | 500 | Sections |
| body | Schibsted Grotesk | 16 / 24 | 400 | Text, max 64 characters a line |
| small | Schibsted Grotesk | 14 / 20 | 400 | Nav, buttons, footer |
| value | IBM Plex Mono | 13 / 18 | 400, tabular | Dates, versions, real values |
| label | IBM Plex Mono | 11 / 16 | 500, +0.06em, caps | Section labels, in `muted` |
| product-wm | Newsreader | 32 / 36 | 300 | Weather Machine's name |
| product-beige | Instrument Serif | 36 / 36 | 400 | Beige product names |

All 4 faces are SIL OFL and are hosted on the site.

## Space, lines, corners

Spacing steps: 4, 8, 12, 16, 24, 32, 48, 64, 96 px. Page margin 24 px on phone, 64 px on laptop. Lines 1 px. Corners 0, everywhere on company surfaces.
