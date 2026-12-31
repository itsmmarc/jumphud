# Builds settings-menu panels in the Dev Keys style (the jumphud-svelte mockup) and the aliases that log their state.
# Used by build_settings_test.py (and later the HUD Settings menu); it has no command line of its own.
#
# How a control works in TF2 (see the tf2-hud-editing skill, custom-controls.md):
# - Every panel is written complete, with its default (an empty logged file). Logged files only hold the keys that change,
#   and are #base'd before the complete file.
# - A click runs "engine <alias>; jh_reload_keepmenu". The alias rewrites one logged file, and the reload redraws the menu.
# - A selected key, a ticked box or an open control is an extra layer (an _On or _Open panel) whose visibility is logged.
# - Popovers are opened through one shared file, so only one is open at a time, and a restart closes it.
#
# Sizes are in the mockup's units (TF2's 480-tall proportional units). Tunable values are constants at the top, so a value
# found by testing in-game can be set here instead of in the generated file.
import os
import re
from pathlib import Path

HUD = Path(__file__).resolve().parent.parent

# JH_FORCE_HOVER=1 draws every click area as hovered (its hover image and border at rest), so one capture shows every
# hover style. tools/compare_hover.py uses it. Never commit a .res built with it.
FORCE_HOVER = os.environ.get("JH_FORCE_HOVER") == "1"

# ---------------------------------------------------------------------------------------------------------------------
# Tunable values
# ---------------------------------------------------------------------------------------------------------------------
ROW = 24                 # a setting's row
TILE = 72                # the background panels' size. Keys are a number of tiles wide, minus 2 on each side.
LABEL_X = 14             # a setting's label, from the left of the list
RIGHT = 6                # a control, from the right of the list
LAMP = 2                 # every lamp's thickness, like the hotbar's: a list item's on its left, a key's along its bottom
LAMP_HIDDEN = 0.8        # how much of a lamp along a control's bottom its bottom edge line covers (2 px at 1080p: about 0.9
                         # units). Bottom lamps are drawn this much taller, so LAMP units show above the edge. 0.8, because
                         # TF2 places the scaled textures so that it comes out at the same 4 px as the hotbar's lamps
                         # (measured with tools/compare_hover.py)
LAMP_ON_HIDDEN = 0.35    # the same for a selected key's lamp image (lamp_on), which lands differently: a whole-unit panel
EDGE_RGB = (17, 18, 14)  # Toggle_Button_Edge as it shows, for an edge drawn into a hover image
CHECK = 14               # a checkbox
ITEM = 20                # a list item in a popover
COLOR_TILE_W = 44        # a colour tile in a picker
COLOR_SWATCH_H = 17      # a colour tile's colour, under its 2 px top frame (the mockup's 16 + 2 px)
COLOR_BAR_H = 16         # a colour tile's name bar: a 10 label with 2 above and below, like the mockup's
SWATCH_W = 68            # a colour control
DROPDOWN_W = 140
GLYPH_CELL = 20
TAG_PAD = 3              # a tag's text inset

# Images (materials/vgui/, made by make_menu_textures.py)
IMG = "logos/jh/settings/"
BLANK = "logos/jh/blank"

# Scheme names (resource/scheme/*_scheme.res)
C_MENU = "Button_Panel_Background"
C_POPOVER = "Button_Popover_Background"
C_POPOVER_DIM = "Menu_Popover_Dim"   # over what's behind an open popover that a click closes
C_LINE = "Button_Panel_Divider"
C_TEXT = "Button_Icon"
C_LABEL = "Button_Panel_Heading"
C_EDGE = "Toggle_Button_Edge"
C_LAMP = "Toggle_Button_Lamp_On"
C_SELECTED = "Toggle_Button_Icon_On"
C_HOVER_TEXT = "Button_Hover_Text"
C_SECTION = "Menu_Section_Background"
C_CONTROL = "Menu_Control"
C_CHECK_OFF = "Menu_Check_Off"
C_LIT_TEXT = "Menu_Lit_Text"
C_DANGER = "Menu_Danger"
B_EDGE = "Toggle_Button_Edge"
B_BEVEL = "Toggle_Button_Bevel"
B_SUNKEN = "Button_Press"
B_SUNKEN_TOP = "Menu_Sunken_Top"     # the same without its left lines, for a cell with no edge
# Thin lines are borders (resource/scheme/borders_scheme.res, "HUD Settings menu"), so they're a pixel or two at any
# resolution, like the mockup's 1 px and 2 px lines. A 1-unit panel is 1.5 to 3 pixels.
B_EDGES = {"LTRB": "Toggle_Button_Edge", "LTR": "Menu_Edge_LTR", "LTB": "Menu_Edge_LTB", "LT": "Menu_Edge_LT"}
B_RAISED = "Menu_Raised"             # a key's highlight and shadow line, inside an edge on its top and bottom
B_RAISED_OPEN = "Menu_Raised_Open"   # the same for a key with no edge below it (a grid key above another)
B_RAISED_HOVER = "Menu_Raised_Hover"
B_BUTTON = "Menu_Button"             # a standalone key: its edge, highlight and shadow line
B_BUTTON_HOVER = "Menu_Button_Hover"
B_DANGER_HOVER = "Menu_Danger_Hover"
B_BUTTON_DOWN = "Menu_Button_Down"   # sunk in: open, or held
B_TILE = "Menu_Tile"                 # a radio tile's frame: 2 px on the top and sides, 1 px below
B_TILE_HOVER = "Menu_Tile_Hover"
B_TILE_ON = "Menu_Tile_Selected"
B_BAR = "Menu_Bar_Highlight"         # a tile's name bar: its highlight
B_BAR_SHADE = "Menu_Bar_Shade"       # and its shadow line, below the click
B_SWATCH = "Menu_Swatch"             # a colour control: outline and shading
B_SWATCH_OPEN = "Menu_Swatch_Open"
B_SWATCH_HOVER = "Menu_Swatch_Hover"  # on a panel 1 unit bigger all round, like the mockup's outline
B_SWATCH_SMALL = "Menu_Swatch_Small"  # a list item's swatch
B_CHECK = "Menu_Check"
B_LIT = "Menu_Lit"                   # a lit key (a confirm button)
B_LIT_RAISED = "Menu_Lit_Raised"     # its highlight and shadow line, inside its edge (raised_edge)
B_ITEM_HOVER = "Menu_Item_Hover"     # a list item's or glyph cell's highlight and shadow line
B_LINE_TOP = "Menu_Line_Top"
B_LINE_BOTTOM = "Menu_Line_Bottom"   # flush with what's below the panel
B_LINE_LEFT = "Menu_Line_Left"
B_HEADER = "Menu_Header"
B_SECTION_HEAD = "Menu_Section_Head"
B_SECTION_RECESS = "Menu_Section_Recess"
B_FOOTER_FRAME = "Menu_Footer_Frame"
B_COLUMN_LINE = "Menu_Column_Line"
B_PANELS_SHADOW = "Menu_Panels_Shadow"
B_GRID = {"frame": ("Menu_Grid_Frame_H", "Menu_Grid_Frame_V"), "section": ("Menu_Grid_Section_H", "Menu_Grid_Section_V")}
B_POPOVER_SHADOW = "Menu_Popover_Shadow"  # scalable_image borders
B_KEY_SHADOW = "Menu_Key_Shadow"


