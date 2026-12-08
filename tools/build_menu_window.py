# Builds the pause menu's window (the mockup's Header Bell layout with Inset Well panels, jumphud-svelte
# src/lib/mockups/ingame/NewLayout.svelte, ThemedHeader.svelte, ThemedMenu.svelte, NotificationTag.svelte) and the Inset
# Well textures it shares with the hotbar. Run from anywhere:
#   python tools/build_menu_window.py
#
# Writes:
#   resource/ui/mainmenu_window.res              the window, #based by mainmenuoverride.res and scripts/hudlayout.res
#   resource/ui/mainmenu_window_tag.res          its notification tag, #based by mainmenuoverride.res only
#   materials/vgui/logos/jh/hotbar/panel_rim     the rim's lines (Button_Panel_Rim_Frame), also the hotbar's
#   materials/vgui/logos/jh/hotbar/panel_well    the well (Button_Panel_Well_Frame), also the hotbar's
#   materials/vgui/logos/jh/window/              the title bar's lines (Menu_Plate_Frame), the divider, the bell
#   materials/vgui/logos/jh/settings/hover_window/  the rows' hover images
#
# How it works in TF2:
# - Each row, tool icon and the logo is one of the main menu's gamemenu.res entries (Servers, Mute, CasualToggle_Jump...):
#   an EditablePanel holding a SubButton, which the game finds by name anywhere under MainMenuOverride and gives the
#   entry's command, tooltip and OnlyInGame/OnlyAtMenu visibility. Its hover image covers its own text, so the text is a
#   label above it (mouse input off). mainmenuoverride_base.res no longer lays these out.
# - Both modes use the window. Casual Mode (mainmenuoverride_casual.res, a few keys nested in MenuWindow, merged with
#   this complete file) swaps the logo for CasualToggle_Casual and shows Vote. Jump Mode keeps those two 0 x 0 rather
#   than hidden, since the game shows in-game entries itself.
# - Notifications_ShowButtonPanel is TF2's own panel, which it shows only while there's a notification. It's pinned to
#   the window's title bar as the mockup's tag: its button is the tag, with %noticount% as its text and the bell as its
#   image, both tinted by the button's state. A pinned panel's offsets are subtracted from the sibling's corner.
# - At the main menu, Disconnect and Quit (in-game) hide and the menu's Quit shows in Disconnect's row. Mute and
#   Achievements are in-game only, so they leave gaps in the tool row there.
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import menu_kit  # noqa: E402
from menu_kit import (C_MENU, C_TEXT, HUD, IMG, Panel, _write_panel, bordered, box, click, hover_image,  # noqa: E402
                      image, label, text_width, write_hover_textures)
from vtf import MATERIALS, texture  # noqa: E402

menu_kit.HOVER_DIR = "hover_window"
WIN = "logos/jh/window/"

# ---------------------------------------------------------------------------------------------------------------------
# Sizes, in units (the mockup's)
# ---------------------------------------------------------------------------------------------------------------------
X, Y, W = "c-300", 110, 136      # 20 from the left on 4:3, the same distance from the middle on wider screens
RIM = 3                          # Inset Well: the rim, and the gap between the title bar and the well
HEADER = 24
TOOL = 20                        # a tool icon's key
ROW = 18
PAD = 4                          # the list's padding (py-4), and the tool row's (px-4 pb-4)
TEXT_X = 8                       # a row's text inset (px-8)
DIVIDER = 9                      # 4, a 1 px line, 4 (my-4), rounded to whole units
WELL_X, WELL_Y, WELL_W = RIM, RIM + HEADER + RIM, W - 2 * RIM
ROWS = ["Servers", "Items", "Settings", "Advanced", "HUDSettings"]
LABELS = {"Servers": "Servers", "Items": "Items", "Settings": "Settings", "Advanced": "Adv. Settings",
          "HUDSettings": "HUD Settings", "Disconnect": "Disconnect", "QuitGame": "Quit", "Quit": "Quit"}
# m0rehud_icons glyphs. Vote is Casual Mode's only (0 x 0 here)
TOOLS = [("Mute", "L"), ("Achievements", "J"), ("Fix_Visual_Glitches", "D"), ("HUD_Sound_Reload", "%"), ("Vote", "M")]
CASUAL_ONLY = {"Vote", "CasualToggle_Casual"}
WELL_H = PAD + TOOL + PAD + len(ROWS) * ROW + DIVIDER + 2 * ROW + PAD
H = WELL_Y + WELL_H + RIM
TAG_W, TAG_H = 24, 14            # the notification tag, 6 from the title bar's right, centred in it
TAG_X, TAG_Y = RIM + WELL_W - 6 - TAG_W, RIM + (HEADER - TAG_H) // 2
BELL_X, BELL = 4, 8              # the bell's image: 4 in (px-4), its ink 7.5 units in Hypnotize Icons at tall 10
COUNT_X = BELL_X + 7 + 3         # the count: after the bell's 7.4-unit advance and the 3 gap

