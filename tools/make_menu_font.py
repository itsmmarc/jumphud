# Makes resource/scheme/fonts/jh_menu_glyphs.ttf ("JH Menu Glyphs"): the settings menu's symbols, drawn to match the
# jumphud-svelte mockup's thin ✓, ✕, ▼ and ▶. They're on Marlett's letters for the same symbols (a, r, 6, 4), so a font
# can switch between the two. A font, not images, because a CvarToggleCheckButton can only draw its tick as text.
# Usage, from the HUD root: python tools/make_menu_font.py
#
# The cell is 1 em tall (ascent 806 + descent 194, so at 1080p's 31 px checkbox the baseline is on a whole pixel and the
# box's edges are crisp; 800 + 200 put them 0.2 px off), so a scheme font's tall is its em size, and each glyph's ink is
# centred in its 1 em wide cell around y = 300, the middle of the cell.
import math
import sys
from pathlib import Path

from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen

HUD = Path(__file__).resolve().parent.parent
OUT = HUD / "resource/scheme/fonts/jh_menu_glyphs.ttf"
STROKE = 90  # the mockup's ✓ and ✕ are thin
ASCENT, DESCENT = 806, 194


def bar(pen, x1, y1, x2, y2, width=STROKE):
    """A straight stroke from (x1, y1) to (x2, y2), as a rectangle drawn clockwise."""
    length = math.hypot(x2 - x1, y2 - y1)
    nx, ny = -(y2 - y1) / length * width / 2, (x2 - x1) / length * width / 2
    points = [(x1 + nx, y1 + ny), (x2 + nx, y2 + ny), (x2 - nx, y2 - ny), (x1 - nx, y1 - ny)]
    if (points[1][0] - points[0][0]) * (points[2][1] - points[0][1]) - (points[1][1] - points[0][1]) * (points[2][0] - points[0][0]) > 0:
        points.reverse()  # TrueType outlines are clockwise
    pen.moveTo(tuple(round(v) for v in points[0]))
    for p in points[1:]:
        pen.lineTo(tuple(round(v) for v in p))
    pen.closePath()


def polygon(pen, points):
    area = sum(x1 * y2 - x2 * y1 for (x1, y1), (x2, y2) in zip(points, points[1:] + points[:1]))
    if area > 0:
        points = points[::-1]
    pen.moveTo(points[0])
    for p in points[1:]:
        pen.lineTo(p)
    pen.closePath()


def tick(pen):
    # the elbow is shared, so the two strokes overlap there and join cleanly
    bar(pen, 170, 330, 405, 95)
    bar(pen, 370, 95, 835, 560)


def cross(pen):
    # the mockup's close cross is bold (font-bold ✕), so its strokes are thicker than the tick's
    bar(pen, 230, 30, 770, 570, 120)
    bar(pen, 230, 570, 770, 30, 120)


# The mockup's ▼ and ▶ are nearly equilateral: 0.6 em across and 0.52 em along the point
def down(pen):
    polygon(pen, [(200, 560), (800, 560), (500, 40)])


def right(pen):
    polygon(pen, [(240, 0), (240, 600), (760, 300)])


# Checkbox layers. Checkboxes are drawn from these, so a CvarToggleCheckButton (which can only colour text by its cvar)
# looks the same as a logged checkbox: rounded corners and thin lines, which TF2's border lines (1.5 px at 1080p) can't
# draw. The box fills the cell of a 14-tall font (Menu_Check: 1 unit is 1000 / 14); the glow rings are in the cell of a
# 22-tall font (Menu_Check_Glow), around a 14-unit box in its middle.
BOX_RADIUS = 1.5  # units, like the mockup's checkbox
RING = 1 / 2.25   # units: 1 px at 1080p, like the mockup's 1 px outline