def round_border(bg, arc, small=False):
    """A rounded-corner mask (scalable_image border, made by make_menu_textures.py): the corners outside a 2-unit radius
    (1.5 if small) in the background colour bg ("Section", "Popover", "Header"), and the curved edge in arc ("Edge",
    "Control", "Lamp"). Drawn above a control, so its square corners look round."""
    return f"Menu_Round_{bg}_{arc}" + ("_Small" if small else "")


def vgui_color(rgb):
    """The scheme value that shows as rgb. TF2 draws a flat colour (a fill, a border line, text) as if it were gamma 2.2
    and shows it with the sRGB curve, so dark colours come out darker (31 shows as 25). Textures aren't affected."""
    def decode(c):
        return ((c + .055) / 1.055) ** 2.4 if c > .04045 else c / 12.92
    return tuple(round(255 * decode(v / 255) ** (1 / 2.2)) for v in rgb)
COLORS = ["White", "Tan", "Grey", "Black", "Maroon", "Red", "Salmon", "Orange", "Yellow", "Olive",
          "Green", "Forest", "Teal", "Cyan", "Blue", "Navy", "Purple", "Violet", "Pink", "Magenta"]

RELOAD = "jh_reload_keepmenu"
UNLOG = "console_unlog"
MAX_ALIAS_LINE = 500     # an alias command over 512 characters is cut off, so long logs are split into chained aliases
MAX_ALIAS_NAME = 31


# ---------------------------------------------------------------------------------------------------------------------
# Panels
# ---------------------------------------------------------------------------------------------------------------------
class Panel:
    """One .res block. keys are written in order. A value can be a list of (value, condition) pairs."""

    def __init__(self, name, control, x=0, y=0, w=0, h=0, z=0, visible=True, **keys):
        self.name = name
        self.parent = None
        self.children = []
        self.keys = {"ControlName": control, "FieldName": name, "XPos": x, "YPos": y, "ZPos": z, "Wide": w, "Tall": h,
                     "Visible": int(visible) if isinstance(visible, bool) else visible, "Enabled": 1}
        self.keys.update(keys)
        # "f0", "rs1" and the like are measured from the parent only with ProportionalToParent (otherwise the screen)
        if any(isinstance(v, str) and v[:1] in "frcps" for v in (x, y, w, h)):
            self.keys.setdefault("ProportionalToParent", 1)

    def add(self, *panels):
        for p in panels:
            if p is None:
                continue
            assert all(c.name != p.name for c in self.children), f"two panels named {p.name} in {self.name}"
            # in-game, a panel named like its parent got the child's settings (the test bed's Slider row, 2026-12-05)
            assert p.name not in self.path(), f"{p.name} is inside a panel with the same name: {'/'.join(self.path())}"
            p.parent = self
            self.children.append(p)
        return self

    def path(self):
        """Block names from MainMenuOverride down to this panel."""
        names, p = [], self
        while p:
            names.append(p.name)
            p = p.parent
        return names[::-1]

    def path_panels(self):
        """This panel and its parents, from the panel up."""
        out, p = [], self
        while p:
            out.append(p)
            p = p.parent
        return out

    def signal_level(self):
        """The number of parents up to MainMenuOverride: a button's ActionSignalLevel."""
        return len(self.path()) - 1


def text_width(text, weight, tall):
    """A text's width in units, in IBM Plex Sans Condensed (Regular, Medium or Bold) at a scheme font's tall. In TF2, tall
    is the font's cell height (ascent + descent), 1.31 em for this font."""
    from PIL import ImageFont
    font = ImageFont.truetype(str(HUD / f"resource/scheme/fonts/ibmplexsanscondensed-{weight.lower()}.ttf"), 100)
    ascent, descent = font.getmetrics()
    return round(font.getlength(text) / 100 * tall * 100 / (ascent + descent))


def wrap_lines(text, width, weight="Regular", tall=13):
    """How many lines text wraps to in a label with "wrap" "1" (word by word), Menu_Item (Regular, 13) by default."""
    lines, cur = 1, ""
    for word in text.split():
        trial = f"{cur} {word}".strip()
        if cur and text_width(trial, weight, tall) > width:
            lines, cur = lines + 1, word
        else:
            cur = trial
    return lines


def settings_block(name, **keys):
    """Settings for a panel the control makes itself (a CExScrollingEditablePanel's ScrollBar): no ControlName, or TF2
    would make a second one."""
    p = Panel(name, None)
    p.keys = dict(keys)
    return p


def child(panel, name):
    """A panel's child by name."""
    return next(c for c in panel.children if c.name == name)


def fill(name, x, y, w, h, z, color, **kw):
    return Panel(name, "EditablePanel", x, y, w, h, z, MouseInputEnabled=0, PaintBackground=1, BGColor_Override=color, **kw)


def box(name, x, y, w, h, z, **kw):
    """An invisible container. Mouse input stays on unless kw turns it off, so a layer can block hover on keys below it."""
    return Panel(name, "EditablePanel", x, y, w, h, z, **kw)


def bordered(name, x, y, w, h, z, border, **kw):
    return Panel(name, "EditablePanel", x, y, w, h, z, MouseInputEnabled=0, PaintBackground=0, PaintBorder=1, border=border,
                 **kw)


def rounded(w, h, z, bg="Section", arc="Edge", small=False, name="Round"):
    """A rounded-corner mask over a w x h control (round_border)."""
    return bordered(name, 0, 0, w, h, z, round_border(bg, arc, small))


def key_shadow(name, x, y, w, h, z):
    """The soft shadow under a raised button (the mockup's 0 1 1.5 black 35%), behind a key at (x, y). A scalable_image
    border on a panel 2 units bigger all round and 1 unit lower, so it shows around the key's bottom."""
    return bordered(name, x - 2, y - 1, w + 4, h + 4, z, B_KEY_SHADOW)


def grid_lines(name, x, y, w, h, z, kind, tile, right=None, top=0):
    """The thin gaps between the mockup's background panels (themes.css, .menu-frame and section): a dark line then a
    light one, every tile units, in a box that clips them. Vertical lines run from the right (right: the offset of one
    from the box's right edge) or from the left edge; horizontal ones from top."""
    h_border, v_border = B_GRID[kind]
    area = box(name, x, y, w, h, z, MouseInputEnabled=0)
    xs = sorted(range(w - right, -1, -tile)) if right is not None else list(range(0, w, tile))
    for i, lx in enumerate(xs):
        area.add(bordered(f"V{i}", lx, 0, 2, h, 1, v_border))
    for i, ly in enumerate(range(top, h, tile)):
        area.add(bordered(f"H{i}", 0, ly, w, 2, 1, h_border))
    return area


def image(name, x, y, w, h, z, img, **kw):
    return Panel(name, "ImagePanel", x, y, w, h, z, MouseInputEnabled=0, Image=img, ScaleImage=1, **kw)


