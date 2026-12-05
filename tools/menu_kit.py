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
from pathlib import Path

HUD = Path(__file__).resolve().parent.parent

# ---------------------------------------------------------------------------------------------------------------------
# Tunable values
# ---------------------------------------------------------------------------------------------------------------------
ROW = 24                 # a setting's row
TILE = 72                # the background panels' size. Keys are a number of tiles wide, minus 2 on each side.
LABEL_X = 14             # a setting's label, from the left of the list
RIGHT = 6                # a control, from the right of the list
LAMP = 2                 # a selected list item's lamp, on its left (keys' lamps are 1.5: lamp_bar)
CHECK = 14               # a checkbox
CHECK_TEXT_START = 29    # where a CvarToggleCheckButton's text starts, after its own check box (estimated from the hotbar's
                         # Health tile; tune in-game). The cvar checkbox's layers are shifted left by this, to hide that box.
ITEM = 20                # a list item in a popover
COLOR_TILE_W = 44        # a colour tile in a picker
COLOR_SWATCH_H = 16
COLOR_BAR_H = 14         # a colour tile's name bar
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
C_LINE = "Button_Panel_Divider"
C_TEXT = "Button_Icon"
C_LABEL = "Button_Panel_Heading"
C_EDGE = "Toggle_Button_Edge"
C_LAMP = "Toggle_Button_Lamp_On"
C_SELECTED = "Toggle_Button_Icon_On"
C_SECTION = "Menu_Section_Background"
C_CONTROL = "Menu_Control"
C_CHECK_OFF = "Menu_Check_Off"
C_LIT_TEXT = "Menu_Lit_Text"
C_DANGER = "Menu_Danger"
B_EDGE = "Toggle_Button_Edge"
B_BEVEL = "Toggle_Button_Bevel"
B_SUNKEN = "Button_Press"
B_TILE_HOVER = "Menu_Tile_Hover"
B_TILE_ON = "Menu_Tile_Selected"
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

    def signal_level(self):
        """The number of parents up to MainMenuOverride: a button's ActionSignalLevel."""
        return len(self.path()) - 1


def text_width(text, weight, tall):
    """A text's width in units, in IBM Plex Sans Condensed (Regular, Medium or Bold) at a scheme font's tall. In TF2, tall
    is the font's cell height (ascent + descent), 1.31 em for this font."""
    from PIL import ImageFont
    font = ImageFont.truetype(str(HUD / f"resource/scheme/fonts/IBMPlexSansCondensed-{weight}.ttf"), 100)
    ascent, descent = font.getmetrics()
    return round(font.getlength(text) / 100 * tall * 100 / (ascent + descent))


def child(panel, name):
    """A panel's child by name."""
    return next(c for c in panel.children if c.name == name)


def fill(name, x, y, w, h, z, color, **kw):
    return Panel(name, "EditablePanel", x, y, w, h, z, MouseInputEnabled=0, PaintBackground=1, BGColor_Override=color, **kw)


def box(name, x, y, w, h, z, **kw):
    """An invisible container. Mouse input stays on unless kw turns it off, so a layer can block hover on keys below it."""
    return Panel(name, "EditablePanel", x, y, w, h, z, **kw)


def bordered(name, x, y, w, h, z, border):
    return Panel(name, "EditablePanel", x, y, w, h, z, MouseInputEnabled=0, PaintBackground=0, PaintBorder=1, border=border)


def image(name, x, y, w, h, z, img, **kw):
    return Panel(name, "ImagePanel", x, y, w, h, z, MouseInputEnabled=0, Image=img, ScaleImage=1, **kw)


def label(name, x, y, w, h, z, text, font, color, align="west", inset=0, **kw):
    keys = dict(MouseInputEnabled=0, Font=font, LabelText=vgui_text(text), TextAlignment=align, FGColor=color)
    if inset:
        keys.update(Use_Proportional_Insets=1, TextInsetX=inset)
    keys.update(kw)
    return Panel(name, "CExLabel", x, y, w, h, z, **keys)


def vgui_text(text):
    """VGUI treats & as a hotkey marker and hides it, so a literal & is written &&."""
    return str(text).replace("&", "&&")


