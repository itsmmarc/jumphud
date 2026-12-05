# The settings rows of a menu, one function per control type in the jumphud-svelte mockup (SettingRow.svelte and
# friends). Each returns a row Panel and its height, adds its popover to the menu, and records the aliases that log it.
# Used by build_settings_test.py (and later the HUD Settings menu); it has no command line of its own.
#
# Layers, bottom to top: a control's faces, its click area (an image button whose hover image has the lamp drawn in),
# then its labels with mouse input off (a click button's hover image would cover its own text), then the On layer
# (selected look), which takes the mouse so a selected key doesn't light up.
from menu_kit import (B_BEVEL, B_EDGE, B_SUNKEN, B_TILE_HOVER, B_TILE_ON, C_CHECK_OFF, C_CONTROL, C_DANGER, C_EDGE,
                      C_LABEL, C_LAMP, C_LINE, C_LIT_TEXT, C_MENU, C_POPOVER, C_SELECTED, C_TEXT, CHECK,
                      CHECK_TEXT_START, COLOR_BAR_H, COLOR_SWATCH_H, COLOR_TILE_W, COLORS, DROPDOWN_W, GLYPH_CELL, IMG,
                      ITEM, LABEL_X, LAMP, RIGHT, ROW, SWATCH_W, TAG_PAD, TILE, LogFile, Panel, bordered, box, child,
                      click, fill, hover_image, image, key, label, lamp_bar, list_item, spans, text_width, tracks)


class Menu:
    """Holds what the rows share: the panel popovers go in (popovers can't be inside a row, because TF2 clips panels to
    their parent), the shared popover file, and the alias prefix."""

    def __init__(self, frame, popup, prefix):
        self.frame = frame
        self.popup = popup          # a LogFile; empty means no popover is open
        self.prefix = prefix

    def alias(self, *parts):
        return "_".join([self.prefix, *parts]).lower()

    def popover(self, name, x, y, w, h, opens):
        """A popover's Box at (x, y) in the frame, over a full-size Catch that closes it without flashing. opens: the
        control's Open layer. Returns (Box, open alias)."""
        pop = box(f"Pop_{name}", 0, 0, "f0", "f0", 50, visible=False, ProportionalToParent=1)
        pop.add(click("Catch", 0, 0, "f0", "f0", 0, f"{self.popup.name}_clear", pressed=False, ProportionalToParent=1))
        b = box("Box", x, y, w, h, 1, PaintBackground=1, BGColor_Override=C_POPOVER, PaintBorder=1, border=B_EDGE)
        pop.add(b)
        self.frame.add(pop)
        alias = self.popup.value(self.alias("open", name), [(pop, "Visible", 1), (opens, "Visible", 1)])
        return b, alias

    def pick(self, alias):
        """The command for an option inside a popover: set it, then close the popover."""
        return f"{alias}; {self.popup.name}_clear"


def _label(text, w, y=0, h=ROW, z=11):
    return label("Label", LABEL_X, y, w - LABEL_X, h, z, text, "Menu_Label", C_LABEL)


def _check_on(x, y):
    """A ticked checkbox: lit, with a dark tick."""
    on = box("Check_On", x, y, CHECK, CHECK, 15, visible=False, MouseInputEnabled=0)
    return on.add(image("Lit", 0, 0, CHECK, CHECK, 1, IMG + "lit"), bordered("Edge", 0, 0, CHECK, CHECK, 2, B_EDGE),
                  label("Tick", 0, 0, CHECK, CHECK, 3, "a", "Menu_Check", C_LIT_TEXT, "center"))