def label(name, x, y, w, h, z, text, font, color, align="west", inset=0, **kw):
    assert not re.fullmatch(r"\s*[-+]?(\d+\.\d*|\.\d+)", str(text)), f"{name}: TF2 reads {text!r} as a float, and shows 6 decimals"
    keys = dict(MouseInputEnabled=0, Font=font, LabelText=vgui_text(text), TextAlignment=align, FGColor=color)
    if "&" in str(text) and "wrap" not in kw:
        # TF2 cuts off text with an & ("Clip & Res..."), however wide the label: TextImage::GetTextSize skips both
        # characters of "&&", but RecalculateEllipsesPosition counts one, and the label's draw width is the text's own
        # width. Wrapped text is never cut off, and one short line wraps to itself.
        keys["CenterWrap" if align == "center" else "Wrap"] = 1
    if inset:
        keys.update(Use_Proportional_Insets=1, TextInsetX=inset)
    keys.update(kw)
    return Panel(name, "CExLabel", x, y, w, h, z, **keys)


def vgui_text(text):
    """VGUI treats & as a hotkey marker and hides it, so a literal & is written &&."""
    return str(text).replace("&", "&&")


# Hover images with their lamp drawn in, made for each size that's used (written by write_hover_textures). A click
# button's hover image covers its own text, so the text is a label above it. Its border draws over the image (vgui
# paints a panel's border after its children), so hover outlines and highlights are border_armed lines.
_hover_textures = {}
# each builder writes its own folder (it empties it first, keeping only the sizes it uses): the test bed and hotbar
# use hover/, the HUD Settings menu hover_menu/
HOVER_DIR = "hover"
LAMP_DIM = (116, 151, 40, 255)     # the hover lamp: the lamp at 60% over the hover face, like the hotbar's list_hover
HOVER_EDGE = (169, 214, 74, 255)   # --color-dev-hover-edge: a hovered button's outline and lamp
DANGER_EDGE = (224, 112, 95, 255)  # Menu_Danger: a hovered danger key's outline
TILE_HOVER = (93, 124, 24)         # Menu_Tile_Hover: a hovered tile's frame
DANGER_LAMP = (224, 112, 95, 255)
HOVER_FACE = ((80, 84, 68, 255), (71, 87, 42, 255))     # --key-hover
DANGER_FACE = ((90, 67, 57, 255), (103, 51, 42, 255))   # --danger


def hover_image(kind, size):
    """kind and size:
    "key" (h): a key in a strip, the hover face with a 1.5-unit dim lamp along the bottom (the mockup's .menu-option),
    drawn LAMP_HIDDEN taller for the strip's bottom edge; "key_open" (h): the same for a key with no bottom edge
    "ring" ((w, h, danger)): a standalone key (.menu-button: a dropdown, Reset, Cancel, Close): the hover face, a lamp
    and an outline in the hover edge colour (red if danger), rounded by 2, see-through outside (ring_texture). The
    outline is in the image, not a border, so the corners are rounded, and the key's own edge and corners are below it
    "glyph" (h): a 2-unit dim lamp (.menu-glyph)
    "list" ((w, h, first[, danger])): a list item (.menu-item, list_texture): the hover face, a LAMP-unit dim lamp on the
    left, a 1 px highlight and a 1 px shadow line, on the 1080p pixel grid. first: the list's first item, whose top row
    shows; the others' top row is under the divider above them (list_dividers), so their highlight is a row lower.
    danger: the red face and lamp (the pause menu's Disconnect and Quit, .main-menu .menu-exit)
    "bar" ((w, h, bar_y, bar_h)): a radio tile: its frame's hover colour (top and sides, rounded) and its name bar's
    hover face and lamp, see-through elsewhere
    "outline" ((w, h)): a hover outline round a colour control, on a click 1 unit bigger all round, rounded by 3 like
    the mockup's outline round the 2-rounded control, and covering the control's own edge (outline_texture)
    "row" ((w, check_x, check_y, glow[, h])): a toggle row's hover gradient with its checkbox's hover ring drawn in at
    (check_x, check_y), see-through inside the ring (row_hover_texture). glow: also the ticked checkbox's glow. h: the
    row's height, if not ROW (a row with a note)
    "step" ((w, h, mark_x, mark_y, mark_h)): a step of a stepped slider: its 1-unit mark lit, see-through elsewhere"""
    if kind == "row":
        w, cx, cy, glow = size[:4]
        name = f"row_{w}x{cx}x{cy}" + ("_on" if glow else "") + (f"_h{size[4]}" if size[4:] else "")
    elif kind == "outline":
        name = f"outline_{size[0]}x{size[1]}"
    elif kind == "ring":
        name = f"{'danger' if size[2] else 'button'}_{size[0]}x{size[1]}" + ("" if size[3:4] in ((), (True,)) else "_noface")
    elif kind == "list":
        name = f"list_{size[0]}x{size[1]}" + ("_first" if size[2] else "") + ("_danger" if size[3:4] == (True,) else "")
    elif kind == "sel":
        w, h, lamp, part = size[:4]
        name = f"sel_{lamp}_{w}x{h}_{part}" + (f"_bar{size[4]}" if size[4:] else "")
    else:
        name = f"{kind}_{'x'.join(map(str, size)) if isinstance(size, tuple) else size}"
    _hover_textures[name] = (kind, size)
    return f"{IMG}{HOVER_DIR}/{name}"


def write_hover_textures():
    import shutil
    from vtf import MATERIALS, lerp, texture
    folder = MATERIALS / f"logos/jh/settings/{HOVER_DIR}"
    shutil.rmtree(folder, ignore_errors=True)  # only the sizes still used
    # Every lamp shows LAMP units, like the hotbar's. Lamps along a bottom edge are LAMP_HIDDEN taller, since the edge
    # covers that much. A glyph cell and a grid key above another have no bottom edge.
    lamps = {"key": (LAMP + LAMP_HIDDEN, LAMP_DIM), "key_open": (LAMP, LAMP_DIM), "glyph": (LAMP, LAMP_DIM)}
    for name, (kind, size) in sorted(_hover_textures.items()):
        top, bottom = DANGER_FACE if kind == "danger" else HOVER_FACE
        if kind == "row":
            w, h, rows, what = row_hover_texture(*size)
        elif kind == "ring":
            w, h, rows, what = ring_texture(*size)
        elif kind == "outline":
            w, h, rows, what = outline_texture(*size)
        elif kind == "bar":
            w_u, h_u, bar_y, bar_h = size
            w, h = _pow2(w_u), _pow2(h_u)
            clear = (0, 0, 0, 0)
            rows = []
            for py in range(h):
                uy = (py + 0.5) * h_u / h
                # the frame's bottom edge, drawn in since the image covers the frame: 1 unit, about its 2 px line
                lamp_top = bar_y + bar_h - LAMP - 1
                if uy < bar_y:
                    row = [clear] * w
                elif uy >= h_u - 1:
                    row = [(*EDGE_RGB, 255)] * w
                elif uy >= lamp_top:
                    row = [LAMP_DIM] * w
                else:
                    row = [lerp(top, bottom, (uy - bar_y) / max(lamp_top - bar_y, 1))] * w
                # the frame's hover colour on its top and sides, rounded by 2 like the tile (its bottom stays the edge)
                if uy < h_u - 2:
                    row = list(row)
                    for px in range(w):
                        ux = (px + 0.5) * w_u / w
                        cover = sum(-1 <= rounded_sdf(ux + (sx - 0.5) * w_u / w / 2, uy + (sy - 0.5) * h_u / h / 2,
                                                      0, 0, w_u, h_u, 2) <= 0 for sx in range(2) for sy in range(2)) / 4
                        if cover:
                            r, g, b = TILE_HOVER
                            if rounded_sdf(ux, uy, 0, 0, w_u, h_u, 2) > 0 or row[px][3] == 0:
                                row[px] = (r, g, b, round(255 * cover))
                            else:
                                row[px] = tuple(round(c * cover + o * (1 - cover)) for c, o in zip((r, g, b), row[px][:3])) + (255,)
                rows.append(row)
            what = (f"a radio tile {w_u} x {h_u} units: its frame's hover colour on the top and sides (rounded), and its "
                    f"name bar's hover face and lamp; see-through elsewhere")
        elif kind == "list":
            w, h, rows, what = list_texture(*size)
        elif kind == "sel":
            w, h, rows, what = selected_texture(*size)
        elif kind == "step":
            w_u, h_u, mx, my, mh = size
            w, h = _pow2(w_u), _pow2(h_u)
            rows = [[LAMP_ON_RGB if mx <= (px + 0.5) * w_u / w <= mx + 1 and my <= (py + 0.5) * h_u / h <= my + mh
                     else (*LAMP_ON_RGB[:3], 0) for px in range(w)] for py in range(h)]
            what = f"a step of a stepped slider, {w_u} x {h_u} units: its mark lit"
        else:
            units, lamp = lamps[kind]
            w, h = 4, 64
            lamp_px = round(units / size * h)
            rows = [[lamp] * w if y >= h - lamp_px else [lerp(top, bottom, y / (h - 1 - lamp_px))] * w for y in range(h)]
            what = f"a key {size} units tall: the {'danger' if kind == 'danger' else 'hover'} face with a {units}-unit lamp"
        texture(name, w, h, rows, f"HUD Settings menu (made by tools/menu_kit.py): {what}. Scaled.",
                folder=f"logos/jh/settings/{HOVER_DIR}")


