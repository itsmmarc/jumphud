"""Set the hotbar's tile icon fonts' bounding box to span their win metrics (resource/scheme/fonts/jh_tile_icons_*), in place.

TF2 sizes a font by its win metrics on Windows, but by its bounding box on Linux, so there the icons came out too large, and
shifted. Windows ignores the bounding box. Running it twice changes nothing.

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
