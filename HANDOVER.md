# Handover: Good Things homepage

Written 1 December 2026. The design is done and approved at the home page level. This repo holds a working scaffold of every page. Your job is to finish it and get it onto GitHub Pages.

## Where the design lives

- Canvas with every page at 375, 1024 and 1440 px, night and day: https://claude.ai/code/artifact/4d28128b-d223-479e-ada1-228de0b4a408
- Design system (direction C, Pair): https://claude.ai/artifact/RX4rmBMQrKKDDzpmAxZM8p
- A copy of the design system's rules and tokens is in `design/system/`. Start with `claude-code-summary.md`, then `tokens.json`.

The HTML in `site/` is the same markup as the canvas, with the same class names. Treat it as the design. Open `site/index.html` in a browser to see it.

## What is already here

| File | State |
|---|---|
| `site/index.html` | Home. Done except slots. |
| `site/weather-machine/index.html` | Product page. Done except slots and store links. |
| `site/weather-machine/support/index.html` | Done except slots. |
| `site/weather-machine/privacy/index.html` | Layout done. All app text is open slots. |
| `site/news/index.html`, `site/about/index.html`, `site/press/index.html` | Done except slots and missing files. |
| `site/404.html` | Done. Uses absolute paths, see task 9. |
| `site/css/site.css` | Done. Tokens, both themes, both breakpoints. |
| `site/favicon.svg`, `site/logo/gt-symbol-{ink,sand}.svg` | Done. |
| `design/reference/syre.html` | The product template on Office beige. Not published until Syre ships. |
| `design/reference/states.html` | Rest, pointer and focus for every control. |
| `design/reference/missing-values.html` | The product page with values removed. |

Checked on 1 December, with the real fonts in place: no horizontal scroll on any page at 375, 1024 or 1440 px.

## Tasks, in order

1. **Fonts. Done 1 December.** None of the 4 families has ♭ or ♯; see `site/fonts/README.md`. Put the 6 `.woff2` files listed in `site/fonts/README.md` into `site/fonts/`. All SIL OFL. Subset to Latin plus ♭ ♯ − ° ×. The `@font-face` rules are already in `site.css`. Then look at every page again at 375 px.
2. **Icons. Done 1 December.** Render `site/favicon-32.png` (32 × 32, `design/logos/gt-favicon-32-sand.svg` on `#221C14`) and `site/apple-touch-icon.png` (180 × 180, `design/logos/gt-tile-night.svg`). Add the `<link>` tags to every page.
3. **Logo lockups. Done 1 December.** Rebuild with `design/logos/build-lockups.py`. The `.lock` gap in `site.css` and the cards is now `.486em` (0.75u, was `.34em`); the design system artifact still says `.34em`. Outline "Good Things" from SchibstedGrotesk-Medium with fontTools and write `site/logo/gt-horizontal-{ink,sand}.svg` and `site/logo/gt-stacked-{ink,sand}.svg`. Geometry is in `design/system/logo.md`: symbol height = cap height, gap 0.75u. The Press page already links to these 4 files.
4. **Sound. Done 1 December, approved by Eirik.** `site/audio/weather-machine-winternight-bergen.mp3`: the first 4 min of Værstasjon `renders/demos/demo-weather-night.mp3`, 2 s fade in, 6 s fade out, 160 kbps. Label "Winternight @ Bergen, Norway", chosen by Eirik. Wire the play button on the product page to real audio with a few lines of JavaScript in `site/js/site.js`. The playing state is not designed yet. Use this: the same 44 px square button, a pause icon of 2 square-ended bars in place of the triangle, `aria-label` switching between Play and Pause, elapsed time in the `.value` style where the length is. No waveform, no progress animation. Show it to Eirik before calling it done.
5. **Link previews.** Render `site/og-default.png` and `site/og-weather-machine.png` at 1200 × 630 from `design/system/cards/LinkPreview.html` with Playwright. That card expects the CSS variables from `site.css`, so define them in the page you render. Add `og:` and `twitter:` meta tags. `og:image` needs an absolute URL, so this waits for the domain. The Weather Machine image waits for a real screenshot.
6. **Press sheet.** Render `site/press/good-things-press-sheet.pdf`, A4, day theme, from `design/system/cards/PressSheet.html`. Waits for the domain, the price, the release date and a screenshot.
7. **Content.** Fill the slots Eirik supplies (list below). Remove every slot he does not, together with its container, the way `design/reference/missing-values.html` shows. Never fill one yourself.
8. **Syre.** Leave it in `design/reference/`. When Syre ships, move it to `site/syre/index.html`, add a card on the home page and its support and privacy pages.
9. **Deploy. Started 1 December.** Repo: `slowjogger3000/good-things`, public since 1 December. First address: `slowjogger3000.github.io/good-things/`; a professional domain comes later. `404.html` now uses relative paths under `<base href="/good-things/">`: change that 1 line to `/` and add `CNAME` when the domain moves. `.github/workflows/pages.yml` publishes `site/`, publishes on every push to `main` and by hand, and stops if any slot is open. Pages is on with GitHub Actions as the source. The site went live 1 December at `slowjogger3000.github.io/good-things/`. Original task: Publish `site/` with GitHub Pages (a Pages workflow that uploads `site/`, or move the contents to the branch root). `site/.nojekyll` is there. `404.html` uses absolute paths (`/css/site.css`, `/news/`), which is right for a custom domain or a user site. If the site first lives at `user.github.io/repo/`, prefix those paths. Add `CNAME` when the domain is known.
10. **Final check.** Run the 3 greps in `CLAUDE.md`. Check contrast, 375 px, both themes, keyboard focus on every link and button, and `prefers-reduced-motion`.