# Hover images with their lamp drawn in, made for each size that's used (written by write_hover_textures). A click
# button's hover image covers its own text and border, so the lamp is in the image and the text is a label above.
_hover_textures = {}


def hover_image(kind, size):
    """kind: "key" (bottom lamp, 1.5 units, for a key size units tall), "danger" (the same in red), or "list" (left lamp,
    2 units, for a list item size units wide, like the hotbar's list_hover)."""
    name = f"{kind}_{size}"
    _hover_textures[name] = (kind, size)
    return f"{IMG}hover/{name}"


def write_hover_textures():
    import shutil
    from vtf import MATERIALS, lerp, texture
    folder = MATERIALS / "logos/jh/settings/hover"
    shutil.rmtree(folder, ignore_errors=True)  # only the sizes still used
    lamp_dim = (116, 151, 40, 255)      # the hover lamp over the hover face, like list_hover
    danger_lamp = (224, 112, 95, 255)
    for name, (kind, size) in sorted(_hover_textures.items()):
        top, bottom = ((90, 67, 57, 255), (103, 51, 42, 255)) if kind == "danger" else ((80, 84, 68, 255), (71, 87, 42, 255))
        if kind == "list":
            w, h = 512, 16
            lamp_px = round(2 / size * w)
            rows = [[lamp_dim if x < lamp_px else lerp(top, bottom, y / (h - 1)) for x in range(w)] for y in range(h)]
            what = f"a list item {size} units wide: the hover face with a 2-unit lamp on the left"
        else:
            w, h = 4, 64
            lamp_px = round(1.5 / size * h)
            lamp = danger_lamp if kind == "danger" else lamp_dim
            rows = [[lamp] * w if y >= h - lamp_px else [lerp(top, bottom, y / (h - 1 - lamp_px))] * w for y in range(h)]
            what = f"a key {size} units tall: the hover face with a 1.5-unit lamp along the bottom"
        texture(name, w, h, rows, f"HUD Settings menu (made by tools/menu_kit.py): {what}. Scaled.",
                folder="logos/jh/settings/hover")


def click(name, x, y, w, h, z, command, image=None, lamp=None, reload=True, visible=True, pressed=True, **kw):
    """The click area on top of a control, see-through until hovered. With an image (a hover_image, its lamp drawn in)
    it's an image button like the hotbar's; it has no text, so labels go above it with mouse input off. Without one
    it's a plain button whose hover look is the lamp border, for outlines (tiles, swatches). pressed=False keeps it
    see-through and silent while held, for a full-screen Catch."""
    cmd = f"engine {command}; {RELOAD}" if command and reload else (f"engine {command}" if command else "")
    held = "Button_Press_Background" if pressed else "Blank"
    p = Panel(name, "CExImageButton" if image else "CExButton", x, y, w, h, z, visible,
              Font="Menu_Option", LabelText="", Command=cmd, ActionSignalLevel="AUTO",
              Sound_Depressed="UI/buttonclick.wav" if pressed else "", PaintBackground=1, PaintBorder=1,
              FGColor="Blank", DefaultFGColor_Override="Blank", ArmedFGColor_Override="Blank",
              DepressedFGColor_Override="Blank", SelectedFGColor_Override="Blank",
              DefaultBGColor_Override="Blank", ArmedBGColor_Override="Blank",
              DepressedBGColor_Override=held, SelectedBGColor_Override=held,
              border_default="NoBorder", border_armed=lamp or "NoBorder",
              border_selected=B_SUNKEN if pressed else "NoBorder", **kw)
    if image:
        p.keys.update(image_drawcolor="255 255 255 255", image_armedcolor="255 255 255 255",
                      image_default=BLANK, image_armed=image, image_selected=BLANK)
        p.add(Panel("SubImage", "ImagePanel", 0, 0, "f0", "f0", -1, MouseInputEnabled=0, ScaleImage=1,
                    ProportionalToParent=1))
    return p


def lamp_bar(name, w, h, z, x=0, y=0):
    """A selected key's lamp along the bottom of the w x h area at (x, y): 1.5 units (a 2-unit image with its top quarter
    clear)."""
    return image(name, x, y + h - 2, w, 2, z, IMG + "lamp_on")