def rounded_sdf(ux, uy, x0, y0, x1, y1, radius):
    """Signed distance from (ux, uy) to a rounded rectangle, in units (negative inside)."""
    import math
    qx = max(x0 + radius - ux, ux - (x1 - radius), 0)
    qy = max(y0 + radius - uy, uy - (y1 - radius), 0)
    if qx or qy:
        return math.hypot(qx, qy) - radius
    return max(x0 - ux, ux - x1, y0 - uy, uy - y1)


def ring_texture(w_u, h_u, danger, with_face=True):
    """A standalone key's hover image (hover_image "ring"), drawn on the key's 1080p pixel grid so its lines are crisp
    there: a 2 px outline in the hover edge colour (red if danger), rounded by 2 units, a 1 px highlight inside its top,
    the hover face and a LAMP-unit lamp (the outline's bottom included), see-through outside the rounded corners.
    with_face=False leaves the face see-through, for a button that has text: its image is a child panel drawn over its
    text, so the face is its hover background colour instead (text_click_ring)."""
    face = DANGER_FACE if danger else HOVER_FACE
    edge = DANGER_EDGE if danger else HOVER_EDGE
    lamp = DANGER_LAMP if danger else HOVER_EDGE
    bevel = (116, 97, 89, 255) if danger else (108, 111, 98, 255)   # Menu_Danger_Bevel, Menu_Hover_Bevel as they show
    from vtf import lerp
    scale = 2.25
    wp, hp = int(w_u * scale), int(h_u * scale)       # the panel in pixels at 1080p
    radius, line, lamp_px = 2 * scale, 2, round(LAMP * scale)
    n = 4
    design = []
    for py in range(hp):
        row = []
        for px in range(wp):
            acc, inside = [0.0, 0.0, 0.0], 0
            for sy in range(n):
                for sx in range(n):
                    ux, uy = px + (sx + 0.5) / n, py + (sy + 0.5) / n
                    d = rounded_sdf(ux, uy, 0, 0, wp, hp, radius)
                    if d > 0:
                        continue
                    if not with_face and d < -line and py < hp - lamp_px and py != line:
                        continue
                    inside += 1
                    if d >= -line:
                        c = edge
                    elif py >= hp - lamp_px:
                        c = lamp
                    elif py == line:
                        c = bevel
                    else:
                        c = lerp(face[0], face[1], py / hp)
                    acc = [a + v for a, v in zip(acc, c[:3])]
            row.append(tuple(round(a / inside) for a in acc) + (round(255 * inside / n / n),) if inside else (0, 0, 0, 0))
        design.append(row)
    # at least 1.6 texels a pixel, so filtering at each pixel's centre picks its own colour
    w, h, rows = _pixel_texture(design, wp, hp)
    return w, h, rows, (f"a {'danger ' if danger else ''}key {w_u} x {h_u} units, hovered, drawn for its {wp} x {hp} px "
                        f"at 1080p: a 2 px outline rounded by 2 units, a 1 px highlight, the hover face and a {LAMP}-unit lamp")


def _pixel_texture(design, wp, hp):
    """A texture for a design drawn on a panel's 1080p pixel grid (wp x hp): at least 1.6 texels a pixel, so filtering
    at each pixel's centre picks its own colour and 1 px lines stay crisp there. A direction it doesn't change in is 4
    texels (a list item's lamp only changes across, a key face only down), which keeps the files small."""
    w, h = 16, 16
    while w < wp * 1.6 and w < 512:
        w *= 2
    while h < hp * 1.6 and h < 512:
        h *= 2
    if all(row == design[0] for row in design):
        h = 4
    if all(len(set(row)) == 1 for row in design):
        w = 4
    return w, h, [[design[int((y + 0.5) * hp / h)][int((x + 0.5) * wp / w)] for x in range(w)] for y in range(h)]


def list_texture(w_u, h_u, first, danger=False):
    """A hovered list item (hover_image "list"), like the mockup's .menu-item:hover: the hover face, the dim lamp on the
    left (LAMP units, over everything), a 1 px highlight and a 1 px shadow line at the bottom (--raised). danger: the red
    face and full-strength red lamp (.menu-exit)."""
    from vtf import lerp
    wp, hp = int(w_u * 2.25), int(h_u * 2.25)
    lamp_px = round(LAMP * 2.25)
    top = 0 if first else 1
    face, lamp = (DANGER_FACE, DANGER_LAMP) if danger else (HOVER_FACE, LAMP_DIM)
    bevel = (116, 97, 89, 255) if danger else (108, 111, 98, 255)   # Menu_Danger_Bevel, Menu_Hover_Bevel as they show
    shade = tuple(round(c * 0.7) for c in face[1][:3]) + (255,)   # black 30% over the face
    design = []
    for py in range(hp):
        if py == top:
            c = bevel
        elif py == hp - 1:
            c = shade
        else:
            c = lerp(face[0], face[1], py / hp)
        design.append([lamp if px < lamp_px else c for px in range(wp)])
    w, h, rows = _pixel_texture(design, wp, hp)
    return w, h, rows, (f"a list item {w_u} x {h_u} units ({wp} x {hp} px at 1080p), hovered: the hover face, a {LAMP}-unit "
                        f"lamp on the left, a 1 px highlight on row {top} and a 1 px shadow line")


LAMP_ON_RGB = (143, 195, 31, 255)        # Toggle_Button_Lamp_On as it shows
KEY_DOWN = ((22, 23, 18, 255), (35, 36, 30, 255))   # --key-down


HOVER_TINT = (139, 194, 32)               # the hotbar's hover gradient (logos/jh/hotbar/hover): the lamp colour,
HOVER_TINT_ALPHA = 51                     # see-through at the top, 20% at the bottom