## What Eirik still has to supply

| Thing | Used in |
|---|---|
| Domain (for now `slowjogger3000.github.io/good-things/`, a professional one later) | og tags, press sheet, CNAME |
| Contact address, 1 for everything | About, Support, Privacy, Press |
| Web player URL | "Listen on the web" on home and product page (`href="#listen"`) |
| App Store URL | "App Store" on home and product page (`href="#app-store"`) |
| URL of his own site, Eirik Moberg | About (`href="#eirik-moberg"`) |
| Where Version history goes: own page, News, or the App Store listing | Product page, Support (`href="#version-history"`) |
| Screenshots: iPhone at night, Apple TV, web, Mac | Home card, hero, Press, link preview, press sheet |
| The 4 facts: Weather, Light, Sky, Calendar, 1 to 2 true sentences each | Product page |
| A live value for the hero, if the site can read one | Product page |
| Privacy text: what the app collects, location, the weather service | Privacy |
| Support questions and answers | Support |
| News: dates, the Weather Machine version and what changed, a third item | Home, News |
| Price and release date | Press sheet |

Copy that was written during design and that Eirik has not confirmed yet: the Support page, the "This website" paragraph on Privacy, the Press page and the 404 page. The About text comes from the design system and is approved.

## Rules and components added during design

These are not in the design system yet. Eirik is adding them there. Until then, this list is the reference.

Rules:

1. Inside a product hero, hover and focus use the product's own text colour (`--wm-sand`, `--beige-ink`). Lamp fails on beige at about 1.4:1.
2. Text links in running copy have a 1 px underline with 3 px offset (`a.text`). Nav, footer and buttons have none.
3. A product name in running text is set in the company sans. The product face is for the name as a heading or logo.
4. Support and privacy pages show the product name in its own face as a link back, with the page title under it (`.pg-head`).
5. List bullets are square.
6. The footer sits at the bottom of the window on short pages.
7. Content column is 1152 px, centred, so text is 1024 px wide at 1440.
8. Nav, footer and link rows have a 44 px touch area. Buttons are 40 px tall as specified (9 × 14 px padding). Open question for Eirik: 11 × 14 on phone.
9. Weather Machine's name in the hero: 40 px on phone, 48 from 1024, 56 from 1440. Endorsement 12, 14 and 17 px.
10. 64 px above the home line on phone. 24 px between nav links.
11. The 1 line on a product card is body, 16 / 24. `tokens.json` says small for card text. Open question for Eirik.

Components:

- `.slot`: dashed 1 px box with bracketed mono text. Design-time only. It must not exist on the live site.
- `.play` and `.sound`: the 44 px square play button and its row.
- `.files`: download rows with the type in mono on the right.
- `.tile`: the symbol on fixed ink and sand grounds, the same in both themes.
- Facts heading: "What shapes it" for Weather Machine, "What it is" for Syre.

## Things that are easy to get wrong

- The home card has its 2 buttons twice in the markup: inside the card for laptop, under it for phone. CSS shows 1 set. Keep both in sync, or replace with 1 set and a layout that moves it.
- `design/reference/reference.css` forces hover and focus for the states page. Never link it from `site/`.
- The cards in `design/system/cards/` load fonts from Google Fonts because they are design previews. Swap in the local fonts before rendering the PNGs and the PDF.