def rounded_rect(x0, y0, x1, y1, r, steps=8):
    """The corners of a rounded rectangle, anticlockwise from the bottom right corner's arc."""
    points = []
    for cx, cy, start in ((x1 - r, y0 + r, -90), (x1 - r, y1 - r, 0), (x0 + r, y1 - r, 90), (x0 + r, y0 + r, 180)):
        for i in range(steps + 1):
            a = math.radians(start + 90 * i / steps)
            points.append((round(cx + r * math.cos(a)), round(cy + r * math.sin(a))))
    return points


def contour(pen, points, clockwise):
    area = sum(x1 * y2 - x2 * y1 for (x1, y1), (x2, y2) in zip(points, points[1:] + points[:1]))
    if (area < 0) != clockwise:
        points = points[::-1]
    pen.moveTo(points[0])
    for p in points[1:]:
        pen.lineTo(p)
    pen.closePath()


def box_cell(units, box=14):
    """The `box`-unit box in a cell `units` tall, in font units: (x0, y0, x1, y1, one unit)."""
    u = 1000 / units
    m = (units - box) / 2 * u
    return m, -DESCENT + m, 1000 - m, ASCENT - m, u


def check_fill(pen, box=14):
    # half a ring inside the box, so its anti-aliased edge is under the ring and none of its colour shows outside it
    x0, y0, x1, y1, u = box_cell(14, box)
    t = RING / 2 * u
    contour(pen, rounded_rect(x0 + t, y0 + t, x1 - t, y1 - t, (BOX_RADIUS - RING / 2) * u), True)


def check_ring(pen, box=14):
    x0, y0, x1, y1, u = box_cell(14, box)
    t = RING * u
    contour(pen, rounded_rect(x0, y0, x1, y1, BOX_RADIUS * u), True)
    contour(pen, rounded_rect(x0 + t, y0 + t, x1 - t, y1 - t, (BOX_RADIUS - RING) * u), False)


def check_shadow(pen):
    # the mockup's --sunken (inset 0 1 3 black 60%) is darkest along the top: a 1.5-unit band inside the ring, with the
    # top corners rounded
    x0, y0, x1, y1, u = box_cell(14)
    t, r = RING * u, (BOX_RADIUS - RING) * u
    top = y1 - t
    arc = [p for p in rounded_rect(x0 + t, y0 + t, x1 - t, top, r) if p[1] > top - r - 1]
    contour(pen, arc + [(round(x0 + t), round(top - 1.5 * u)), (round(x1 - t), round(top - 1.5 * u))], True)


def lit_band(n):
    """The ticked box's face is the full box ("b") in the middle colour with 4 bands over it ("j" top to "m" bottom),
    a step each of the mockup's --lit gradient. Each overlaps the next a little, so no seam shows between them."""
    def draw(pen):
        x0, y0, x1, y1, u = box_cell(14)
        t = RING / 2 * u  # inside the ring, like check_fill
        x0, y0, x1, y1 = x0 + t, y0 + t, x1 - t, y1 - t
        r, step, overlap = (BOX_RADIUS - RING / 2) * u, (y1 - y0) / 4, 15
        top, bottom = y1 - n * step, y1 - (n + 1) * step
        pts = rounded_rect(x0, y0, x1, y1, r)
        if n == 0:  # the top corners
            contour(pen, [p for p in pts if p[1] > y1 - r - 1] + [(round(x0), round(bottom - overlap)),
                                                                  (round(x1), round(bottom - overlap))], True)
        elif n == 3:  # the bottom corners
            contour(pen, [p for p in pts if p[1] < y0 + r + 1] + [(round(x1), round(top)), (round(x0), round(top))],
                    True)
        else:
            contour(pen, [(round(x0), round(top)), (round(x1), round(top)), (round(x1), round(bottom - overlap)),
                          (round(x0), round(bottom - overlap))], True)
    return draw