def selected_texture(w_u, h_u, lamp, part, bar_top=0):
    """A selected option's face (hover_image "sel"). part: "face" (the sunk gradient and its lamp), "face_only", "lamp"
    (only the lamp, see-through elsewhere) or "lit" (hovered, like the hotbar's selected toggles: its green gradient,
    see-through at the top, and the brighter lamp). "lamp" and "lit" are the image of the button that holds the text,
    since a CExImageButton's image is a child panel drawn over its text. lamp: "bottom_edge" (along a bottom edge line,
    which covers LAMP_HIDDEN of it, like the hover image "key"), "bottom" (no edge: a glyph cell) or "left" (a list item,
    drawn on its 1080p pixel grid). bar_top: the units above the selected part that stay see-through (a tile's image or
    colour, when the button covers the whole tile)."""
    from vtf import lerp
    clear = (0, 0, 0, 0)
    colour = HOVER_EDGE if part == "lit" else LAMP_ON_RGB if part in ("face", "lamp") else None

    def under(t):          # what's under the lamp at t (0 top, 1 bottom of the selected part)
        if part == "lit":
            return (*HOVER_TINT, round(HOVER_TINT_ALPHA * t))
        return clear if part == "lamp" else lerp(KEY_DOWN[0], KEY_DOWN[1], t)

    if lamp == "left":
        wp, hp = int(w_u * 2.25), int(h_u * 2.25)
        lamp_px = round(LAMP * 2.25)
        design = [[colour if colour and px < lamp_px else under(py / hp) for px in range(wp)] for py in range(hp)]
        w, h, rows = _pixel_texture(design, wp, hp)
    else:
        units = LAMP + LAMP_HIDDEN if lamp == "bottom_edge" else LAMP
        w, h = 4, 128 if bar_top else 64
        lamp_px = round(units / h_u * h)
        top_px = round(bar_top / h_u * h)
        rows = [[clear] * w if y < top_px else [colour] * w if colour and y >= h - lamp_px else
                [under((y - top_px) / max(h - 1 - lamp_px - top_px, 1))] * w for y in range(h)]
    return w, h, rows, f"a selected option {w_u} x {h_u} units ({lamp} lamp" + (f", {bar_top} clear above" if bar_top else "") + f"): {part}"


