# Logo

## Symbol

A square and a circle of the same height on 1 baseline. The square stands for the beige studio tools, the circle for the night products.

- Unit u = symbol height. Square u × u. Circle diameter u. Gap between them u/4. Total width 2.25u.
- Master file: `gt-symbol-ink.svg`, `gt-symbol-sand.svg`, viewBox 36 × 16.
- 1 colour only: `text` on `ground`. Ink `#221C14` on light, sand `#DED2BC` on dark.

## Small sizes

Snap to whole pixels. These are drawn files, not scaled masters.

| Size | Square | Gap | Circle | File |
|---|---|---|---|---|
| 16 px | 7 × 7 at y 4 | 2 | r 3.5 | `gt-favicon-16-*.svg` |
| 24 px | 10 × 10 at y 7 | 3 | r 5 | drawn in the Logo card |
| 32 px | 14 × 14 at y 9 | 4 | r 7 | `gt-favicon-32-*.svg` |
| 180 px tile | 32 × 32 | 8 | r 16 | `gt-tile-night.svg` (apple-touch-icon) |

## Wordmark

"Good Things", Schibsted Grotesk Medium 500, letter-spacing −0.01em. 2 words, capital G and T, never all caps or all lowercase.

## Lockups

- **Horizontal.** Symbol, gap 3u/4, wordmark. The bottom of the symbol sits on the word's baseline. The word's cap height equals u. In CSS: symbol height 0.7em of the word's size.
- **Stacked.** Symbol on top, gap 3u/4, then "Good / Things" on 2 lines, all starting at the same left edge.
- **Symbol alone.** Favicon, app tiles, social avatars, the corner of a press sheet.
- Clear space: u on every side. Smallest horizontal lockup: word at 14 px.

## The endorsement line

1 rule for every product:

- Text "by Good Things", Schibsted Grotesk 400.
- Size: 30% of the product name's font size, rounded, never under 11 px.
- The symbol comes first, 0.7em high, on the same baseline.
- Gap above: 3/4 of the line's size, measured from the last part of the product logo (the name, or the 4-colour bar on beige products).
- Starts at the left edge of the product name.
- Colour: on the product's own ground, its second-level text colour (Weather Machine `wm-moonlight`, Office beige `beige-inksoft`). On a company surface, `muted`.

Examples: Weather Machine at 56 px gets a 17 px line, 13 px gap. Syre at 72 px gets 22 px, 16 px gap below the colour bar.
