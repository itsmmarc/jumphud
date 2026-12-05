# Makes resource/scheme/fonts/jh_menu_glyphs.ttf ("JH Menu Glyphs"): the settings menu's symbols, drawn to match the
# jumphud-svelte mockup's thin ✓, ✕, ▼ and ▶. They're on Marlett's letters for the same symbols (a, r, 6, 4), so a font
# can switch between the two. A font, not images, because a CvarToggleCheckButton can only draw its tick as text.
# Usage, from the HUD root: python tools/make_menu_font.py
#
# The cell is 1 em tall (ascent 800 + descent 200), so a scheme font's tall is its em size, and each glyph's ink is
# centred in its 1 em wide cell around y = 300, the middle of the cell.
import math
from pathlib import Path

from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen

HUD = Path(__file__).resolve().parent.parent
OUT = HUD / "resource/scheme/fonts/jh_menu_glyphs.ttf"
STROKE = 90  # the mockup's ✓ and ✕ are thin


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
    bar(pen, 230, 30, 770, 570)
    bar(pen, 230, 570, 770, 30)


def down(pen):
    polygon(pen, [(220, 450), (780, 450), (500, 150)])


def right(pen):
    polygon(pen, [(330, 20), (330, 580), (750, 300)])


def main():
    glyphs = {"a": tick, "r": cross, "6": down, "4": right}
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
    fb.setupHorizontalMetrics({name: (1000, 0) for name in names})
    fb.setupHorizontalHeader(ascent=800, descent=-200)
    fb.setupNameTable({"familyName": "JH Menu Glyphs", "styleName": "Regular"})
    fb.setupOS2(sTypoAscender=800, sTypoDescender=-200, usWinAscent=800, usWinDescent=200)
    fb.setupPost()
    fb.save(OUT)
    print(f"wrote {OUT.relative_to(HUD)}")


if __name__ == "__main__":
    main()