# Textures show their colours as they are, so these are the mockup's (Dev Keys, themes.css)
EDGE = (17, 18, 14, 255)                 # --edge
RIM_TOP = (67, 68, 62, 255)              # white 12% over the rim
RIM_BOTTOM = (22, 23, 18, 255)           # black 30% over the rim's darkened bottom
WELL = (31, 32, 27, 255)                 # --color-dev-bg
WELL_SHADOW = (20, 20, 17, 255)          # the rim's shadow on the well: black 35% over it
WELL_BOTTOM = (42, 43, 38, 255)          # white 5% over the well
PLATE_TOP = (76, 78, 69, 255)            # the title bar's highlight: white 10% over its gradient's top
LINE = (69, 71, 60, 255)                 # --color-dev-line, the divider
CLEAR = (0, 0, 0, 0)


# ---------------------------------------------------------------------------------------------------------------------
# Textures
# ---------------------------------------------------------------------------------------------------------------------
def nine_slice(name, folder, pixel, what):
    """A 16 px 9-slice drawn with 6 px corners 2 units square (the borders in borders_scheme.res): 3 px a unit, 1:1 at
    1440p."""
    texture(name, 16, 16, [[pixel(x, y) for x in range(16)] for y in range(16)],
            f"{what} (made by tools/build_menu_window.py). A 9-slice: 6 px corners drawn 2 units.", folder=folder)


def rim(x, y):
    if x in (0, 15) or y in (0, 15):
        return EDGE
    return RIM_TOP if y == 1 else RIM_BOTTOM if y == 14 else CLEAR


def well(x, y):
    return WELL_SHADOW if y < 3 else WELL_BOTTOM if y == 15 else WELL      # the shadow is 1 unit (3 px at 1440p)


def plate(x, y):
    if x in (0, 15) or y in (0, 15):
        return EDGE
    return PLATE_TOP if y == 1 else CLEAR