def key(name, x, y, w, h, z, text, command, font="Menu_Option", selected=False, align="center", inset=0, danger=False,
        flat=False):
    """A raised key with a label (flat: no face until hovered, like the mockup's glyph cells). Its On layer is the selected
    look: sunk in, with a lit lamp and the selected text colour. The On layer takes the mouse, so a selected key doesn't
    light up on hover."""
    k = box(name, x, y, w, h, z)
    if not flat:
        k.add(image("Face", 0, 0, w, h, 1, IMG + "key"), bordered("Bevel", 0, 0, w, h, 2, B_BEVEL))
    k.add(click("Click", 0, 0, w, h, 10, command, hover_image("danger" if danger else "key", h)),
          label("Text", 0, 0, w, h, 11, text, font, C_TEXT, align, inset))
    on = box("On", 0, 0, w, h, 12, visible=selected)
    on.add(image("Face", 0, 0, w, h, 1, IMG + "key_down"), lamp_bar("Lamp", w, h, 2),
           bordered("Shadow", 0, 0, w, h, 3, B_SUNKEN), label("Text", 0, 0, w, h, 4, text, font, C_SELECTED, align, inset))
    return k.add(on)


def list_item(name, x, y, w, h, z, text, command, selected=False, inset=6):
    """An item in a popover's list, like the hotbar's save and teleport lists: flat on the list's darker colour, the hover
    face with a left lamp while hovered, and while selected a flat pressed face with a 2-unit lamp and bold text."""
    k = box(name, x, y, w, h, z)
    c = click("Click", 0, 0, w, h, 1, command, hover_image("list", w))
    c.keys.update(DefaultBGColor_Override=C_MENU, ArmedBGColor_Override=C_MENU, DepressedBGColor_Override="Toggle_Button_On")
    k.add(c, label("Text", 0, 0, w, h, 2, text, "Menu_Option", C_TEXT, "west", inset))
    on = box("On", 0, 0, w, h, 3, visible=selected, MouseInputEnabled=0, PaintBackground=1, BGColor_Override="Toggle_Button_On")
    on.add(fill("Lamp", 0, 0, LAMP, h, 2, C_LAMP),
           label("Text", 0, 0, w, h, 1, text, "Button_List_Item_Selected", C_SELECTED, "west", inset))
    return k.add(on)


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


def aliases(log):
    """The alias lines for a logged file: _clear, _log, and one alias per value. Long logs are chained."""
    lines = [f'alias {log.name}_clear "sixense_clear_bindings; sixense_write_bindings jumphud/{log.name}.txt"',
             f'alias {log.name}_log "con_logfile cfg/jumphud/{log.name}.txt"']
    for alias, changes in log.values.items():
        if not changes:
            lines.append(f'alias {alias} "{log.name}_clear"')
            continue
        echoes = [f"echo {w}" for w in kv_echoes(changes)]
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
def write_res(path, root_children, header):
    """Writes a .res file holding a MainMenuOverride block with the given panels, CRLF like the HUD's other files."""
    root = Panel("MainMenuOverride", None)
    root.keys = {"FieldName": "MainMenuOverride", "Visible": 1, "Enabled": 1, "XPos": 0, "YPos": 0, "ZPos": 0,
                 "Wide": "f0", "Tall": 480}
    root.add(*root_children)
    lines = [f"// {line}" if line else "//" for line in header] + [f'"{Path(path).name}"', "{"]
    _write_panel(root, 1, lines)
    lines.append("}")
    Path(path).write_bytes(("\r\n".join(lines) + "\r\n").encode("utf-8"))


def _write_panel(p, depth, lines):
    pad = "    " * depth
    lines.append(f'{pad}"{p.name}"')
    lines.append(f"{pad}{{")
    for k, v in p.keys.items():
        if v == "AUTO":
            v = p.signal_level()
        values = v if isinstance(v, list) else [(v, None)]
        for value, condition in values:
            line = f'{pad}    "{k}"'.ljust(len(pad) + 34) + f'"{value}"'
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
