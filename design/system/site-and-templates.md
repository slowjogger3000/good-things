# Site and templates

Phone first from 375 px, laptop from 1024 px. Plain HTML, CSS and JavaScript, no build step, no tracking, fonts on the site, GitHub Pages. (Assumed from the Weather Machine web player. Domain and contact address still open.)

## Pages

| Path | Holds |
|---|---|
| `/` | The 1 line, the product cards, the latest 3 news items |
| `/weather-machine/` | Product page |
| `/weather-machine/support/`, `/weather-machine/privacy/` | Per-product pages the stores link to |
| `/news/` | Dated list, newest first. 1 to 3 sentences each. |
| `/about/` | Who, where, contact, link to Eirik Moberg, press kit |
| `/press/` | Logo files, screenshots, the press sheet as PDF |

Nav: News, About. The logo links home. The current page is in `lamp`.

## Home

1 line in title (phone) or display (laptop): "Small music software from Bergen, Norway." Then 1 card per released product. Then news. Nothing else.

## Product page template

1. Hero on the product's own ground: a real live value if the product has one, the name in its own face, "by Good Things", 1 line, buttons, platforms, a real screenshot.
2. 4 facts with labels. 1 to 2 sentences each, true and specific.
3. 1 sound to play, real audio, with its length.
4. Support, privacy, version history.

Tried with Weather Machine (night) and Syre (beige). Syre's page waits until Syre ships.

## About

Who and where, what the 2 kinds of tools are, contact, the link to Eirik Moberg's own site, the press kit.

## Link preview, 1200 × 630

- Ground `#221C14`, 64 px margin.
- Top left: horizontal lockup, word at 36 px (28 px on product images).
- Default image: the home line in 56 / 60 Schibsted Grotesk 500 on the left, the symbol at 360 px wide on `raised` on the right.
- Product image: name in the product face at 76 px, the 1 line, platforms in mono; the right half in the product's ground with a real screenshot.
- Files: `og-default.png`, `og-<product>.png`.

## Press sheet, A4

Printed in the day theme. Header with the lockup and the date. Company facts in 2 columns. 1 block per released product with platforms, price, release date and a screenshot. Logo use and name spelling. Footer with domain.
