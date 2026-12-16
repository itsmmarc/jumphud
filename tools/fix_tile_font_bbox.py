"""Set the hotbar's tile icon fonts' bounding box to span their win metrics (resource/scheme/fonts/jh_tile_icons_*), in place.

Why: TF2 sizes a font differently on each platform.
- Windows (GDI): `tall` is the cell, usWinAscent + usWinDescent, and the baseline sits usWinAscent down.
- Linux (FreeType), measured in-game: `tall` is the font's bounding box (head yMin..yMax; FontBBox for CFF), and the
  baseline sits yMax down.
The tile fonts are built for Windows: each tile icon's advance is a tile (30 units) at tall 24, with its ink centred
in the cell. Their bounding box is smaller than their win metrics (449 vs 544 units in M), so on Linux they drew
12-20% larger: the advance outgrew the 31-unit key, the label then started the text at the key's left edge
instead of centring it (icons shifted right and clipped), and the baseline moved (icons sat high).

This only changes the declared bounding box to span the win metrics, so Linux scales and places them as
Windows does. Glyphs, advances and the family name are unchanged. Windows ignores the bbox and draws the patched
fonts the same (tested), so both platforms load the same files. Running it twice changes nothing.

Run from the HUD root after changing a tile font: python3 tools/fix_tile_font_bbox.py
Needs fontTools.
"""
from io import BytesIO
from pathlib import Path

from fontTools.ttLib import TTFont

FONTS = Path("resource/scheme/fonts")
SOURCES = ["jh_tile_icons_m.ttf", "jh_tile_icons_c.ttf", "jh_tile_icons_h.ttf", "jh_tile_icons_j.otf"]


def make(name: str) -> None:
    src = FONTS / name
    font = TTFont(BytesIO(src.read_bytes()), recalcBBoxes=False)  # read into memory so it can save over itself; keep the bbox set below
    os2 = font["OS/2"]
    top, bottom = os2.usWinAscent, -os2.usWinDescent
    head = font["head"]
    head.yMin, head.yMax = bottom, top
    if "CFF " in font:
        top_dict = font["CFF "].cff.topDictIndex[0]
        x_min, _, x_max, _ = top_dict.FontBBox
        top_dict.FontBBox = [x_min, bottom, x_max, top]
    font.save(src)
    print(f"{src}: bbox y {bottom}..{top} (win metrics), upm {head.unitsPerEm}")


if __name__ == "__main__":
    for source in SOURCES:
        make(source)