def toggle(menu, name, text, w, y, default=False, log=None):
    """A logged toggle: the whole row clicks, the checkbox is on the right. Two click areas, one shown while it's off
    (turns it on) and one while it's on, so no state script is needed."""
    log = log or LogFile(menu.alias(name))
    row = box(name, 0, y, w, ROW, 1)
    x = w - RIGHT - CHECK
    check_on = _check_on(x, 5)
    turn_on = click("Click_On", 0, 0, w, ROW, 10, None, IMG + "row_hover", visible=not default)
    turn_off = click("Click_Off", 0, 0, w, ROW, 10, None, IMG + "row_hover", visible=default)
    row.add(turn_on, turn_off, _label(text, w), fill("Box", x, 5, CHECK, CHECK, 12, C_CONTROL),
            fill("Inner", x + 1, 6, CHECK - 2, CHECK - 2, 13, C_CHECK_OFF),
            bordered("Shadow", x + 1, 6, CHECK - 2, CHECK - 2, 14, B_SUNKEN), check_on)
    on = [(check_on, "Visible", 1), (turn_on, "Visible", 0), (turn_off, "Visible", 1)]
    off = [(check_on, "Visible", 0), (turn_on, "Visible", 1), (turn_off, "Visible", 0)]
    on_alias = log.value(menu.alias(name, "on"), [] if default else on)
    off_alias = log.value(menu.alias(name, "off"), off if default else [])
    turn_on.keys["Command"] = f"engine {on_alias}; jh_reload_keepmenu"
    turn_off.keys["Command"] = f"engine {off_alias}; jh_reload_keepmenu"
    check_on.keys["Visible"] = int(default)
    return row, ROW


def cvar_toggle(menu, name, text, w, y, cvar):
    """A cvar toggle. Its checkbox is stacked CvarToggleCheckButtons (like the hotbar's Health tile): each draws one layer
    as text, coloured by whether the cvar is on, so it always shows the real value. They're shifted left inside a
    checkbox-sized panel, which clips off their own check boxes. The row's click just toggles the cvar, so it doesn't
    need a reload."""
    row = box(name, 0, y, w, ROW, 1)
    clip = box("Check", w - RIGHT - CHECK, 5, CHECK, CHECK, 12, MouseInputEnabled=0)

    def layer(lname, z, glyph, font, tall, size, off, on, marlett=True):
        # Marlett's filled square is 0.75 em, centred in a 1 em cell; the tick fills its cell
        shift = CHECK_TEXT_START + (round(tall * 0.125) if marlett else 0)
        return Panel(lname, "CvarToggleCheckButton", -shift + (CHECK - size) // 2, -((tall - CHECK) // 2),
                     shift + tall, tall, z, MouseInputEnabled=0, cvar_name=cvar, Font=font, LabelText=glyph,
                     PaintBackground=0, FGColor=off, defaultFgColor_override=off, armedFgColor_override=off,
                     selectedFgColor_override=on, depressedFgColor_override=on)

    clip.add(layer("Box", 1, "g", "Menu_Check_Box", 19, 14, C_CONTROL, C_EDGE),
             layer("Inner", 2, "g", "Menu_Check_Inner", 16, 12, C_CHECK_OFF, C_LAMP),
             layer("Tick", 3, "a", "Menu_Check", 14, 14, "Blank", C_LIT_TEXT, marlett=False))
    row.add(click("Click", 0, 0, w, ROW, 10, f"toggle {cvar}", IMG + "row_hover", reload=False), _label(text, w), clip)
    return row, ROW


def _radio(menu, log, name, options, default, place):
    """Keys for a set of options, one selected. place(i) gives (x, y, w, h) of option i. The default option's On is shown
    in the file; picking another hides it and shows that one's."""
    keys = [key(f"Opt{i}", *place(i), 2, option, None, selected=option == default) for i, option in enumerate(options)]
    d = options.index(default)
    for i, k in enumerate(keys):
        alias = menu.alias(name, f"o{i}")
        log.value(alias, [] if i == d else [(child(keys[d], "On"), "Visible", 0), (child(k, "On"), "Visible", 1)])
        child(k, "Click").keys["Command"] = f"engine {alias}; jh_reload_keepmenu"
    return keys


def segments(menu, name, text, w, y, options, default, stacked=None):
    """Keys in a row, a tile each (SettingRow's Segments). Stacked under the label when it doesn't fit beside it."""
    log = LogFile(menu.alias(name))
    width = len(options) * TILE - 4
    if stacked is None:
        stacked = len(options) > 2 and len(text) * 6 > 60
    h = ROW * 2 if stacked else ROW
    cy = ROW + 2 if stacked else 2
    x0 = w - RIGHT - width
    row = box(name, 0, y, w, h, 1)
    sp = spans(tracks(len(options), TILE))
    row.add(_label(text, w, z=1), fill("Strip", x0, cy, width, 20, 1, C_EDGE),
            *_radio(menu, log, name, options, default, lambda i: (x0 + sp[i][0], cy + 1, sp[i][1], 18)))
    return row, h