def glow_ring(k):
    def draw(pen):
        x0, y0, x1, y1, u = box_cell(22)
        contour(pen, rounded_rect(x0 - k * u, y0 - k * u, x1 + k * u, y1 + k * u, (BOX_RADIUS + k) * u), True)
        contour(pen, rounded_rect(x0, y0, x1, y1, BOX_RADIUS * u), False)
    return draw


def restart(pen):
    """A clockwise circular arrow (the mockup's RestartIcon.svelte, in its 12-unit box): a 300 degree arc with a gap at
    the top, from 60 degrees round to 120, and an arrowhead there pointing on clockwise. Menu_Restart is 12 tall, so
    one unit is 1000 / 12."""
    u = 1000 / 12
    cx, cy, r, half = 500, 306, 3.3 * u, 0.55 * u
    start, sweep, steps = 60, 300, 40
    angles = [math.radians(start - sweep * i / steps) for i in range(steps + 1)]
    outer = [(round(cx + (r + half) * math.cos(a)), round(cy + (r + half) * math.sin(a))) for a in angles]
    inner = [(round(cx + (r - half) * math.cos(a)), round(cy + (r - half) * math.sin(a))) for a in angles]
    contour(pen, outer + inner[::-1], True)
    a = angles[-1]
    px, py = cx + r * math.cos(a), cy + r * math.sin(a)
    dx, dy = math.sin(a), -math.cos(a)        # clockwise along the circle
    nx, ny = math.cos(a), math.sin(a)         # outwards
    h, w = 1.6 * u, 1.5 * u
    contour(pen, [(round(px + dx * h), round(py + dy * h)), (round(px + nx * w), round(py + ny * w)),
                  (round(px - nx * w), round(py - ny * w))], True)


def empty(pen):
    pass


# MarlettSmall's check box: a "smallcheckimage" CheckButton draws "g" (CheckButton.BgColor), "e" (.Border1) and "f"
# (.Border2) 1 px below its text and, when ticked, "b" (.Check) 2 px below (vgui CheckImage::Paint), in raw pixels. Each is
# raised by that much at 1080p, so the box lines up with text in Menu_Check there and is a third of a pixel off at 720p
# and 1440p.
PX_1080 = 1000 / 14 * 480 / 1080  # 1 px at 1080p, in font units of the 14-tall MarlettSmall
# The box is 11 units, from 1.5 units left of its cell to 9.5 in (SMALL_DX moves it 3 units left of the cell's middle).
# A CheckButton draws its box image 6 raw px in from its left edge (CHECK_INSET), and textinsetx moves only the text, so:
# - the settings menu's and hotbar's cvar checkbox layers (textinsetx -6, text exactly 14 units in, clipped left of it)
#   show the last 6 px of the image cell. 6 px is at most 4 units (at 720p), so ink must end 10 units in.
# - the overhang stays inside the checkbox: 6 px is at least 2 units up to 1440p.
# It's also a unit or more from the cell's top and bottom: a glyph that fills the cell loses its bottom row in TF2.
SMALL_BOX = 11
SMALL_DX = -3 * 1000 / 14


class Shifted:
    """A pen that moves everything drawn through it by (dx, dy) font units."""
    def __init__(self, pen, dx, dy, k=1):
        self.pen, self.dx, self.dy, self.k = pen, dx, dy, k

    def _p(self, p):  # scaled by k about the cell's middle (500, 300), then moved
        return (round(500 + (p[0] - 500) * self.k + self.dx), round(300 + (p[1] - 300) * self.k + self.dy))

    def moveTo(self, p):
        self.pen.moveTo(self._p(p))

    def lineTo(self, p):
        self.pen.lineTo(self._p(p))

    def closePath(self):
        self.pen.closePath()


def shifted(draw, dx, dy, k=1):
    return lambda pen: draw(Shifted(pen, dx, dy, k))


