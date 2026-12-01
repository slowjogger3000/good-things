# Good Things lockups. Geometry: design/system/logo.md
#   u = symbol height = cap height of Schibsted Grotesk Medium. Symbol 2.25u wide.
#   Horizontal: symbol, gap 0.75u to the ink of G, symbol bottom on the baseline.
#   Stacked: symbol, gap 0.75u down to the cap height of "Good", "Things" 1em below,
#   ink of symbol, G and T on 1 left edge. Letter-spacing -0.01em. Kerning from the font.
import uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen

FONT = "SchibstedGrotesk-Medium-full.ttf"
OUT = "/Users/eirikmoberg/Developer/Good Things homepage/site/logo"
U = 16                      # symbol height in viewBox units, as in gt-symbol-*.svg
COLOURS = {"ink": "#221C14", "sand": "#DED2BC"}

tt = TTFont(FONT); gs = tt.getGlyphSet(); order = tt.getGlyphOrder()
upm = tt["head"].unitsPerEm; cap = tt["OS/2"].sCapHeight
s = U / cap                 # font units -> viewBox units
track = -0.01 * upm
blob = hb.Blob.from_file_path(FONT); hbfont = hb.Font(hb.Face(blob))

def shape(text):
    buf = hb.Buffer(); buf.add_str(text); buf.guess_segment_properties()
    hb.shape(hbfont, buf, {"kern": True, "liga": True})
    x, out = 0, []
    for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
        out.append((order[info.codepoint], x + pos.x_offset)); x += pos.x_advance + track
    return out

def ink(glyphs):
    b = BoundsPen(gs)
    for name, x in glyphs:
        gs[name].draw(TransformPen(b, (1, 0, 0, 1, x, 0)))
    return b.bounds         # xMin, yMin, xMax, yMax in font units, y up

def path(glyphs, dx, baseline):
    # place font-unit glyphs so their ink-left is at dx and baseline at y=baseline (y down)
    p = SVGPathPen(gs, ntos=lambda v: f"{round(v, 2):g}")
    x0 = ink(glyphs)[0]
    for name, x in glyphs:
        gs[name].draw(TransformPen(p, (s, 0, 0, -s, dx + (x - x0) * s, baseline)))
    return p.getCommands()

def symbol(x, y):
    return (f'<rect x="{x:g}" y="{y:g}" width="{U}" height="{U}"/>'
            f'<circle cx="{x + 1.75*U:g}" cy="{y + U/2:g}" r="{U/2:g}"/>')

def svg(w, h, body, fill):
    w, h = round(w, 2), round(h, 2)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:g} {h:g}" '
            f'width="{round(w*2, 2):g}" height="{round(h*2, 2):g}"><title>Good Things</title>'
            f'<g fill="{fill}">{body}</g></svg>\n')

# Horizontal
word = shape("Good Things"); b = ink(word)
x_word = 2.25*U + 0.75*U
top = min(0, U - b[3]*s)                    # G overshoots the cap height a little
bottom = U - b[1]*s                          # descender of g
body_h = symbol(0, -top) + f'<path d="{path(word, x_word, U - top)}"/>'
w_h = x_word + (b[2] - b[0]) * s
h_h = bottom - top

# Stacked
good, things = shape("Good"), shape("Things")
bg, bt = ink(good), ink(things)
base1 = U + 0.75*U + cap*s                   # cap top of "Good" 0.75u under the symbol
base2 = base1 + upm*s                        # line-height 1em, as in the Logo card
top_s = min(0, base1 - bg[3]*s)
body_s = (symbol(0, -top_s) + f'<path d="{path(good, 0, base1 - top_s)}"/>'
          + f'<path d="{path(things, 0, base2 - top_s)}"/>')
w_s = max(2.25*U, (bg[2]-bg[0])*s, (bt[2]-bt[0])*s)
h_s = base2 - bt[1]*s - top_s

for name, fill in COLOURS.items():
    open(f"{OUT}/gt-horizontal-{name}.svg", "w").write(svg(w_h, h_h, body_h, fill))
    open(f"{OUT}/gt-stacked-{name}.svg", "w").write(svg(w_s, h_s, body_s, fill))
print("horizontal", round(w_h,2), round(h_h,2), "overshoot", round(-top,2))
print("stacked", round(w_s,2), round(h_s,2))
print("glyphs", [g for g,_ in word])
