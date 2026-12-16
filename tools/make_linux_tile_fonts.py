"""Make the Linux copies of the hotbar's tile icon fonts (resource/scheme/fonts/jh_tile_icons_*_linux.*).

Why: TF2 sizes a font differently on each platform.
- Windows (GDI): `tall` is the cell, usWinAscent + usWinDescent, and the baseline sits usWinAscent down.
- Linux (FreeType), measured in-game: `tall` is the font's bounding box (head yMin..yMax; FontBBox for CFF), and the
  baseline sits yMax down.
The tile fonts are built for Windows: each tile icon's advance is a tile (30 units) at tall 24, with its ink centred
in the cell. Their bounding box is smaller than their win metrics (449 vs 544 units in M), so on Linux they drew
12-20% larger: the advance outgrew the 31-unit key, the label then started the text at the key's left edge
instead of centring it (icons shifted right and clipped), and the baseline moved (icons sat high).

The copies only change the declared bounding box to span the win metrics, so Linux scales and places them as
Windows does. Glyphs, advances and the family name are unchanged. font_paths.res loads a copy on Linux only
("Font" ... [$LINUX], the original [$WINDOWS]: a [$LINUX] key before a shared one did not win there), so Windows keeps the original files.

Run from the HUD root after changing a tile font: python3 tools/make_linux_tile_fonts.py
Needs fontTools.
"""
from pathlib import Path

from fontTools.ttLib import TTFont

FONTS = Path("resource/scheme/fonts")
SOURCES = ["jh_tile_icons_m.ttf", "jh_tile_icons_c.ttf", "jh_tile_icons_h.ttf", "jh_tile_icons_j.otf"]


def make(name: str) -> None:
    src = FONTS / name
    dst = src.with_name(f"{src.stem}_linux{src.suffix}")  # lowercase, as Linux font paths must be
    font = TTFont(src, recalcBBoxes=False)  # keep the bbox set below instead of recomputing it from the glyphs
    os2 = font["OS/2"]
    top, bottom = os2.usWinAscent, -os2.usWinDescent
    head = font["head"]
    head.yMin, head.yMax = bottom, top
    if "CFF " in font:
        top_dict = font["CFF "].cff.topDictIndex[0]
        x_min, _, x_max, _ = top_dict.FontBBox
        top_dict.FontBBox = [x_min, bottom, x_max, top]
    font.save(dst)
    print(f"{dst}: bbox y {bottom}..{top} (win metrics), upm {head.unitsPerEm}")


if __name__ == "__main__":
    for source in SOURCES:
        make(source)