def grid(menu, name, text, w, y, options, default, columns=2):
    """Keys in a grid, in the same places as on the screen (SettingRow's Grid). Short options are half a tile wide."""
    log = LogFile(menu.alias(name))
    rows = -(-len(options) // columns)
    size = TILE // 2 if columns > 3 else TILE
    width, height = columns * size - 4, rows * ROW - 4
    x0 = w - RIGHT - width
    row = box(name, 0, y, w, height + 4, 1)
    cols, lines = spans(tracks(columns, size)), spans(tracks(rows, ROW))
    row.add(label("Label", LABEL_X, 2, w - LABEL_X, 20, 1, text, "Menu_Label", C_LABEL),
            fill("Strip", x0, 2, width, height, 1, C_EDGE),
            *_radio(menu, log, name, options, default,
                    lambda i: (x0 + cols[i % columns][0], 2 + lines[i // columns][0], cols[i % columns][1],
                               lines[i // columns][1])))
    return row, height + 4


def tiles(menu, name, text, w, y, options, default, images):
    """Radio tiles with an image each (SettingRow's Tiles): a label row, then 72 x 72 tiles from the right, 3 a row. The
    frame is 1 unit (the mockup's 2 px); hovering lights it dimly, and the selected one's is lit, with its name bar
    sunk in."""
    log = LogFile(menu.alias(name))
    columns = min(len(options), 3)
    rows = -(-len(options) // columns)
    row = box(name, 0, y, w, ROW + rows * TILE, 1)
    row.add(_label(text, w, z=1))
    bar_h = 17
    t = TILE - 4
    image_h = t - 1 - bar_h - 1
    bar = (1, 1 + image_h, t - 2, bar_h)
    ons, clicks = [], []
    for i, (option, img) in enumerate(zip(options, images)):
        x = w - 4 - columns * TILE + (i % columns) * TILE + 2
        ty = ROW + (i // columns) * TILE + 2
        tile = box(f"Opt{i}", x, ty, t, t, 2)
        c = click("Click", 0, 0, t, t, 10, None, lamp=B_TILE_HOVER)
        on = box("On", 0, 0, t, t, 12, visible=option == default)
        on.add(bordered("Frame", 0, 0, t, t, 1, B_TILE_ON), image("Bar", *bar, 2, IMG + "key_down"),
               lamp_bar("Lamp", bar[2], bar_h, 3, *bar[:2]), bordered("Shadow", *bar, 4, B_SUNKEN),
               label("Text", *bar, 5, option, "Menu_Option", C_SELECTED, "center"))
        tile.add(fill("Edge", 0, 0, t, t, 1, C_EDGE), image("Image", 1, 1, t - 2, image_h, 2, img),
                 image("Bar", *bar, 2, IMG + "key"), bordered("Bevel", *bar, 3, B_BEVEL),
                 label("Text", *bar, 4, option, "Menu_Option", C_TEXT, "center"), c, on)
        row.add(tile)
        ons.append(on)
        clicks.append(c)
    d = options.index(default)
    for i in range(len(options)):
        alias = log.value(menu.alias(name, f"o{i}"), [] if i == d else [(ons[d], "Visible", 0), (ons[i], "Visible", 1)])
        clicks[i].keys["Command"] = f"engine {alias}; jh_reload_keepmenu"
    return row, ROW + rows * TILE


def slider(menu, name, text, w, y, cvar, low, high):
    """A cvar slider. TF2 draws it; the mockup's number beside it isn't possible, since the menu can't read cvars."""
    row = box(name, 0, y, w, ROW, 1)
    row.add(_label(text, w, z=1),
            Panel("CvarSlider", "CCvarSlider", w - RIGHT - 112 - 28, 0, 112 + 28, ROW, 2, minvalue=low, maxvalue=high,
                  cvar_name=cvar))
    return row, ROW


def _control_key(name, x, y, w, h, opened_look="outline", danger=False):
    """A control's raised key and its click area, and an Open layer shown while its popover is open:
    "outline" like the hotbar's slot dropdowns (darkened, with a lit outline), "sink" (sunk in), or "shade" for a swatch
    (shaded only, so its colour still shows). Labels added to the key go above the click (z 11)."""
    k = box(name, x, y, w, h, 2)
    k.add(image("Face", 0, 0, w, h, 1, IMG + "key"), bordered("Bevel", 0, 0, w, h, 2, B_BEVEL))
    opened = box("Open", 0, 0, w, h, 12, visible=False, MouseInputEnabled=0)
    if opened_look == "outline":
        opened.add(fill("Dim", 0, 0, w, h, 1, "Button_Press_Background"),
                   fill("EdgeT", 0, 0, w, 1, 2, C_LAMP), fill("EdgeB", 0, h - 1, w, 1, 2, C_LAMP),
                   fill("EdgeL", 0, 0, 1, h, 2, C_LAMP), fill("EdgeR", w - 1, 0, 1, h, 2, C_LAMP))
    elif opened_look == "sink":
        opened.add(image("Face", 0, 0, w, h, 1, IMG + "key_down"), bordered("Shadow", 0, 0, w, h, 2, B_SUNKEN))
    else:
        opened.add(bordered("Shadow", 0, 0, w, h, 2, B_SUNKEN))
    return k, opened


def _color_grid(b, top, selected, picks):
    """The 20 colours as small radio tiles, 5 a row (PickerOptions.svelte), with 1-unit frames. One Selected layer is
    pinned to the chosen tile, so picking a colour only logs the pin and the name. picks(colour) gives a tile's command."""
    th = 1 + COLOR_SWATCH_H + COLOR_BAR_H + 1
    bar = (1, 1 + COLOR_SWATCH_H, COLOR_TILE_W - 2, COLOR_BAR_H)
    for i, colour in enumerate(COLORS):
        x, y = 3 + (i % 5) * (COLOR_TILE_W + 2), top + (i // 5) * (th + 2)
        t = box(f"Tile_{colour}", x, y, COLOR_TILE_W, th, 1)
        t.add(fill("Edge", 0, 0, COLOR_TILE_W, th, 1, C_EDGE),
              fill("Swatch", 1, 1, COLOR_TILE_W - 2, COLOR_SWATCH_H, 2, f"m0re{colour}"),
              image("Bar", *bar, 2, IMG + "key"), bordered("Bevel", *bar, 3, B_BEVEL),
              label("Name", *bar, 4, colour, "Menu_Option_Small", C_TEXT, "center"),
              click("Click", 0, 0, COLOR_TILE_W, th, 10, picks(colour), lamp=B_TILE_HOVER))
        b.add(t)
    sel = box("Selected", 0, 0, COLOR_TILE_W, th, 5, visible=selected is not None, MouseInputEnabled=1,
              Pin_To_Sibling=f"Tile_{selected or COLORS[0]}", Pin_Corner_To_Sibling="PIN_TOPLEFT",
              Pin_To_Sibling_Corner="PIN_TOPLEFT")
    name_label = label("Name", *bar, 5, selected or COLORS[0], "Menu_Option_Small", C_SELECTED, "center")
    sel.add(bordered("Frame", 0, 0, COLOR_TILE_W, th, 1, B_TILE_ON), image("Bar", *bar, 2, IMG + "key_down"),
            lamp_bar("Lamp", bar[2], COLOR_BAR_H, 3, *bar[:2]), bordered("Shadow", *bar, 4, B_SUNKEN), name_label)
    b.add(sel)
    return sel, name_label, 4 * th + 3 * 2


def _swatch(extra, default_look, dynamic):
    """The small swatch on an item above the colours. Above the item's On layer, so it shows while selected."""
    sw = box("Swatch", 5, 4, 22, 12, 4, MouseInputEnabled=0)
    sw.add(fill("Edge", 0, 0, 22, 12, 1, C_LINE))
    if extra == "Rainbow":
        sw.add(image("Look", 1, 1, 20, 10, 2, IMG + "rainbow"))
    elif extra == "Default":
        sw.add(fill("Look", 1, 1, 20, 10, 2, default_look))
    elif extra == "Dynamic" and dynamic:
        sw.add(*[fill(f"Look{j}", 1 + j * 7, 1, 7 if j < 2 else 6, 10, 2, f"m0re{c}") for j, c in enumerate(dynamic)])
    else:  # Disabled is crossed out
        sw.add(fill("Look", 1, 1, 20, 10, 2, C_MENU), image("Cross", 1, 1, 20, 10, 3, IMG + "disabled"))
    return sw


def color(menu, name, text, w, y, default="White", extras=(), default_look="m0reWhite", dynamic=None):
    """A colour control and its picker (SettingRow's colour rows, SpeedoColorRow). extras go above the colours as list
    items (Default, Rainbow, Disabled; Dynamic and Rainbow for a speedo). dynamic: the 3 colours a speedo's Dynamic
    stripes show."""
    log = LogFile(menu.alias(name))
    x = w - RIGHT - SWATCH_W
    row = box(name, 0, y, w, ROW, 1)
    ctl, opened = _control_key("Control", x, 2, SWATCH_W, 20, "shade")
    words = [e for e in extras if e in ("Default", "Disabled")]
    colour = fill("Colour", 1, 1, SWATCH_W - 2, 18, 3, f"m0re{default}" if default in COLORS else "m0reWhite",
                  visible=default in COLORS)
    rainbow = image("Rainbow", 1, 1, SWATCH_W - 2, 18, 4, IMG + "rainbow", visible=default == "Rainbow")
    # Default and Disabled show their name on the menu colour (SettingRow.svelte, isExtra)
    word_labels = {wd: label(f"Word_{wd}", 1, 1, SWATCH_W - 2, 18, 5, wd, "Menu_Option", C_TEXT, "center",
                             visible=default == wd, PaintBackground=1, BGColor_Override=C_MENU)
                   for wd in words}
    stripes = []
    if dynamic:
        sw = (SWATCH_W - 2) // len(dynamic)
        stripes = [fill(f"Stripe{i}", 1 + i * sw, 1, sw if i < len(dynamic) - 1 else SWATCH_W - 2 - i * sw, 18, 4,
                        f"m0re{c}", visible=default == "Dynamic") for i, c in enumerate(dynamic)]
    ctl.add(colour, rainbow, *word_labels.values(), *stripes, bordered("Shade", 0, 0, SWATCH_W, 20, 6, B_BEVEL), opened)
    row.add(_label(text, w, z=1), ctl)

    # the picker, right-aligned under the control: list items, a heading, then the colours
    bw = 5 * COLOR_TILE_W + 4 * 2 + 6
    items_h = 1 + len(extras) * (ITEM + 1)
    grid_top = items_h + 16 + 1 + 2 if extras else 3
    th = 1 + COLOR_SWATCH_H + COLOR_BAR_H + 1
    bh = grid_top + 4 * th + 3 * 2 + 3
    ox, oy = menu.origin
    b, open_alias = menu.popover(name, ox + x + SWATCH_W - bw, oy + y + 22, bw, bh, opened)
    ctl.add(click("Click", 0, 0, SWATCH_W, 20, 10, open_alias, lamp=B_TILE_HOVER))

    def pick_alias(value):
        return menu.alias(name, value[:3].lower())

    sel, sel_name, _ = _color_grid(b, grid_top, default if default in COLORS else None, lambda c: menu.pick(pick_alias(c)))
    items = {}
    for i, extra in enumerate(extras):
        k = list_item(f"Item_{extra}", 1, 1 + i * (ITEM + 1), bw - 2, ITEM, 1, extra, menu.pick(pick_alias(extra)),
                      selected=extra == default, inset=32)
        k.add(_swatch(extra, default_look, dynamic))
        items[extra] = k
        b.add(k)
    if extras:
        b.add(label("Heading", 5, items_h, bw - 10, 16, 1, "Static" if dynamic else "Colors", "Menu_Option_Small",
                    C_LABEL, "south-west"),
              fill("Line", 3, items_h + 16, bw - 6, 1, 1, C_LINE))

    # what each choice logs: the control's look, the picker's selected item or tile
    def look(value):
        changes = [(colour, "Visible", int(value in COLORS)), (rainbow, "Visible", int(value == "Rainbow"))]
        if value in COLORS:
            changes.append((colour, "BGColor_Override", f"m0re{value}"))
        changes += [(lbl, "Visible", int(value == wd)) for wd, lbl in word_labels.items()]
        changes += [(s, "Visible", int(value == "Dynamic")) for s in stripes]
        changes += [(child(items[e], "On"), "Visible", int(value == e)) for e in extras]
        changes.append((sel, "Visible", int(value in COLORS)))
        if value in COLORS:
            changes += [(sel, "Pin_To_Sibling", f"Tile_{value}"), (sel_name, "LabelText", value)]
        return changes

    for value in [*extras, *COLORS]:
        log.value(pick_alias(value), [] if value == default else look(value))
    return row, ROW


def dropdown(menu, name, text, w, y, options, default):
    """A dropdown and its list, like the hotbar's save and teleport slots. Each option has its own value label in the
    control and an On layer in the list, since an option's text can have spaces and can't be logged."""
    log = LogFile(menu.alias(name))
    x = w - RIGHT - DROPDOWN_W
    row = box(name, 0, y, w, ROW, 1)
    ctl, opened = _control_key("Control", x, 2, DROPDOWN_W, 20)
    values = [label(f"Value{i}", 0, 0, DROPDOWN_W - 16, 20, 11, o, "Menu_Option", C_TEXT, inset=6, visible=o == default)
              for i, o in enumerate(options)]
    ox, oy = menu.origin
    b, open_alias = menu.popover(name, ox + x, oy + y + 22, DROPDOWN_W, len(options) * (ITEM + 1) + 1, opened)
    ctl.add(click("Click", 0, 0, DROPDOWN_W, 20, 10, open_alias, hover_image("key", 20)), *values,
            label("Arrow", 0, 0, DROPDOWN_W, 20, 11, "6", "Menu_Arrow", C_LABEL, "east", 5), opened)
    row.add(_label(text, w, z=1), ctl)
    items = [list_item(f"Item{i}", 1, 1 + i * (ITEM + 1), DROPDOWN_W - 2, ITEM, 1, o, None, selected=o == default)
             for i, o in enumerate(options)]
    b.add(*items)
    d = options.index(default)
    for i, k in enumerate(items):
        alias = menu.alias(name, f"o{i}")
        log.value(alias, [] if i == d else [(values[d], "Visible", 0), (values[i], "Visible", 1),
                                            (child(items[d], "On"), "Visible", 0), (child(k, "On"), "Visible", 1)])
        child(k, "Click").keys["Command"] = f"engine {menu.pick(alias)}; jh_reload_keepmenu"
    return row, ROW


def glyphs(menu, name, text, w, y, options, default, font="Crosshair_Size_18", columns=11):
    """A crosshair picker: the control shows the glyph, and its popover is a grid of flat glyph cells that rise on hover
    (the mockup's menu-glyph). One Selected layer is pinned to the chosen cell and logs the glyph as its text."""
    log = LogFile(menu.alias(name))
    x = w - RIGHT - SWATCH_W
    row = box(name, 0, y, w, ROW, 1)
    ctl, opened = _control_key("Control", x, 2, SWATCH_W, 20)
    value = label("Value", 5, 0, SWATCH_W - 21, 20, 11, default, font, C_TEXT)
    rows = -(-len(options) // columns)
    bw, bh = 6 + columns * GLYPH_CELL + (columns - 1), 6 + rows * GLYPH_CELL + (rows - 1)
    ox, oy = menu.origin
    b, open_alias = menu.popover(name, ox + x + SWATCH_W - bw, oy + y + 22, bw, bh, opened)
    ctl.add(click("Click", 0, 0, SWATCH_W, 20, 10, open_alias, hover_image("key", 20)), value,
            label("Arrow", 0, 0, SWATCH_W, 20, 11, "6", "Menu_Arrow", C_LABEL, "east", 5), opened)
    row.add(_label(text, w, z=1), ctl)
    for i, g in enumerate(options):
        cx, cy = 3 + (i % columns) * (GLYPH_CELL + 1), 3 + (i // columns) * (GLYPH_CELL + 1)
        b.add(key(f"Cell{i}", cx, cy, GLYPH_CELL, GLYPH_CELL, 1, g, menu.pick(menu.alias(name, f"o{i}")), font=font,
                  flat=True))
    d = options.index(default)
    sel = box("Selected", 0, 0, GLYPH_CELL, GLYPH_CELL, 5, MouseInputEnabled=1, Pin_To_Sibling=f"Cell{d}",
              Pin_Corner_To_Sibling="PIN_TOPLEFT", Pin_To_Sibling_Corner="PIN_TOPLEFT")
    sel_glyph = label("Text", 0, 0, GLYPH_CELL, GLYPH_CELL, 4, default, font, C_SELECTED, "center")
    sel.add(image("Face", 0, 0, GLYPH_CELL, GLYPH_CELL, 1, IMG + "key_down"),
            lamp_bar("Lamp", GLYPH_CELL, GLYPH_CELL, 2), bordered("Shadow", 0, 0, GLYPH_CELL, GLYPH_CELL, 3, B_SUNKEN),
            sel_glyph)
    b.add(sel)
    for i, g in enumerate(options):
        log.value(menu.alias(name, f"o{i}"), [] if i == d else
                  [(value, "LabelText", g), (sel, "Pin_To_Sibling", f"Cell{i}"), (sel_glyph, "LabelText", g)])
    return row, ROW


def tags_row(menu, name, text, w, y, tags):
    """A label followed by its tags (Tags.svelte). Restart is solid, because the player has to do something. Widths are
    measured from the font files, since auto_wide_tocontents and pinning misplaced them in-game."""
    row = box(name, 0, y, w, ROW, 1)
    x = LABEL_X + text_width(text, "Regular", 14)
    row.add(label("Label", LABEL_X, 0, x - LABEL_X + 2, ROW, 1, text, "Menu_Label", C_LABEL))
    for i, tag in enumerate(tags):
        solid = tag == "Restart"
        tw = text_width(tag, "Medium", 10) + 2 * TAG_PAD + 2
        x += 6
        row.add(label(f"Tag{i}", x, 6, tw, 12, 2, tag, "Menu_Tag", C_MENU if solid else C_LABEL, "center",
                      PaintBackground=int(solid), BGColor_Override=C_TEXT if solid else "Blank",
                      PaintBorder=1, border="Menu_Tag_Solid" if solid else "Menu_Tag"))
        x += tw
    return row, ROW


def linux_stripe(always=False):
    """Marks a row that may not work on Linux (GroupList.svelte): a 2-unit stripe in its left padding. Shown only on Linux,
    unless always (for testing on Windows)."""
    visible = 1 if always else [(0, "[!$LINUX]"), (1, "[$LINUX]")]
    return fill("Linux", 6, 0, 2, ROW, 20, C_DANGER, visible=visible)


def reset_button(menu, name, text, w, y, title, message, reset_command):
    """A Reset key and its confirm dialog (ResetButton.svelte). Red on hover, like Reset All."""
    row = box(name, 0, y, w, ROW, 1)
    bw = 48
    x = w - RIGHT - bw
    ctl, opened = _control_key("Control", x, 2, bw, 20, "sink")
    dw, dh = 200, 86
    ox, oy = menu.origin
    b, open_alias = menu.popover(name, ox + x + bw - dw, oy + y + 22, dw, dh, opened)
    ctl.add(click("Click", 0, 0, bw, 20, 10, open_alias, hover_image("danger", 20)),
            label("Text", 0, 0, bw, 20, 11, "Reset", "Menu_Option", C_TEXT, "center"), opened)
    row.add(_label(text, w, z=1), ctl)
    half = (dw - 20) // 2
    confirm = box("Confirm", 8 + half + 4, dh - 8 - 24, half, 24, 1)
    confirm.add(image("Face", 0, 0, half, 24, 1, IMG + "lit"), bordered("Edge", 0, 0, half, 24, 2, B_EDGE),
                click("Click", 0, 0, half, 24, 10, menu.pick(reset_command)),
                label("Text", 0, 0, half, 24, 11, "Reset", "Menu_Option", C_LIT_TEXT, "center"))
    b.add(label("Title", 8, 6, dw - 16, 20, 1, title, "Menu_Group", C_TEXT),
          label("Message", 8, 26, dw - 16, 30, 1, message, "Menu_Option_Small", C_LABEL, "north-west", wrap=1),
          key("Cancel", 8, dh - 8 - 24, half, 24, 1, "Cancel", f"{menu.popup.name}_clear"), confirm)
    return row, ROW
