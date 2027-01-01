# Makes materials/vgui/logos/jh/settings/frame_border.vtf/.vmt for FrameBorder_Image, an OPTION in resource/sourcescheme_base.res.
# The live FrameBorder is line borders instead: this 9-slice scales with the screen while the window's title doesn't, so it only
# fits at 1440p. Run from anywhere: python tools/make_frame_border.py
#
# It's the hotbar's rim and well (tools/build_menu_window.py) in one image, as a window has one border. The top rim is a title bar
# centred on the window's title and close button. The border paints before the window's background, so that has to be Blank
# (Frame.BGColor), and the middle of the image is the well.
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from vtf import MATERIALS, write_vtf  # noqa: E402

PX_UNIT = 3
RIM = 3 * PX_UNIT                 # 3 units, as on the hotbar and the pause menu window
TOP = 15 * PX_UNIT                # the top rim: centred on the title and close button (see above)
CORNER_W = RIM + 2 * PX_UNIT      # the rim and the well's corner, with room to spare
CORNER_H = TOP + PX_UNIT          # the top rim and the well's 1-unit top shadow
DRAW_W, DRAW_H = CORNER_W // PX_UNIT, CORNER_H // PX_UNIT     # 5 x 16 units
PX_W, PX_H = 32, 128              # the middle (2 px across, 32 down) is stretched
ALPHA = 255                       # the windows' background: opaque (SS_Frame_Active)
# Textures show their colours as they are. These are build_menu_window.py's
EDGE = (17, 18, 14, 255)          # --edge
RIM_FILL = (42, 43, 36, ALPHA)    # Button_Panel_Rim, as it shows
RIM_TOP = (67, 68, 62, 255)       # white 12% over the rim
RIM_BOTTOM = (22, 23, 18, 255)    # black 30% over the rim's darkened bottom
WELL = (31, 32, 27, ALPHA)        # --color-dev-bg (Button_Panel_Background)
WELL_SHADOW = (20, 20, 17, ALPHA) # the rim's shadow on the well: black 35% over it
WELL_BOTTOM = (42, 43, 38, ALPHA) # white 5% over the well


def pixel(x, y):
    right, bottom = PX_W - 1, PX_H - 1
    if x in (0, right) or y in (0, bottom):
        return EDGE
    if RIM <= x <= right - RIM and TOP <= y <= bottom - RIM:       # the well
        if y < TOP + PX_UNIT:
            return WELL_SHADOW
        return WELL_BOTTOM if y == bottom - RIM else WELL
    return RIM_TOP if y == 1 else RIM_BOTTOM if y == bottom - 1 else RIM_FILL


write_vtf((MATERIALS / "logos/jh/settings/frame_border.vtf"), PX_W, PX_H,
          [[pixel(x, y) for x in range(PX_W)] for y in range(PX_H)])
(MATERIALS / "logos/jh/settings/frame_border.vmt").write_text(
    "// made by tools/make_frame_border.py\n"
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
print(f"frame_border: {PX_W} x {PX_H} px, corners {CORNER_W} x {CORNER_H} px drawn {DRAW_W} x {DRAW_H} units,"
      f" rim {RIM} px, top {TOP} px")
