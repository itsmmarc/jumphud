# Makes the in-game chat's 9-slices, one set per screen height (materials/vgui/logos/jh/chat/frame_<h> and sunk_<h>), and the
# chatscheme border overrides that pick them (resource/ui/custom/chatframe/<h>.res, #based by cfg/jumphud/jh_chatframe.txt, which
# HUD Settings > General > Display > Resolution logs). Run from anywhere:
#   python tools/make_chat_frame.py
#
# frame: the chat window's frame, like the console's (sourcescheme FrameBorder), drawn by chatscheme's ButtonBorder on the
# ChatFiltersButton, which is stretched behind the chat as its opaque background (resource/ui/basechat_base.res). An Inset Well in
# one image, like tools/make_frame_border.py's: a dark edge, a rim with a highlight inside its top and a shadow inside its bottom,
# then the well, with the rim's shadow along the well's top and a faint light line along its bottom.
# sunk: the history's border, sunk in like the console's text area (sourcescheme DepressedBorder): a 1 px edge and the inner shadow
# along the top and left, see-through inside (the game fills the history itself). Drawn only while typing.
#
# Chatscheme line borders are a unit thick and their offsets scale, so lines can't draw clean corners; a 9-slice can. Its corners
# are drawn in units (4 here, as far in as the chat's content), so each height gets textures whose corners are 1:1 there (4 units
# = 6 px at 720p, 9 at 1080p, 12 at 1440p). Heights where 4 units isn't whole pixels use the nearest set (RESOLUTIONS in
# cfg/customization/jh_tfsettings.cfg). chatscheme_base.res uses the 1440p set, so an empty jh_chatframe.txt means 1440p.
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from vtf import MATERIALS, write_vtf  # noqa: E402

HUD = Path(__file__).resolve().parent.parent
HEIGHTS = [600, 720, 1080, 1200, 1440, 2160]
DRAW = 4                          # corners drawn 4 units: the chat's history and input start 4 units in
SIZE_PAD = 8                      # the stretched middle, in px
# Textures show their colours as they are. make_frame_border.py's (the mockup's Dev Keys, themes.css)
EDGE = (17, 18, 14, 255)          # --edge
RIM_FILL = (42, 43, 36, 255)      # Button_Panel_Rim, as it shows
RIM_TOP = (67, 68, 62, 255)       # white 12% over the rim
RIM_BOTTOM = (22, 23, 18, 255)    # black 30% over the rim's darkened bottom
WELL = (31, 32, 27, 255)          # --color-dev-bg (Button_Panel_Background)
WELL_SHADOW = (20, 20, 17, 255)   # the rim's shadow on the well: black 35% over it
WELL_BOTTOM = (42, 43, 38, 255)   # white 5% over the well
SHADE = [(22, 23, 19, 255), (26, 27, 22, 255), (29, 30, 25, 255)]   # the history's inner shadow, darkest first, over the well
CLEAR = (0, 0, 0, 0)


def vmt(name, note):
    return (f"// {note} (made by tools/make_chat_frame.py)\n"
            '"UnlitGeneric"\n'
            "{\n"
            f'\t"$basetexture" "vgui/logos/jh/chat/{name}"\n'
            '\t"$vertexcolor" 1\n'
            '\t"$vertexalpha" 1\n'
            '\t"$no_fullbright" 1\n'
            '\t"$ignorez" 1\n'
            '\t"$translucent" 1\n'
            "}\n")


def frame(corner, unit):
    rim = round(2 * unit)         # the edge and the rim: 2 units
    shadow = max(1, round(unit))  # the well's top shadow: 1 unit
    size = 2 * corner + SIZE_PAD
    last = size - 1

    def pixel(x, y):
        if x in (0, last) or y in (0, last):
            return EDGE
        if rim <= x <= last - rim and rim <= y <= last - rim:       # the well
            if y < rim + shadow:
                return WELL_SHADOW
            return WELL_BOTTOM if y == last - rim else WELL
        return RIM_TOP if y == 1 else RIM_BOTTOM if y == last - 1 else RIM_FILL

    return size, [[pixel(x, y) for x in range(size)] for y in range(size)]


def sunk(corner):
    size = 2 * corner + SIZE_PAD
    last = size - 1

    def pixel(x, y):
        if x in (0, last) or y in (0, last):
            return EDGE
        if y <= 3:
            return SHADE[y - 1]
        if x <= 2:
            return SHADE[x - 1]
        return CLEAR

    return size, [[pixel(x, y) for x in range(size)] for y in range(size)]


out = MATERIALS / "logos/jh/chat"
out.mkdir(parents=True, exist_ok=True)
res_dir = HUD / "resource/ui/custom/chatframe"
res_dir.mkdir(parents=True, exist_ok=True)
for h in HEIGHTS:
    unit = h / 480
    corner = DRAW * unit
    assert corner == int(corner), f"{h}p: {DRAW} units is {corner} px"
    corner = int(corner)
    for name, (size, px), note in [
        (f"frame_{h}", frame(corner, unit), f"The in-game chat's window frame at {h}p: an Inset Well 9-slice, {corner} px corners drawn {DRAW} units."),
        (f"sunk_{h}", sunk(corner), f"The in-game chat history's border at {h}p, sunk in like the console's text area: {corner} px corners drawn {DRAW} units."),
    ]:
        write_vtf(out / f"{name}.vtf", size, size, px)
        (out / f"{name}.vmt").write_text(vmt(name, note), encoding="utf-8")
    (res_dir / f"{h}.res").write_text(
        f"// Display > Resolution {h}p: the in-game chat's 9-slices, 1:1 at {h}p ({corner} px corners drawn {DRAW} units). Made by\n"
        "// tools/make_chat_frame.py. #base'd by cfg/jumphud/jh_chatframe.txt, which resource/chatscheme.res #bases.\n"
        f'"{h}.res"\n'
        "{\n"
        '    "Borders"\n'
        "    {\n"
        '        "ButtonBorder"\n'
        "        {\n"
        f'            "image"                     "logos/jh/chat/frame_{h}"\n'
        f'            "src_corner_width"          "{corner}"\n'
        f'            "src_corner_height"         "{corner}"\n'
        "        }\n"
        '        "HistoryBorder"\n'
        "        {\n"
        f'            "image"                     "logos/jh/chat/sunk_{h}"\n'
        f'            "src_corner_width"          "{corner}"\n'
        f'            "src_corner_height"         "{corner}"\n'
        "        }\n"
        "    }\n"
        "}\n",
        encoding="utf-8",
    )
    print(f"{h}p: {corner} px corners, rim {round(2 * unit)} px")