def hover_ring(pen):
    """A hovered checkbox's outline ("d"), a checkbox's own text coloured CheckButton.HighlightFGColor: one em left of
    its cell, so text that starts right after the box (textinsetx 0) draws it over the box ("e"). Only an unticked
    checkbox shows it: a ticked one's text is always its selected colour, hovered or not. A quarter of a ring thicker inside and
    out, so it covers "e" at resolutions where the two are a fraction of a pixel apart."""
    x0, y0, x1, y1, u = box_cell(14, SMALL_BOX)
    k = RING * u / 4
    x0, x1 = x0 - 1000 + SMALL_DX, x1 - 1000 + SMALL_DX
    contour(pen, rounded_rect(x0 - k, y0 - k, x1 + k, y1 + k, BOX_RADIUS * u + k), True)
    contour(pen, rounded_rect(x0 + RING * u + k, y0 + RING * u + k, x1 - RING * u - k, y1 - RING * u - k,
                              (BOX_RADIUS - RING) * u - k), False)


def main():
    # b, e, f and g are MarlettSmall's check box (fonts_scheme.res makes MarlettSmall this font): fill, outline, nothing
    # (Border2) and tick, each 1 em wide, so a "smallcheckimage" checkbox's text starts exactly 14 units in
    glyphs = {"a": tick, "r": cross, "6": down, "4": right, "n": check_fill, "c": check_ring, "i": check_shadow,
              "o": glow_ring(1), "p": glow_ring(2), "q": glow_ring(3), "h": glow_ring(4),
              "j": lit_band(0), "k": lit_band(1), "l": lit_band(2), "m": lit_band(3), "R": restart,
              "d": hover_ring,
              "b": shifted(tick, SMALL_DX, 2 * PX_1080, SMALL_BOX / 14),
              "e": shifted(lambda pen: check_ring(pen, SMALL_BOX), SMALL_DX, PX_1080), "f": empty,
              "g": shifted(lambda pen: check_fill(pen, SMALL_BOX), SMALL_DX, PX_1080)}
    names = [".notdef", "space"] + [f"g_{c}" for c in glyphs]
    fb = FontBuilder(1000, isTTF=True)
    fb.setupGlyphOrder(names)
    fb.setupCharacterMap({32: "space", **{ord(c): f"g_{c}" for c in glyphs}})
    outlines = {}
    for name in (".notdef", "space"):
        outlines[name] = TTGlyphPen(None).glyph()
    for c, draw in glyphs.items():
        pen = TTGlyphPen(None)
        draw(pen)
        outlines[f"g_{c}"] = pen.glyph()
    fb.setupGlyf(outlines)
    # Each left side bearing must be the glyph's left edge (xMin): Windows sizes a glyph's bitmap from one and its box
    # from the other, so with them different the rows don't line up and the glyph comes out in diagonal stripes
    glyf = fb.font["glyf"]
    fb.setupHorizontalMetrics({name: (1000, getattr(glyf[name], "xMin", 0)) for name in names})
    fb.setupHorizontalHeader(ascent=ASCENT, descent=-DESCENT)
    # Windows needs the full and PostScript names to install the font, and TF2 asks for it in the ANSI character set,
    # which Windows only matches to a font that claims Latin 1 (ulCodePageRange1 bit 0). Without them it falls back.
    fb.setupNameTable({"familyName": "JH Menu Glyphs", "styleName": "Regular", "uniqueFontIdentifier": "JH Menu Glyphs",
                       "fullName": "JH Menu Glyphs", "psName": "JHMenuGlyphs", "version": "Version 1.000"})
    fb.setupOS2(sTypoAscender=ASCENT, sTypoDescender=-DESCENT, sTypoLineGap=0, usWinAscent=ASCENT, usWinDescent=DESCENT,
                fsSelection=0x40, ulCodePageRange1=1, ulUnicodeRange1=1, achVendID="NONE")
    fb.setupPost()
    # an optional path writes the font somewhere else, e.g. to look at it while TF2 has the HUD's copy open
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else OUT
    fb.save(out)
    print(f"wrote {out}")


if __name__ == "__main__":
    main()
