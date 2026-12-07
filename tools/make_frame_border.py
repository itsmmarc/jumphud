# Makes materials/vgui/logos/jh/settings/frame_border.vtf/.vmt: every sourcescheme window drawn as one of the HUD
# Settings menu's background tiles (FrameBorder in resource/sourcescheme_base.res). Run from anywhere:
#   python tools/make_frame_border.py
#
# A 9-slice (scalable_image): PX x PX, its CORNER-pixel corners drawn DRAW units square, so the edge lines scale with the
# screen like the menu's (a sourcescheme line border is 1 px a line at any resolution, thinner than the menu's).
# CORNER / DRAW = 3 pixels a unit, 1:1 at 1440p, where the menu's gap measures 1 px dark then 3 px light.
# A tile's gap is on its top and left (dark, then light inside it); the next tile's dark line is on its right and
# bottom. The border paints before the window's background, so the window background is Blank (Frame.BGColor) and the
# middle of the image is the background.
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from vtf import MATERIALS, write_vtf  # noqa: E402

PX, CORNER, DRAW = 32, 12, 4
DARK_PX, LIGHT_PX = 1, 3          # at 3 pixels a unit, measured on the menu at 1440p
ALPHA = 235                       # the windows' background alpha (SS_Frame_Active)
# Textures show their colours as they are, so these are the colours the menu shows (measured in-game)
BG = (31, 32, 27, ALPHA)          # Button_Panel_Background
DARK = (23, 24, 19, 255)          # Menu_Grid_Frame_Dark
LIGHT = (42, 43, 37, 255)         # Menu_Grid_Frame_Light


def pixel(x, y):
    if x == PX - 1 or y == PX - 1 or x < DARK_PX or y < DARK_PX:   # dark lines win where lines cross
        return DARK
    if x < DARK_PX + LIGHT_PX or y < DARK_PX + LIGHT_PX:
        return LIGHT
    return BG


write_vtf((MATERIALS / "logos/jh/settings/frame_border.vtf"), PX, PX,
          [[pixel(x, y) for x in range(PX)] for y in range(PX)])
(MATERIALS / "logos/jh/settings/frame_border.vmt").write_text(
    "// Every sourcescheme window: one of the HUD Settings menu's background tiles (made by tools/make_frame_border.py)."
    f" A 9-slice, {CORNER} px corners drawn {DRAW} units.\n"
    '"UnlitGeneric"\n'
    "{\n"
    '\t"$basetexture" "vgui/logos/jh/settings/frame_border"\n'
    '\t"$vertexcolor" 1\n'
    '\t"$vertexalpha" 1\n'
    '\t"$no_fullbright" 1\n'
    '\t"$ignorez" 1\n'
    '\t"$translucent" 1\n'
    "}\n",
    encoding="utf-8",
)
print(f"frame_border: {PX} px, corners {CORNER} px drawn {DRAW} units, dark {DARK_PX} px, light {LIGHT_PX} px")