def selected_button(name, x, y, w, h, z, text, font, lamp, visible=True, align="center", inset=0, command="", size=None,
                    bar=None, shadow=B_SUNKEN, **kw):
    """A selected option: a box holding its face (the sunk gradient with the lamp drawn in) and a button over it with its
    text, the inner shadow as its border, and while hovered the hotbar's selected-toggle hover: a green gradient, a
    brighter lamp and the hover text colour. command: what clicking it does (closing its popover; nothing in a strip). It
    takes the mouse, so the option under it doesn't light up. The box's .text is the button (whose LabelText a log can
    change).
    shadow: the button's inner shadow (not for a list item or a tile, which have their own).
    bar: (bar_y, bar_h) for a tile, whose name bar is the selected part: the button covers the whole tile, so hovering its
    image or colour lights it too. Its text is moved down to the bar's middle (TextInsetY), and the inner shadow is a
    panel on the bar."""
    sw, sh = size or (w, h)            # its size in units, when w and h are f values
    tw = sw if lamp == "left" else 0
    # A list item's lamp is above its inner shadow and a key's below it (the button's border, drawn over its image)
    left = lamp == "left"
    by, bh = bar or (0, sh)
    # the button's top: 0 or 1, whichever puts the bar's middle a whole number of units below the button's
    top = (sh % 2) if bar else 0
    face = hover_image("sel", (tw, bh, lamp, "face_only" if left else "face"))
    lit = hover_image("sel", (tw, sh - top, lamp, "lit") + ((by - top,) if bar else ()))
    rest = hover_image("sel", (tw, sh, lamp, "lamp")) if left else BLANK
    cmd = f"engine {command}; {RELOAD}" if command else ""
    hover_text = C_HOVER_TEXT
    own_shadow = left or bar
    b = Panel("Click", "CExImageButton", 0, top, "f0", f"f{top}" if top else "f0", 2, Font=font, LabelText=vgui_text(text),
              TextAlignment=align,
              Command=cmd, ActionSignalLevel="AUTO", Sound_Depressed="", PaintBackground=0, PaintBorder=1,
              FGColor=hover_text if FORCE_HOVER else C_SELECTED,
              DefaultFGColor_Override=hover_text if FORCE_HOVER else C_SELECTED,
              ArmedFGColor_Override=hover_text, DepressedFGColor_Override=hover_text, SelectedFGColor_Override=hover_text,
              DefaultBGColor_Override="Blank", ArmedBGColor_Override="Blank", DepressedBGColor_Override="Blank",
              SelectedBGColor_Override="Blank", image_drawcolor="255 255 255 255", image_armedcolor="255 255 255 255",
              image_default=lit if FORCE_HOVER else rest, image_armed=lit, image_selected=lit,
              **({} if own_shadow else dict(border_default=shadow, border_armed=shadow, border_selected=shadow)))
    if "&" in str(text):
        # a button's text is cut off at an & like a label's (see label()), and wrapping fixes it the same way
        b.keys["CenterWrap" if align == "center" else "Wrap"] = 1
    # Always set: a button's own inset is 6 units, which text wider than the rest gets clipped to. Centred text (a
    # crosshair glyph) then sits too far right
    b.keys.update(Use_Proportional_Insets=1, TextInsetX=inset)
    if bar:
        b.keys["TextInsetY"] = (by + bh // 2) - (sh + top) // 2
        assert (2 * by + bh) - (sh + top) == 2 * b.keys["TextInsetY"], (bar, sh)
    b.add(Panel("SubImage", "ImagePanel", 0, 0, "f0", "f0", -1, MouseInputEnabled=0, ScaleImage=1, ProportionalToParent=1))
    k = box(name, x, y, w, h, z, visible=visible, **kw)
    k.add(image("Face", 0, by, "f0", bh, 0, face) if bar else image("Face", 0, 0, "f0", "f0", 0, face), b)
    if left:
        k.add(bordered("Shadow", 0, 0, "f0", "f0", 1, B_SUNKEN))
    elif bar:
        k.add(bordered("Shadow", 0, by, "f0", bh, 1, B_SUNKEN))
    k.text = b
    return k


def list_dividers(x, y, w, count, z, pitch=ITEM):
    """The 1 px lines between a list's items (the mockup's gap-px over the popover): a divider image at the top of each
    item after the first, above the items (so a hovered or selected item keeps them). One unit tall, popover-coloured in
    its top half, so it's 1 px at 1080p. Items must be a whole number of pixels apart (ITEM is 45 px)."""
    return [image(f"Divider{i}", x, y + i * pitch, w, 1, z, IMG + "divider") for i in range(1, count)]


def outline_texture(w_u, h_u):
    """A hover outline (hover_image "outline"): 2 units of the hover edge colour just inside the w_u x h_u image, rounded
    by 3 outside, clear elsewhere. The outer unit is the mockup's outline, the inner one covers the control's own edge
    (one border line, 2 px at 1080p), which the mockup also turns the hover colour."""
    w, h = _pow2(w_u * 1.5), _pow2(h_u * 1.5)
    n, rows = 4, []
    for py in range(h):
        row = []
        for px in range(w):
            cover = 0
            for sy in range(n):
                for sx in range(n):
                    ux, uy = (px + (sx + 0.5) / n) * w_u / w, (py + (sy + 0.5) / n) * h_u / h
                    if -2 <= rounded_sdf(ux, uy, 0, 0, w_u, h_u, 3) <= 0:
                        cover += 1
            row.append((*HOVER_EDGE[:3], round(255 * cover / (n * n))))
        rows.append(row)
    return w, h, rows, f"a colour control's hover outline, {w_u} x {h_u} units: 2 units wide, rounded by 3"


def row_hover_texture(w_u, cx, cy, glow, h_u=ROW):
    """A toggle row's hover image (w_u x h_u units, ROW unless the row has a note): the row hover gradient (make_menu_textures' row_hover) with the
    checkbox's ring in the hover edge colour, about 2 screen pixels wide at 1080p and rounded by 1.5 like the checkbox,
    and clear inside the ring, so the checkbox below shows through. Like the mockup's .menu-row:hover .menu-check. A
    button has one hover image, so the ring is drawn into it; the checkbox's own layers are below the click area.
    glow: the ticked checkbox's soft glow around the ring (check_glow), which the image would otherwise cover."""
    import math
    from make_menu_textures import LAMP as LAMP_RGB
    w, h = 1024, 64 if h_u <= ROW else 128   # a row with a note is twice as tall, so its ring stays as sharp
    # TF2 snaps the checkbox's panels to whole pixels, and the ticked one (nested in its glow panel) comes out a pixel
    # narrower than the unticked one. Measured at 1080p with tools/compare_hover.py, a 2 px ring moved half a pixel up
    # and left covers both boxes' own edge lines. (The mockup's ring is 1 px.)
    pixel = 1 / 2.25
    line, radius = 2 * pixel, 1.5
    x0, y0, x1, y1 = (v - pixel / 2 for v in (cx, cy, cx + CHECK, cy + CHECK))

    def sdf(ux, uy):  # signed distance to the checkbox's rounded rectangle, in units (negative inside)
        qx = max(x0 + radius - ux, ux - (x1 - radius), 0)
        qy = max(y0 + radius - uy, uy - (y1 - radius), 0)
        inside = min(max(x0 + radius - ux, ux - (x1 - radius)), 0) + min(max(y0 + radius - uy, uy - (y1 - radius)), 0)
        if qx or qy:
            return math.hypot(qx, qy) - radius
        return max(x0 - ux, ux - x1, y0 - uy, uy - y1)

    def glow_alpha(ux, uy):  # check_glow: the 14-unit box blurred by 2 units, lamp colour at 70/255
        cover = lambda p, a, b: 0.5 * (math.erf((p - a) / (2 * math.sqrt(2))) - math.erf((p - b) / (2 * math.sqrt(2))))
        return 70 / 255 * cover(ux, x0, x1) * cover(uy, y0, y1)

    # The gradient is see-through, so the grid lines under the row show. TF2 blends see-through colours in linear
    # light, so each texel's colour and alpha are solved so that, blended over the section background in linear light,
    # they give the old opaque colour exactly: section_bg brightening to tint (16% lamp, mixed in sRGB) on the right,
    # with the glow mixed over that in sRGB too. Alpha climbs to ALPHA at the right with a dark green to match: a high
    # alpha gives many more 8-bit alpha steps than a faint lamp colour would (that banded badly), but also dims what's
    # under the row by that much. A light dither breaks up the bands left over.
    import random
    section_bg = (40, 41, 34)
    tint = tuple(b * 0.84 + l * 0.16 for b, l in zip(section_bg, LAMP_RGB))
    ALPHA, DITHER = 0.3, 3  # the alpha at the right; the dither's reach in alpha levels (about one screen level)
    lin = lambda c: (c / 255 / 12.92) if c <= 0.04045 * 255 else ((c / 255 + 0.055) / 1.055) ** 2.4
    srgb = lambda v: 255 * (12.92 * v if v <= 0.0031308 else 1.055 * v ** (1 / 2.4) - 0.055)
    bg_lin = [lin(c) for c in section_bg]

    def solve(ux, uy):  # (rgb, alpha) over the section background for the texel at ux, uy
        t = max(ux / w_u, 0.5 / w)
        target = [b + (c - b) * t for b, c in zip(section_bg, tint)]
        if glow:
            g = glow_alpha(ux, uy)
            target = [c * (1 - g) + l * g for c, l in zip(target, LAMP_RGB)]
        delta = [lin(c) - b for c, b in zip(target, bg_lin)]
        need = max(d / (1 - b) if d > 0 else -d / b for d, b in zip(delta, bg_lin))  # the least alpha that fits
        a = max(ALPHA * t, need)
        rgb = tuple(min(max(srgb(min(max(b + d / a, 0), 1)), 0), 255) for d, b in zip(delta, bg_lin))
        return rgb, a

    rand = random.Random(1)
    n = 4  # samples per texel and axis, for the ring's edge
    rows = []
    for py in range(h):
        row = []
        uy_c = (py + 0.5) * h_u / h
        for px in range(w):
            ux_c = (px + 0.5) * w_u / w
            ring = grad = 0
            for sy in range(n):
                for sx in range(n):
                    d = sdf((px + (sx + 0.5) / n) * w_u / w, (py + (sy + 0.5) / n) * h_u / h)
                    if d < -line:
                        continue  # inside the ring: clear
                    if d <= 0:
                        ring += 1
                    else:
                        grad += 1
            rgb, a = solve(ux_c, uy_c)
            if not ring:
                # triangular dither, smaller where the alpha is near 0 so it doesn't only ever brighten there
                a = a * 255 + (rand.random() + rand.random() - 1) * min(DITHER, a * 255)
                row.append(tuple(round(c) for c in rgb) + (min(max(round(a), 0), 255),) if grad == n * n
                           else tuple(round(c) for c in rgb) + (min(max(round(a * grad / (n * n)), 0), 255),))
                continue
            # the ring's edge: the opaque ring and the see-through gradient by coverage (premultiplied)
            wr, wg = ring / (n * n), grad / (n * n) * a
            total = wr + wg
            row.append(tuple(round((e * wr + c * wg) / total) for e, c in zip(HOVER_EDGE[:3], rgb))
                       + (round(total * 255),))
        rows.append(row)
    what = (f"a toggle row {w_u} units wide: the row hover gradient with the checkbox's hover ring at {cx},{cy}"
            + (" and the ticked checkbox's glow" if glow else "") + ", clear inside the ring")
    return w, h, rows, what


def _pow2(units):
    """A texture size of at least 3 pixels a unit."""
    n = 16
    while n < units * 3 and n < 512:
        n *= 2
    return n


def click(name, x, y, w, h, z, command, image=None, border=None, armed=None, down=B_SUNKEN, reload=True, visible=True,
          pressed=True, dim=None, **kw):
    """The click area on top of a control, see-through until hovered. With an image (a hover_image, its lamp drawn in)
    it's an image button like the hotbar's; it has no text, so labels go above it with mouse input off. border, armed and
    down are its borders at rest, hovered and held (drawn over the image). pressed=False keeps it see-through and silent
    while held, for a full-screen Catch. dim: a colour it paints at rest, hovered and held alike (a popover's Catch dims
    what's behind it with C_POPOVER_DIM)."""
    cmd = f"engine {command}; {RELOAD}" if command and reload else (f"engine {command}" if command else "")
    held = dim or ("Button_Press_Background" if pressed and image else "Blank")
    p = Panel(name, "CExImageButton" if image else "CExButton", x, y, w, h, z, visible,
              Font="Menu_Option", LabelText="", Command=cmd, ActionSignalLevel="AUTO",
              Sound_Depressed="UI/buttonclick.wav" if pressed else "", PaintBackground=1, PaintBorder=1,
              FGColor="Blank", DefaultFGColor_Override="Blank", ArmedFGColor_Override="Blank",
              DepressedFGColor_Override="Blank", SelectedFGColor_Override="Blank",
              DefaultBGColor_Override=dim or "Blank", ArmedBGColor_Override=dim or "Blank",
              DepressedBGColor_Override=held, SelectedBGColor_Override=held,
              border_default=border or "NoBorder", border_armed=armed or border or "NoBorder",
              border_selected=(down if pressed and down else armed or border or "NoBorder"), **kw)
    if FORCE_HOVER and (image or armed):
        p.keys["border_default"] = armed or border or "NoBorder"
    if image:
        p.keys.update(image_drawcolor="255 255 255 255", image_armedcolor="255 255 255 255",
                      image_default=image if FORCE_HOVER else BLANK, image_armed=image, image_selected=BLANK)
        p.add(Panel("SubImage", "ImagePanel", 0, 0, "f0", "f0", -1, MouseInputEnabled=0, ScaleImage=1,
                    ProportionalToParent=1))
    return p


def lamp_bar(name, w, h, z, x=0, y=0, edge=True):
    """A selected key's lamp along the bottom of the w x h area at (x, y): LAMP units showing. edge: the area has a
    bottom edge line, which covers LAMP_HIDDEN of it, so it's that much taller. A glyph cell and a grid key above another
    have none."""
    if not edge:
        return fill(name, x, y + h - LAMP, w, LAMP, z, C_LAMP)
    # a fill can only be a whole number of units tall, so it's an image 1 unit taller, lamp-coloured for its bottom
    # LAMP + LAMP_ON_HIDDEN (lamp_on, made by make_menu_textures.py from these constants)
    return image(name, x, y + h - LAMP - 1, w, LAMP + 1, z, IMG + "lamp_on")


def key_text(name, w, h, z, text, font, color, align="center", inset=0):
    return label(name, 0, 0, w, h, z, text, font, color, align, inset)


def key(name, x, y, w, h, z, text, command, font="Menu_Option", selected=False, align="center", inset=0, kind="option",
        edges="LTRB", round_bg=None, wide=None, tall=None):
    """A raised key with a label. kind:
    "option": a key in a strip (segments, grid). Its edges (B_EDGES) are drawn above every layer; its neighbours draw
    the edges it leaves out. Hovering lights a dim lamp; its On layer is the selected look: sunk in, lit lamp, selected
    text. The On layer takes the mouse, so a selected key doesn't light up on hover.
    "button" or "danger": a standalone key with its own edge. Hovering outlines it in the hover colour (red for danger).
    "glyph": flat until hovered (a crosshair cell), with 2-unit lamps.
    round_bg: rounds its corners (round_border) over that background.
    wide, tall: the key's own size as an "f" value (to its parent's right or bottom edge), for the last key of a strip:
    positions snap to whole pixels, so a key 70 units wide at 142 can end a pixel short of a strip 212 wide. Its layers
    fill it (f0)."""
    k = box(name, x, y, wide or w, tall or h, z)
    F = "f0"
    if kind != "glyph":
        k.add(image("Face", 0, 0, F, F, 1, IMG + "key"))
    if kind == "option":
        # a key with no bottom edge (a grid key above another) has nothing covering its lamp
        c = click("Click", 0, 0, F, F, 10, command, hover_image("key" if "B" in edges else "key_open", h),
                  border=B_RAISED if "B" in edges else B_RAISED_OPEN, armed=B_RAISED_HOVER)
    elif kind == "glyph":
        # only the highlight: B_ITEM_HOVER's shadow line would cover the lamp's bottom line (the mockup's lamp is above it)
        c = click("Click", 0, 0, F, F, 10, command, hover_image("glyph", h), armed=B_RAISED_HOVER)
    else:
        # the edge and corners are below the click, so the hover image's rounded outline isn't cut by them. Its hover
        # highlight is in the image too (a border line would be 2 px and cover the outline)
        c = click("Click", 0, 0, F, F, 10, command, hover_image("ring", (w, h, kind == "danger")), down=B_BUTTON_DOWN)
        k.add(*raised_edge(B_RAISED))
        if round_bg:
            k.add(rounded(w, h, 9, round_bg))
            round_bg = None
    k.add(c, key_text("Text", F, F, 11, text, font, C_TEXT, align, inset))
    if kind == "option":
        # the selected look: one button (selected()), which takes the mouse so the key under it doesn't light up
        k.add(selected_button("On", 0, 0, F, F, 12, text, font, "bottom_edge" if "B" in edges else "bottom", visible=selected,
                       align=align, inset=inset, size=(w, h)))
    if kind == "option":
        k.add(bordered("Edge", 0, 0, F, F, 13, B_EDGES[edges]))
    if round_bg:
        k.add(rounded(F, F, 14, round_bg))
    return k


def raised_edge(raised, z=7):
    """A standalone key's highlight and shadow line (raised: B_RAISED, or B_LIT_RAISED for a lit key), and its edge
    above them, like a key in a strip. A border line is 2 px at 1080p and the next one overlaps it by 1, so a highlight
    only shows 1 px when the edge covers its first row (one border with both would show a 1 px edge and 2 px highlight)."""
    return bordered("Raise", 0, 0, "f0", "f0", z, raised), bordered("Edge", 0, 0, "f0", "f0", z + 1, B_EDGE)


def list_item(name, x, y, w, h, z, text, command, selected=False, inset=5, first=False, close=""):
    """An item in a popover's list (the mockup's .menu-item, as in its save/tele lists): the menu's dark background, the
    hover face with a dim lamp on the left while hovered (list_texture), and while selected sunk in with a lit lamp and
    the selected text colour. first: the list's first item (no divider above it, see list_dividers). close: the command
    that closes its popover (clicking the selected item)."""
    k = box(name, x, y, w, h, z)
    c = click("Click", 0, 0, w, h, 1, command, hover_image("list", (w, h, first)))
    k.add(fill("Bg", 0, 0, w, h, 0, C_MENU), c, label("Text", 0, 0, w, h, 2, text, "Menu_Item", C_TEXT, "west", inset))
    # the selected look (selected()): clicking it closes its popover
    return k.add(selected_button("On", 0, 0, w, h, 3, text, "Menu_Item", "left", visible=selected, align="west", inset=inset,
                          command=close))


def tracks(count, size):
    """The sizes of keys that share a control: the lines between them are on the background tiles' edges, so the first
    and last are 2 smaller (SettingRow.svelte, trackSizes)."""
    return [size - 2 if i in (0, count - 1) else size for i in range(count)]


def spans(sizes):
    """(start, width) of each key in a strip with a 1-unit edge around it and between keys."""
    out, start = [], 0
    for i, size in enumerate(sizes):
        width = size - 1 - (1 if i == len(sizes) - 1 else 0)
        out.append((start + 1, width))
        start += size
    return out


# ---------------------------------------------------------------------------------------------------------------------
# Logged files
# ---------------------------------------------------------------------------------------------------------------------
class LogFile:
    """One file in tf/cfg/jumphud/, written by aliases. Each value is a list of (panel, key, value) changes; an empty list
    clears the file (the default)."""

    all = []

    def __init__(self, name):
        assert len(name) + len("_clear") <= MAX_ALIAS_NAME, name
        self.name = name
        self.values = {}
        LogFile.all.append(self)

    def value(self, alias, changes):
        assert len(alias) <= MAX_ALIAS_NAME - 3, alias  # room for a _c2 chain suffix
        self.values[alias] = changes
        return alias


def kv_echoes(changes):
    """The echo words for a logged file: one word per echo, braces attached, a space only between a key and its value."""
    tree = {}
    for panel, k, v in changes:
        node = tree
        for name in panel.path():
            node = node.setdefault(name, {})
        node[k] = str(v)
    words, current = [], "X{"
    after_value = False  # a value can't run into the next name, so a value followed by a name gets its own echo

    def walk(node):
        nonlocal current, after_value
        for k, v in node.items():
            if after_value:
                words.append(current)
                current, after_value = "", False
            if isinstance(v, dict):
                current += k + "{"
                walk(v)
                current += "}"
                after_value = False
            else:
                assert " " not in v and ";" not in v and '"' not in v, v
                words.append(current + k)
                current, after_value = v, True

    walk(tree)
    words.append(current + "}")
    return words


# Panels written to their own file (split_panel): id(panel) -> the #base path from tf/cfg/jumphud/. A logged value that
# shows one (Visible 1) also #bases its file, so the game only reads the open section.
SPLITS = {}


def split_panel(panel, path, base):
    """Moves panel out of its parent's block into its own file (path, written by write_split), leaving a hidden stub:
    TF2 keeps a panel it made once, with its last settings, after its block stops loading, so the stub hides it. The
    panel keeps its parent, so its path and ActionSignalLevel stay the same. base: the #base path from tf/cfg/jumphud/."""
    parent = panel.parent
    stub = Panel(panel.name, panel.keys["ControlName"], visible=False)
    stub.keys = {"ControlName": panel.keys["ControlName"], "Visible": 0}
    stub.parent = parent
    parent.children[parent.children.index(panel)] = stub
    SPLITS[id(panel)] = base
    return panel, path


def write_split(panel, path, header):
    """A split panel's file: its parents as blocks with no keys (a #based file's keys outrank the menu's, so they only
    name the way down), then the panel itself."""
    lines = [f"// {line}" if line else "//" for line in header] + [f'"{Path(path).name}"', "{"]
    names = panel.path()[:-1]
    for d, n in enumerate(names, 1):
        lines += ["\t" * d + f'"{n}"', "\t" * d + "{"]
    _write_panel(panel, len(names) + 1, lines)
    for d in range(len(names), 0, -1):
        lines.append("\t" * d + "}")
    lines.append("}")
    Path(path).write_bytes(("\r\n".join(lines) + "\r\n").encode("utf-8"))


def aliases(log):
    """The alias lines for a logged file: _clear, _log, and one alias per value. Long logs are chained. A value that
    shows a split panel starts with a #base line for its file."""
    lines = [f'alias {log.name}_clear "sixense_clear_bindings; sixense_write_bindings jumphud/{log.name}.txt"',
             f'alias {log.name}_log "con_logfile cfg/jumphud/{log.name}.txt"']
    for alias, changes in log.values.items():
        if not changes:
            lines.append(f'alias {alias} "{log.name}_clear"')
            continue
        bases = [SPLITS[id(p)] for p, k, v in changes if id(p) in SPLITS and k == "Visible" and str(v) == "1"]
        echoes = [e for b in bases for e in ("echo #base", f"echo {b}")]
        echoes += [f"echo {w}" for w in kv_echoes(changes)]
        parts, current = [], [f"{log.name}_clear", f"{log.name}_log"]
        for e in echoes:
            if len(f'alias {alias}_c9 "' + "; ".join(current + [e, alias + "_c9"]) + '"') > MAX_ALIAS_LINE:
                parts.append(current)
                current = []
            current.append(e)
        parts.append(current + [UNLOG])
        names = [alias] + [f"{alias}_c{i}" for i in range(2, len(parts) + 1)]
        for i, part in enumerate(parts):
            body = part + ([names[i + 1]] if i + 1 < len(parts) else [])
            lines.append(f'alias {names[i]} "' + "; ".join(body) + '"')
    return lines


# ---------------------------------------------------------------------------------------------------------------------
# Writing
# ---------------------------------------------------------------------------------------------------------------------
def menu_root(*children):
    root = Panel("MainMenuOverride", None)
    root.keys = {"FieldName": "MainMenuOverride", "Visible": 1, "Enabled": 1, "XPos": 0, "YPos": 0, "ZPos": 0,
                 "Wide": "f0", "Tall": 480}
    root.add(*children)
    return root


def write_res(path, root_children, header):
    """Writes a .res file holding a MainMenuOverride block with the given panels, CRLF like the HUD's other files."""
    root = menu_root(*root_children)
    lines = [f"// {line}" if line else "//" for line in header] + [f'"{Path(path).name}"', "{"]
    _write_panel(root, 1, lines)
    lines.append("}")
    Path(path).write_bytes(("\r\n".join(lines) + "\r\n").encode("utf-8"))


# Keys left out when they have TF2's own default (Panel::ApplySettings): visible, enabled and mouse input default to on,
# and a missing zpos leaves the panel's (0, and the menu's logged files never change one). FieldName isn't read: a
# block's panel is found, or created and named, by the block's name (BuildGroup::ApplySettings). Every click reloads
# the whole file, so a smaller one updates faster (tools/time_menu_reload.py).
DEFAULT_KEYS = {("Visible", "1"), ("Enabled", "1"), ("MouseInputEnabled", "1"), ("ZPos", "0")}


def _write_panel(p, depth, lines):
    """Writes a block compactly: tab indents and one tab between a key and its value (the files are megabytes, mostly
    padding, and TF2 rereads them on every click), without keys at their default."""
    pad = "\t" * depth
    lines.append(f'{pad}"{p.name}"')
    lines.append(f"{pad}{{")
    for k, v in p.keys.items():
        if v == "AUTO":
            v = p.signal_level()
        if k == "FieldName" or (k, str(v)) in DEFAULT_KEYS:
            continue
        values = v if isinstance(v, list) else [(v, None)]
        for value, condition in values:
            line = f'{pad}\t"{k}"\t"{value}"'
            lines.append(line + (f" {condition}" if condition else ""))
    for c in p.children:
        _write_panel(c, depth + 1, lines)
    lines.append(f"{pad}}}")


def write_cfg(path, header, body_lines):
    lines = [f"// {line}" if line else "//" for line in header] + body_lines
    Path(path).write_bytes(("\r\n".join(lines) + "\r\n").encode("utf-8"))


def write_state(path, logs, cfg_prefix):
    """A file of #base lines only: every logged file, so it can be #base'd before the complete panels."""
    lines = [f'"#base"         "{cfg_prefix}{log.name}.txt"' for log in logs]
    Path(path).write_bytes(("\r\n".join(lines) + "\r\n").encode("utf-8"))