def bell_texture():
    """The Hypnotize bell ("X"), white on clear, its ink centred in a square (tinted by the button's image colours)."""
    from PIL import Image, ImageDraw, ImageFont
    size = 64
    font = ImageFont.truetype(str(HUD / "resource/scheme/fonts/hypnotize_icons.ttf"), 400)
    box_ = font.getbbox("X")
    ink = Image.new("L", (box_[2] - box_[0], box_[3] - box_[1]), 0)
    ImageDraw.Draw(ink).text((-box_[0], -box_[1]), "X", font=font, fill=255)
    scale = (size - 4) / max(ink.size)
    ink = ink.resize((round(ink.width * scale), round(ink.height * scale)), Image.LANCZOS)
    canvas = Image.new("L", (size, size), 0)
    canvas.paste(ink, ((size - ink.width) // 2, (size - ink.height) // 2))
    return [[(255, 255, 255, canvas.getpixel((x, y))) for x in range(size)] for y in range(size)]


nine_slice("panel_rim", "logos/jh/hotbar", rim,
           "Inset Well panels (the hotbar, the pause menu window): the dark edge, a highlight inside its top and a shadow "
           "inside its bottom, see-through inside, over the rim colour and its Shade")
nine_slice("panel_well", "logos/jh/hotbar", well,
           "Inset Well panels: the well, with the rim's 1-unit shadow along its top and a faint line along its bottom")
nine_slice("plate", "logos/jh/window", plate,
           "The pause menu window's title bar: its dark edge and a highlight inside its top, see-through inside")
texture("divider", 4, 4, [[LINE] * 4] + [[CLEAR] * 4] * 3,
        "The pause menu window: the line between its rows. 1 px at 1440p in a 1-unit panel (made by "
        "tools/build_menu_window.py).", folder="logos/jh/window")
texture("bell", 64, 64, bell_texture(),
        "The pause menu window: the notification tag's bell, white, tinted by the button (made by "
        "tools/build_menu_window.py).", folder="logos/jh/window")


# ---------------------------------------------------------------------------------------------------------------------
# Panels
# ---------------------------------------------------------------------------------------------------------------------
def entry(name, x, y, w, h, z, hover, text=None, font="Menu_Window_Item", align="west", inset=TEXT_X):
    """A gamemenu.res entry: its SubButton (the game sets its command and tooltip) and a label above it."""
    p = box(name, x, y, w, h, z)
    sub = click("SubButton", 0, 0, "f0", "f0", 1, None, hover)
    for k in ("Command", "ActionSignalLevel", "LabelText"):   # the game's, from gamemenu.res
        sub.keys.pop(k)
    p.add(sub)
    if text:
        p.add(label("Text", 0, 0, "f0", "f0", 2, text, font, C_TEXT, align, inset))
    return p


def row(name, y, w=WELL_W, x=WELL_X, danger=False):
    return entry(name, x, y, w, ROW, 5, hover_image("list", (w, ROW, True, danger)), LABELS[name])


window = box("MenuWindow", X, Y, W, H, 15, PaintBackground=1, BGColor_Override="Button_Panel_Rim")
window.add(image("Shade", 0, 0, W, H, 1, "logos/jh/hotbar/panel_shade"),     # darker toward the bottom (--fade)
           bordered("Rim", 0, 0, W, H, 2, "Button_Panel_Rim_Frame"),
           bordered("Well", WELL_X, WELL_Y, WELL_W, WELL_H, 2, "Button_Panel_Well_Frame"))

# the title bar, on the rim like a plate: the casual mode logo, the title (the tag is Notifications_ShowButtonPanel)
header = box("Header", RIM, RIM, WELL_W, HEADER, 3)


def logo(name):
    """The logo, which switches mode: CasualToggle_Jump (Enable Casual Mode) in Jump Mode, CasualToggle_Casual (Enable
    Jump Mode) in Casual Mode, in the same place. The one for the other mode is 0 x 0."""
    size = 0 if name in CASUAL_ONLY else 16
    p = box(name, 6, 4, size, size, 3)
    button = Panel("SubButton", "CExImageButton", 0, 0, "f0", "f0", 1, Font="Menu_Option",
                   Sound_Depressed="UI/buttonclick.wav", PaintBackground=0, PaintBorder=0,
                   FGColor="Blank", DefaultFGColor_Override="Blank", ArmedFGColor_Override="Blank",
                   DepressedFGColor_Override="Blank",
                   image_drawcolor="229 228 214 255", image_armedcolor="142 194 36 255",   # the text, the accent
                   image_default="logos/jh/jumphudlogo", image_armed="logos/jh/jumphudlogo",
                   image_selected="logos/jh/jumphudlogo")
    button.add(Panel("SubImage", "ImagePanel", 0, 0, "f0", "f0", 1, MouseInputEnabled=0, ScaleImage=1))
    return p.add(button)


header.add(image("Face", 0, 0, WELL_W, HEADER, 1, IMG + "header"),
           bordered("Plate", 0, 0, WELL_W, HEADER, 2, "Menu_Plate_Frame"),
           logo("CasualToggle_Jump"), logo("CasualToggle_Casual"),
           label("Title", 28, 0, text_width("JumpHUD", "Bold", 18) + 4, HEADER, 3, "JumpHUD", "Menu_Group", C_TEXT))
window.add(header)

# the tool icons, then the rows, a divider and the exits
y = WELL_Y + PAD
for i, (name, glyph) in enumerate(TOOLS):
    size = 0 if name in CASUAL_ONLY else TOOL
    tool = entry(name, WELL_X + PAD + i * TOOL, y, size, size, 5, hover_image("list", (TOOL, TOOL, True)), glyph,
                 "Menu_Window_Icon", "center", 0)
    window.add(tool)
y += TOOL + PAD
window.add(row("Servers", y, WELL_W - TOOL),
           entry("Create", WELL_X + WELL_W - TOOL, y, TOOL, ROW, 5, hover_image("list", (TOOL, ROW, True)), "+",
                 "Menu_Tab_Bold", "center", 0))
for name in ROWS[1:]:
    y += ROW
    window.add(row(name, y))
y += ROW
window.add(image("Divider", WELL_X + TEXT_X, y + 4, WELL_W - 2 * TEXT_X, 1, 5, WIN + "divider"))
y += DIVIDER
window.add(row("Disconnect", y, danger=True),
           row("Quit", y, danger=True),                # the main menu's Quit, where Disconnect is in-game
           row("QuitGame", y + ROW, danger=True))
assert y + 2 * ROW + PAD == WELL_Y + WELL_H

# ---------------------------------------------------------------------------------------------------------------------
# TF2's notification button, as the title bar's tag (mainmenuoverride_base.res no longer has it). Its own file, #based
# only by mainmenuoverride.res: hud_reloadscheme (every hotbar click) reapplying LabelText "%noticount%" showed "%" until
# the next notification change (tested in-game), and the base files aren't reread.
# ---------------------------------------------------------------------------------------------------------------------
TAG = f'''		"Notifications_ShowButtonPanel"	// TF2 shows it while there's a notification: the title bar's tag
		{{
			"ControlName"	"EditablePanel"
			"FieldName"	"Notifications_ShowButtonPanel"
			"XPos"	"-{TAG_X}"	// a pinned panel's offsets are subtracted from the sibling's corner (tested in-game)
			"YPos"	"-{TAG_Y}"
			"ZPos"	"16"
			"Wide"	"{TAG_W}"
			"Tall"	"{TAG_H}"
			"Visible"	"1"
			"Pin_To_Sibling"	"MenuWindow"
			"Pin_Corner_To_Sibling"	"PIN_TOPLEFT"
			"Pin_To_Sibling_Corner"	"PIN_TOPLEFT"
			"Notifications_CountLabel"	// the button shows the count
			{{
				"ControlName"	"CExLabel"
				"FieldName"	"Notifications_CountLabel"
				"XPos"	"0"
				"YPos"	"0"
				"ZPos"	"4"
				"Wide"	"0"
				"Tall"	"0"
				"Visible"	"0"
				"Enabled"	"1"
				"MouseInputEnabled"	"0"
				"Font"	"Menu_Count"
				"LabelText"	"%noticount%"
				"FGColor"	"Blank"
			}}
			"Notifications_ShowButtonPanel_SB"	// the tag: the accent, the hover face while hovered; the bell is its image
			{{
				"ControlName"	"CExImageButton"
				"FieldName"	"Notifications_ShowButtonPanel_SB"
				"XPos"	"0"
				"YPos"	"0"
				"ZPos"	"15"
				"Wide"	"f0"
				"Tall"	"f0"
				"Visible"	"1"
				"Enabled"	"1"
				"ProportionalToParent"	"1"
				"Use_Proportional_Insets"	"1"
				"TextInsetX"	"{COUNT_X}"
				"Font"	"Menu_Count"
				"LabelText"	"%noticount%"
				"AllCaps"	"0"
				"TextAlignment"	"west"
				"Command"	"noti_show"
				"ActionSignalLevel"	"2"
				"Sound_Depressed"	"UI/buttonclick.wav"
				"PaintBackground"	"1"
				"PaintBorder"	"0"
				"DefaultFGColor_Override"	"{C_MENU}"
				"ArmedFGColor_Override"	"Menu_On_Hover"
				"DepressedFGColor_Override"	"Menu_On_Hover"
				"DefaultBGColor_Override"	"Toggle_Button_Lamp_On"
				"ArmedBGColor_Override"	"Menu_Hover_Background"
				"DepressedBGColor_Override"	"Menu_Hover_Background"
				"image_drawcolor"	"31 32 27 255"
				"image_armedcolor"	"233 247 196 255"
				"image_default"	"{WIN}bell"
				"image_armed"	"{WIN}bell"
				"image_selected"	"{WIN}bell"
				"SubImage"
				{{
					"ControlName"	"ImagePanel"
					"FieldName"	"SubImage"
					"XPos"	"{BELL_X}"
					"YPos"	"{(TAG_H - BELL) // 2}"
					"ZPos"	"1"
					"Wide"	"{BELL}"
					"Tall"	"{BELL}"
					"Visible"	"1"
					"Enabled"	"1"
					"MouseInputEnabled"	"0"
					"ScaleImage"	"1"
				}}
			}}
		}}'''

HEAD = ["// ==================================================================================================================================================",
        "// PAUSE MENU WINDOW, built by tools/build_menu_window.py from the jumphud-svelte mockup (the Header Bell layout, Inset Well panels).",
        "// Tune values there, or note hand edits before regenerating."]


def write(path, about, body):
    lines = HEAD + about + ["// " + "=" * 146, '"Resource/UI/MainMenuOverride.res"', "{", '\t"MainMenuOverride"', "\t{"]
    lines += body + ["\t}", "}"]
    (HUD / path).write_bytes(("\r\n".join(lines) + "\r\n").encode("utf-8"))


body = []
_write_panel(window, 2, body)
write("resource/ui/mainmenu_window.res",
      ["// Loaded by mainmenuoverride.res and scripts/hudlayout.res, after jh_mmoverride_casual.txt: mainmenuoverride_casual.res",
       "// changes a few keys here in Casual Mode. The notification tag is in mainmenu_window_tag.res."], body)
write("resource/ui/mainmenu_window_tag.res",
      ["// The notification tag in the window's title bar: TF2's Notifications_ShowButtonPanel. Loaded only by mainmenuoverride.res,",
       "// because hud_reloadscheme reapplying its %noticount% text shows \"%\" until the next notification change."],
      TAG.split("\n"))
write_hover_textures()
print(f"menu window: {W} x {H} at {X} {Y}; well {WELL_W} x {WELL_H}")
