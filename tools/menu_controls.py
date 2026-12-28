# The settings rows of a menu, one function per control type in the jumphud-svelte mockup (SettingRow.svelte and
# friends). Each returns a row Panel and its height, adds its popover to the menu, and records the aliases that log it.
# Used by build_settings_test.py (and later the HUD Settings menu); it has no command line of its own.
#
# Layers, bottom to top: a control's faces, its click area (an image button whose hover image has the lamp drawn in, and
# whose borders draw the thin highlight and outline lines over it), then its labels with mouse input off (a click
# button's hover image would cover its own text), then the On layer (selected look), which takes the mouse so a selected
# key doesn't light up, then edges and rounded-corner masks.
from menu_kit import (settings_block, selected_button, C_HOVER_TEXT, FORCE_HOVER, B_BAR, B_BAR_SHADE, B_RAISED, B_BUTTON_DOWN, B_EDGE, B_EDGES, B_LIT_RAISED,
                      B_LINE_TOP, B_LINE_BOTTOM, B_PANELS_SHADOW, B_POPOVER_SHADOW, B_SUNKEN, B_SUNKEN_TOP, B_SWATCH, B_SWATCH_OPEN,
                      B_SWATCH_SMALL, B_TILE, B_TILE_ON, C_CHECK_OFF, C_POPOVER_DIM, C_CONTROL, C_DANGER, C_EDGE, C_LABEL, C_LAMP,
                      C_LIT_TEXT, C_MENU, C_POPOVER, C_SECTION, C_SELECTED, C_TEXT, CHECK,
                      COLOR_BAR_H, COLOR_SWATCH_H, COLOR_TILE_W, COLORS, DROPDOWN_W, GLYPH_CELL, IMG, ITEM, LABEL_X,
                      RIGHT, ROW, SWATCH_W, TAG_PAD, TILE, LogFile, Panel, bordered, box, child, click, fill, grid_lines,
                      hover_image, image, key, key_shadow, key_text, label, lamp_bar, list_dividers, list_item, raised_edge, rounded, spans,
                      text_width, tracks, wrap_lines)


class Menu:
    """Holds what the rows share: the panel popovers go in (popovers can't be inside a row, because TF2 clips panels to
    their parent), the shared popover file, and the alias prefix."""

    def __init__(self, frame, popup, prefix):
        self.frame = frame
        self.popup = popup          # a LogFile; empty means no popover is open
        self.prefix = prefix

    def alias(self, *parts):
        return "_".join([self.prefix, *parts]).lower()

    def popover(self, name, x, y, w, h, opens, ctl_h=20):
        """A popover's Box at (x, y) in the frame, over a full-size Catch that closes it without flashing (and dims the
        frame behind it), with the
        mockup's soft shadow under it. opens: the control's Open layer. ctl_h: the control's height (the HUD Settings
        menu opens a popover above it if it won't fit below). Returns (Box, open alias)."""
        pop = box(f"Pop_{name}", 0, 0, "f0", "f0", 50, visible=False, ProportionalToParent=1)
        pop.add(click("Catch", 0, 0, "f0", "f0", 0, f"{self.popup.name}_clear", pressed=False, dim=C_POPOVER_DIM,
                      ProportionalToParent=1))
        # 0 3 8 black 50%: 8 units bigger all round, 3 lower
        pop.add(bordered("Shadow", x - 8, y - 5, w + 16, h + 16, 1, B_POPOVER_SHADOW))
        # a panel's border draws after its children, so the edge stays on top of the list items
        b = box("Box", x, y, w, h, 2, PaintBackground=1, BGColor_Override=C_POPOVER, PaintBorder=1, border=B_EDGE)
        pop.add(b)
        self.frame.add(pop)
        alias = self.popup.value(self.alias("open", name), [(pop, "Visible", 1), (opens, "Visible", 1)])
        return b, alias

    def act(self, name, value, alias, close=False):
        """The command (inside "engine ...; jh_reload_keepmenu") for picking value on control name: its logged alias,
        then, if close, closing the popover. The HUD Settings menu's Menu also runs the setting's own alias."""
        return f"{alias}; {self.popup.name}_clear" if close else alias

    def pick(self, alias):
        """The command for an option inside a popover: set it, then close the popover."""
        return f"{alias}; {self.popup.name}_clear"

    def repick(self, name, acts, default):
        """For a picker with one Selected layer pinned to the picked option (glyphs): how clicking that layer picks the
        option again. acts[i]: option i's command. Returns {"open": commands opening the picker adds, "pick": [what
        picking option i adds], "again": the Selected layer's command}, or None, so clicking it only closes the picker.
        The HUD Settings menu's Menu fills it in."""
        return None


def _repick(on, c):
    """Clicking a selected option (its On layer, which takes the mouse) does what clicking the option does, so picking
    the current option again still runs its alias (say, to reapply a font after an update changed it)."""
    on.text.keys["Command"] = c.keys["Command"]


def _label(text, w, y=0, h=ROW, z=11):
    return label("Label", LABEL_X, y, w - LABEL_X, h, z, text, "Menu_Label", C_LABEL)


NOTE_ROW = 2 * ROW   # a row with a note (SettingRow.svelte: h-48)


def _labels(text, w, note=None, z=11):
    """A row's label, or with a note (a line for what a tag can't say) the label and the note under it: the mockup's
    11 label, a 2 gap and the 9 note, centred in the 48-tall row as one block (14 + 2 + 12, from 10 down)."""
    if not note:
        return [_label(text, w, z=z)]
    return [label("Label", LABEL_X, 10, w - LABEL_X, 14, z, text, "Menu_Label", C_LABEL),
            label("Note", LABEL_X, 26, w - LABEL_X, 12, z, note, "Menu_Note", C_LABEL)]


def _row_hover(w, x, cy, glow, h):
    return hover_image("row", (w, x, cy, glow) + ((h,) if h != ROW else ()))


# A checkbox is drawn from font glyphs (make_menu_font.py), so the logged and cvar ones look the same: a cvar one is
# CvarToggleCheckButtons, which can only colour text by their cvar. Every layer is a glyph in a box-sized cell, so they
# all line up (an image and a glyph can land a pixel apart). All are below the row's click, whose hover image draws the
# hover ring over them. Unticked: a dark box, its top shadow, a light ring. Ticked: the lit face (a box and 4 bands of
# its gradient), a dark ring, the tick, and a glow round it (4 rings that stack, so it fades out).
CHECK_OFF = [("Fill", "n", C_CHECK_OFF), ("Shadow", "i", "Menu_Check_Shadow"), ("Ring", "c", C_CONTROL)]
CHECK_ON = [("Lit", "n", "Menu_Check_Lit"), ("Lit1", "j", "Menu_Check_Lit1"), ("Lit2", "k", "Menu_Check_Lit2"),
            ("Lit3", "l", "Menu_Check_Lit3"), ("Lit4", "m", "Menu_Check_Lit4"), ("Ring", "c", C_EDGE),
            ("Tick", "a", C_LIT_TEXT)]
CHECK_GLOW = [("Glow1", "o", "Menu_Check_Glow1"), ("Glow2", "p", "Menu_Check_Glow2"), ("Glow3", "q", "Menu_Check_Glow3"),
              ("Glow4", "h", "Menu_Check_Glow4")]


def _check_off(x, y):
    """An unticked checkbox."""
    off = box("Check_Off", x, y, CHECK, CHECK, 3, MouseInputEnabled=0)
    return off.add(*[label(n, 0, 0, CHECK, CHECK, i + 1, g, "Menu_Check", c, "center")
                     for i, (n, g, c) in enumerate(CHECK_OFF)])


def _check_on(x, y):
    """A ticked checkbox, with its glow (why this layer is 4 units bigger all round)."""
    on = box("Check_On", x - 4, y - 4, CHECK + 8, CHECK + 8, 5, visible=False, MouseInputEnabled=0)
    on.add(*[label(n, 0, 0, CHECK + 8, CHECK + 8, i + 1, g, "Menu_Check_Glow", c, "center")
             for i, (n, g, c) in enumerate(CHECK_GLOW)])
    return on.add(*[label(n, 4, 4, CHECK, CHECK, 10 + i, g, "Menu_Check", c, "center")
                    for i, (n, g, c) in enumerate(CHECK_ON)])


def toggle(menu, name, text, w, y, default=False, log=None, note=None):
    """A logged toggle: the whole row clicks, the checkbox is on the right. Two click areas, one shown while it's off
    (turns it on) and one while it's on, so no state script is needed. note: a second line under the label (the row
    is NOTE_ROW tall)."""
    log = log or LogFile(menu.alias(name))
    h = NOTE_ROW if note else ROW
    cy = (h - CHECK) // 2
    row = box(name, 0, y, w, h, 1)
    x = w - RIGHT - CHECK
    check_on = _check_on(x, cy)
    # Hovering lights the row and rings the checkbox; the ticked one's image keeps its glow
    turn_on = click("Click_On", 0, 0, w, h, 10, None, _row_hover(w, x, cy, False, h), visible=not default)
    turn_off = click("Click_Off", 0, 0, w, h, 10, None, _row_hover(w, x, cy, True, h), visible=default)
    check_off = _check_off(x, cy)
    row.add(turn_on, turn_off, *_labels(text, w, note), check_off, check_on)
    on = [(check_on, "Visible", 1), (check_off, "Visible", 0), (turn_on, "Visible", 0), (turn_off, "Visible", 1)]
    off = [(check_on, "Visible", 0), (check_off, "Visible", 1), (turn_on, "Visible", 1), (turn_off, "Visible", 0)]
    on_alias = log.value(menu.alias(name, "on"), [] if default else on)
    off_alias = log.value(menu.alias(name, "off"), off if default else [])
    turn_on.keys["Command"] = f"engine {menu.act(name, True, on_alias)}; jh_reload_keepmenu"
    turn_off.keys["Command"] = f"engine {menu.act(name, False, off_alias)}; jh_reload_keepmenu"
    check_on.keys["Visible"] = int(default)
    check_off.keys["Visible"] = int(not default)
    return row, h


def cvar_toggle(menu, name, text, w, y, cvar, note=None):
    """A cvar toggle. It has the logged checkbox's layers, but each one that changes is a CvarToggleCheckButton, which
    draws its glyph as text coloured by whether the cvar is on, so it always shows the real value. They're right-aligned
    in a panel the size of their glyph's cell, which clips off their own check boxes. The row's click just toggles
    the cvar, so it doesn't need a reload. note: a second line under the label (the row is NOTE_ROW tall)."""
    h = NOTE_ROW if note else ROW
    cy = (h - CHECK) // 2
    row = box(name, 0, y, w, h, 1)
    x = w - RIGHT - CHECK

    def layer(lname, z, glyph, font, size, off, on):
        # The text starts after the button's own check box: the letter "g" in the scheme's Marlett, then 6 px
        # (CHECK_INSET, CheckButton.cpp), always west (CheckButton::ApplySchemeSettings). With Marlett that's 64 px at
        # 1080p and 83 at 1440p, no whole number of units, so a fixed shift only lined up at 1080p. smallcheckimage
        # uses MarlettSmall instead, which fonts_scheme.res makes JH Menu Glyphs at 14 (its "g" is one CHECK cell),
        # and textinsetx is in pixels (without use_proportional_insets), so -6 cancels the inset: the text starts
        # exactly CHECK units in at any resolution
        return Panel(lname, "CvarToggleCheckButton", -CHECK, 0, CHECK + size, size, z,
                     MouseInputEnabled=0, cvar_name=cvar, smallcheckimage=1, textinsetx=-6, Font=font, LabelText=glyph,
                     PaintBackground=0, FGColor=off, defaultFgColor_override=off, armedFgColor_override=off,
                     selectedFgColor_override=on, depressedFgColor_override=on)

    # a layer is drawn in one state's colour and see-through in the other
    off = box("Check_Off", x, cy, CHECK, CHECK, 3, MouseInputEnabled=0)
    off.add(*[layer(n, i + 1, g, "Menu_Check", CHECK, c, "Blank") for i, (n, g, c) in enumerate(CHECK_OFF[:2])])
    top = box("Check_On", x, cy, CHECK, CHECK, 4, MouseInputEnabled=0)
    top.add(*[layer(n, i + 1, g, "Menu_Check", CHECK, "Blank", c) for i, (n, g, c) in enumerate(CHECK_ON[:5])],
            layer("Ring", 6, "c", "Menu_Check", CHECK, C_CONTROL, C_EDGE),
            layer("Tick", 7, "a", "Menu_Check", CHECK, "Blank", C_LIT_TEXT))
    # below the box: snapped to whole pixels, the glow's rings land a pixel right of and below the box's, so above it
    # they'd lighten its ring's right and bottom lines
    glow = box("Check_Glow", x - 4, cy - 4, CHECK + 8, CHECK + 8, 2, MouseInputEnabled=0)
    glow.add(*[layer(n, i + 1, g, "Menu_Check_Glow", CHECK + 8, "Blank", c)
               for i, (n, g, c) in enumerate(CHECK_GLOW)])
    # One click for both states, so its hover image has no glow: a ticked box loses its glow while hovered
    row.add(click("Click", 0, 0, w, h, 10, f"toggle {cvar}", _row_hover(w, x, cy, False, h), reload=False),
            *_labels(text, w, note), off, top, glow)
    return row, h


def _radio(menu, log, name, options, default, places):
    """Keys for a set of options, one selected. places[i] is (x, y, w, h, edges) of option i. The default option's On is
    shown in the file; picking another hides it and shows that one's."""
    # the last column and row reach the strip's edge, where its rounded corners are (key's wide and tall)
    right, bottom = max(x + w for x, y, w, h, e in places), max(y + h for x, y, w, h, e in places)
    keys = [key(f"Opt{i}", x, y, w, h, 2, option, None, selected=option == default, edges=edges,
                wide=f"f{x}" if x and x + w == right else None, tall=f"f{y}" if y and y + h == bottom else None)
            for i, (option, (x, y, w, h, edges)) in enumerate(zip(options, places))]
    d = options.index(default)
    for i, k in enumerate(keys):
        alias = menu.alias(name, f"o{i}")
        log.value(alias, [] if i == d else [(child(keys[d], "On"), "Visible", 0), (child(k, "On"), "Visible", 1)])
        child(k, "Click").keys["Command"] = f"engine {menu.act(name, options[i], alias)}; jh_reload_keepmenu"
        _repick(child(k, "On"), child(k, "Click"))
    return keys


def _starts(sizes):
    out, start = [], 0
    for size in sizes:
        out.append(start)
        start += size
    return out


def segments(menu, name, text, w, y, options, default, stacked=None):
    """Keys in a row, a tile each (SettingRow's Segments), in a strip with thin edges and rounded corners. Stacked under
    the label when it doesn't fit beside it."""
    log = LogFile(menu.alias(name))
    width = len(options) * TILE - 4
    if stacked is None:
        stacked = len(options) > 2 and len(text) * 6 > 60
    h = ROW * 2 if stacked else ROW
    cy = ROW + 2 if stacked else 2
    x0 = w - RIGHT - width
    row = box(name, 0, y, w, h, 1)
    sizes = tracks(len(options), TILE)
    places = [(sx, 0, size, 20, "LTRB" if i == len(options) - 1 else "LTB")
              for i, (sx, size) in enumerate(zip(_starts(sizes), sizes))]
    strip = box("Strip", x0, cy, width, 20, 1)
    strip.add(*_radio(menu, log, name, options, default, places), rounded(width, 20, 20))
    row.add(_label(text, w, z=1), strip)
    return row, h


def speedo_toggles(name, text, w, y, letters, default, commands):
    """Keys that can each be on or off, in one strip a tile wide (SettingRow's speedoToggles, the hotbar's H, V and A keys): dimmed
    letters while off, the selected look while on. commands[i] switches letter i, on or off. Returns (row, height, the
    keys' On layers)."""
    width = TILE - 4
    row = box(name, 0, y, w, ROW, 1)
    strip = box("Strip", w - RIGHT - width, 2, width, 20, 1)
    # the middle key takes what's left over, so the strip stays even
    side = width // len(letters)
    sizes = [side] * len(letters)
    sizes[len(letters) // 2] += width - side * len(letters)
    ons = []
    for i, (letter, x, size) in enumerate(zip(letters, _starts(sizes), sizes)):
        last = i == len(letters) - 1
        k = key(f"Key{letter}", x, 0, size, 20, 2, letter, commands[i], font="Menu_Tab_Bold", selected=letter in default,
                edges="LTRB" if last else "LTB", wide=f"f{x}" if last else None)
        child(k, "Text").keys["FGColor"] = "Toggle_Button_Icon_Off"
        _repick(child(k, "On"), child(k, "Click"))      # clicking it while it's on switches it off
        strip.add(k)
        ons.append(child(k, "On"))
    row.add(_label(text, w, z=1), strip.add(rounded(width, 20, 20)))
    return row, ROW, ons


def grid(menu, name, text, w, y, options, default, columns=2):
    """Keys in a grid, in the same places as on the screen (SettingRow's Grid). Short options are half a tile wide."""
    log = LogFile(menu.alias(name))
    rows = -(-len(options) // columns)
    size = TILE // 2 if columns > 3 else TILE
    width, height = columns * size - 4, rows * ROW - 4
    x0 = w - RIGHT - width
    row = box(name, 0, y, w, height + 4, 1)
    col_sizes, row_sizes = tracks(columns, size), tracks(rows, ROW)
    col_starts, row_starts = _starts(col_sizes), _starts(row_sizes)
    places = []
    for i in range(len(options)):
        c, r = i % columns, i // columns
        edges = "LT" + ("R" if c == columns - 1 else "") + ("B" if r == rows - 1 else "")
        places.append((col_starts[c], row_starts[r], col_sizes[c], row_sizes[r], edges))
    strip = box("Strip", x0, 2, width, height, 1)
    strip.add(*_radio(menu, log, name, options, default, places), rounded(width, height, 20))
    row.add(label("Label", LABEL_X, 2, w - LABEL_X, 20, 1, text, "Menu_Label", C_LABEL), strip)
    return row, height + 4


def _tile(name, x, y, w, h, z, text, font, bar_h, bg, command, is_selected, top=None):
    """A radio tile (SettingRow's Tiles, PickerOptions' colours): top (its image or colour), a raised name bar, a thin
    frame, and an On layer (selected: a lit frame, the bar sunk in with a lamp). Hovering lights the frame dimly and gives
    the bar the hover face and lamp. bg: the background for its rounded corners. Returns (tile, click, on)."""
    bar = (0, h - bar_h, w, bar_h)
    t = box(name, x, y, w, h, z)
    # the hover image has the frame's hover colour, rounded, so the frame and corners are below the click
    c = click("Click", 0, 0, w, h, 10, command, hover_image("bar", (w, h, bar[1], bar_h)))
    on = box("On", 0, 0, w, h, 12, visible=is_selected)
    # the bar sunk in with its lamp and text (selected_button over the whole tile, so hovering the top lights it too),
    # then the lit frame
    on.add(selected_button("Bar", 0, 0, w, h, 1, text, font, "bottom_edge", bar=(bar[1], bar_h)),
           bordered("Frame", 0, 0, w, h, 6, B_TILE_ON), rounded(w, h, 7, bg, "Lamp_Edge"))
    if top is not None:
        t.add(top)
    # the bar's highlight and shadow line, inside the frame's sides (a line each). The shadow is below the click, so
    # the hover image and its lamp cover it, like the mockup's lamp over its raised edge
    # Both are 1 unit in from the sides (the frame line, 2 px at 1080p) and f2 wide, so they end at the right frame line
    # however the tile's width snaps
    bevel = box("BevelClip", 0, bar[1], "f0", bar_h, 11, MouseInputEnabled=0)
    # the highlight is the border's second line, which is 2 px and starts a pixel into the first: the panel is a unit
    # (2 px) higher, inside a box at the bar's top that clips its first pixel, so 1 px shows (like the hotbar's)
    bevel.add(bordered("Bevel", 1, -1, "f2", bar_h + 1, 1, B_BAR))
    t.add(image("Bar", *bar, 2, IMG + "key"), bordered("Shade", 1, bar[1], "f2", bar_h, 3, B_BAR_SHADE),
          bordered("Frame", 0, 0, w, h, 8, B_TILE), rounded(w, h, 9, bg), c,
          bevel, label("Text", *bar, 11, text, font, C_TEXT, "center"), on)
    return t, c, on


def tiles(menu, name, text, w, y, options, default, images, label_hidden=False, extras=None):
    """Radio tiles with an image each (SettingRow's Tiles): a label row (left out with the mockup's isLabelHidden), then
    72 x 72 tiles from the right, 4 a row, on their own background panels (the mockup's .menu-panels), so each image is
    on one. extras: other changes to log with an option (option -> [(panel, key, value)])."""
    log = LogFile(menu.alias(name))
    columns = min(len(options), 4)
    top = 0 if label_hidden else ROW
    rows = -(-len(options) // columns)
    row = box(name, 0, y, w, top + rows * TILE, 1)
    panels = box("Panels", 0, top, w, rows * TILE, 0, PaintBackground=1, BGColor_Override=C_SECTION)
    panels.add(grid_lines("Backdrop", 0, 0, w, rows * TILE, 0, "section", TILE, right=4))
    row.add(*([] if label_hidden else [_label(text, w, z=1)]), panels,
            bordered("PanelsShadow", 0, top + rows * TILE, w, 2, 0, B_PANELS_SHADOW))
    t, bar_h = TILE - 4, 16
    ons, clicks = [], []
    for i, (option, img) in enumerate(zip(options, images)):
        x = w - 4 - columns * TILE + (i % columns) * TILE + 2
        ty = top + (i // columns) * TILE + 2
        tile, c, on = _tile(f"Opt{i}", x, ty, t, t, 2, option, "Menu_Option", bar_h, "Section", None,
                            option == default, image("Image", 0, 0, t, t - bar_h, 1, img))
        row.add(tile)
        ons.append(on)
        clicks.append(c)
    d = options.index(default)
    for i in range(len(options)):
        changes = [] if i == d else [(ons[d], "Visible", 0), (ons[i], "Visible", 1)]
        alias = log.value(menu.alias(name, f"o{i}"), changes + (extras or {}).get(options[i], []))
        clicks[i].keys["Command"] = f"engine {menu.act(name, options[i], alias)}; jh_reload_keepmenu"
        _repick(child(ons[i], "Bar"), clicks[i])
    return row, top + rows * TILE


def slider(menu, name, text, w, y, cvar, low, high):
    """A cvar slider. TF2 draws it; the mockup's number beside it isn't possible, since the menu can't read cvars."""
    # TF2 draws the track 8 units from the slider's top and the range labels 12 below that, whatever its height, so
    # it's 2 down to centre the track on the label, and tall enough for the labels under it
    h = ROW + 10
    row = box(name, 0, y, w, h, 1)
    row.add(_label(text, w, z=1),
            Panel("CvarSlider", "CCvarSlider", w - RIGHT - 112 - 28, 2, 112 + 28, h - 2, 2, minvalue=low, maxvalue=high,
                  cvar_name=cvar))
    return row, h


STEP_W, STEP_VALUE_W = 28, 30          # StepperRow.svelte: four 28 x 20 keys, 2 apart, round the 30-wide value


def stepper(name, text, w, y, value, steps, note=None):
    """A number that isn't a cvar (StepperRow.svelte), so it can't be dragged: two keys that lower it, the value, two that
    raise it. value: "0.67", or "-.--" for none. steps: (key text, command) for the four. Returns (row, height, digits), digits: the value's
    three digit labels. TF2 reads a value like 0.67 as a float and shows 0.670000, so each digit is a label of its own (the
    font's digits are all as wide), and the keys' texts have a space on each side."""
    row = box(name, 0, y, w, NOTE_ROW, 1)
    x, cy = w - RIGHT - (4 * STEP_W + STEP_VALUE_W + 4 * 2), (NOTE_ROW - 20) // 2
    row.add(*_labels(text, w, note, z=1)) if note else row.add(_label(text, w, h=NOTE_ROW, z=1))
    digits = []
    for i, (key_label, command) in enumerate(steps):
        if i == 2:
            val = box("Value", x, cy, STEP_VALUE_W, 20, 2, MouseInputEnabled=0)
            # centred on 5.6, 11.3 (the point), 16.9 and 24.3: the digits are 7.4 wide and the point 3.9
            digits = [label(f"D{j}", dx, 0, dw, 20, 1, value[at], "Menu_Value", C_TEXT, "center")
                      for j, (dx, dw, at) in enumerate(((0, 11, 0), (12, 10, 2), (19, 11, 3)))]
            row.add(val.add(*digits, label("Point", 8, 0, 7, 20, 1, ".", "Menu_Value", C_TEXT, "center")))
            x += STEP_VALUE_W + 2
        row.add(key_shadow(f"Shadow{i}", x, cy, STEP_W, 20, 2),
                key(f"Step{i}", x, cy, STEP_W, 20, 3, f" {key_label} ", command, kind="button", round_bg="Section"))
        x += STEP_W + 2
    return row, NOTE_ROW, digits


STEPS_W, THUMB_W, THUMB_PAD = 140, 8, 2     # StepSlider.svelte; the thumb's image has THUMB_PAD round it for its shadow


def step_slider(menu, name, text, w, y, options, default, captions, show_value=False):
    """A slider with a step per option (StepSlider.svelte): a see-through button each, which logs where the thumb goes.
    captions: the texts under its first and last steps. show_value: the picked option between them."""
    log = LogFile(menu.alias(name))
    row = box(name, 0, y, w, NOTE_ROW, 1)
    ctl = box("Control", w - RIGHT - STEPS_W, (NOTE_ROW - 34) // 2, STEPS_W, 34, 2)
    n = len(options)
    # each step's 1-unit mark. The thumb is centred on its middle, half a unit in, which is drawn into the thumb's image
    centers = [round(THUMB_W / 2 + (STEPS_W - THUMB_W - 1) / (n - 1) * i) for i in range(n)]
    edges = [0] + [(a + b) // 2 for a, b in zip(centers, centers[1:])] + [STEPS_W]
    # the track's image is a unit taller, for the light line under it
    ctl.add(image("Track", 0, 6, STEPS_W, 5, 1, IMG + "step_track"))
    thumb = image("Thumb", centers[options.index(default)] - THUMB_W // 2 - THUMB_PAD, -1, THUMB_W + 2 * THUMB_PAD + 1, 21, 12,
                  IMG + "step_thumb")
    value = label("Value", 40, 21, STEPS_W - 80, 12, 3, default, "Menu_Option", C_TEXT, "center")
    if show_value:
        ctl.add(value)
    for i, (option, cx) in enumerate(zip(options, centers)):
        x0, x1 = edges[i], edges[i + 1]
        alias = log.value(menu.alias(name, f"o{i}"),
                          [] if option == default else [(thumb, "XPos", cx - THUMB_W // 2 - THUMB_PAD)]
                          + ([(value, "LabelText", option)] if show_value else []))
        ctl.add(fill(f"Mark{i}", cx, 14, 1, 5, 2, C_LABEL),
                click(f"Click{i}", x0, 0, x1 - x0, 34, 10, menu.act(name, option, alias),
                      hover_image("step", (x1 - x0, 34, cx - x0, 14, 5)), pressed=False))
    ctl.add(thumb, label("Low", 0, 21, 40, 12, 3, captions[0], "Menu_Note", C_LABEL),
            label("High", STEPS_W - 40, 21, 40, 12, 3, captions[1], "Menu_Note", C_LABEL, "east"))
    row.add(_label(text, w, h=NOTE_ROW, z=1), ctl)
    return row, NOTE_ROW


def _control_key(name, x, y, w, h, command=None, danger=False):
    """A button that opens a popover (a dropdown, the glyph picker, Reset): a raised key, its click, and an Open layer
    that sinks it while its popover is open. Labels added to it go above the Open layer (z 13), so they still show. Returns (key, open layer,
    click)."""
    k = box(name, x, y, w, h, 2)
    # the edge and corners are below the click, so the hover image's rounded outline isn't cut by them; its highlight
    # is in the image too
    c = click("Click", 0, 0, w, h, 10, command, hover_image("ring", (w, h, danger)), down=B_BUTTON_DOWN)
    opened = box("Open", 0, 0, w, h, 12, visible=False, MouseInputEnabled=0)
    opened.add(image("Face", 0, 0, w, h, 1, IMG + "key_down"), bordered("Shadow", 0, 0, w, h, 2, B_BUTTON_DOWN),
               rounded(w, h, 3))
    k.add(image("Face", 0, 0, w, h, 1, IMG + "key"), *raised_edge(B_RAISED), rounded(w, h, 9), c, opened)
    return k, opened, c


def _color_grid(b, top, chosen, picks, close, again=None):
    """The 20 colours as small radio tiles, 5 a row (PickerOptions.svelte). One Selected layer is pinned to the chosen
    tile, so picking a colour only logs the pin and the name. picks(colour) gives a tile's command; clicking the chosen
    one runs again (picks it again), or close (closes the picker) without it."""
    th = COLOR_SWATCH_H + COLOR_BAR_H
    for i, colour in enumerate(COLORS):
        x, y = 3 + (i % 5) * (COLOR_TILE_W + 2), top + (i // 5) * (th + 2)
        t, _, _ = _tile(f"Tile_{colour}", x, y, COLOR_TILE_W, th, 1, colour, "Menu_Option", COLOR_BAR_H, "Popover",
                        picks(colour), False, fill("Swatch", 0, 0, COLOR_TILE_W, COLOR_SWATCH_H, 1, f"m0re{colour}"))
        t.children = [p for p in t.children if p.name != "On"]  # one Selected layer is shared instead
        b.add(t)
    sel = box("Selected", 0, 0, COLOR_TILE_W, th, 5, visible=chosen is not None, MouseInputEnabled=1,
              Pin_To_Sibling=f"Tile_{chosen or COLORS[0]}", Pin_Corner_To_Sibling="PIN_TOPLEFT",
              Pin_To_Sibling_Corner="PIN_TOPLEFT")
    # the bar (selected_button: sunk, lamp, name) over the whole tile, so hovering the colour lights it too; clicking
    # anywhere on the chosen tile picks it again (or closes the picker)
    name_bar = selected_button("Name", 0, 0, COLOR_TILE_W, th, 5, chosen or COLORS[0], "Menu_Option", "bottom_edge",
                               command=again or close, bar=(COLOR_SWATCH_H, COLOR_BAR_H))
    name_label = name_bar.text
    sel.add(name_bar,
            bordered("Frame", 0, 0, COLOR_TILE_W, th, 6, B_TILE_ON),
            rounded(COLOR_TILE_W, th, 7, "Popover", "Lamp_Edge"))
    b.add(sel)
    return sel, name_label, 4 * th + 3 * 2


def _swatch(extra, default_look, dynamic):
    """The small swatch on an item above the colours. Above the item's On layer, so it shows while selected."""
    sw = box("Swatch", 5, 4, 22, 12, 5, MouseInputEnabled=0)
    if extra == "Rainbow":
        sw.add(image("Look", 0, 0, 22, 12, 1, IMG + "rainbow"))
    elif extra == "Default":
        sw.add(fill("Look", 0, 0, 22, 12, 1, default_look))
    elif extra == "Dynamic" and dynamic:
        n = len(dynamic)
        sw.add(*[fill(f"Look{j}", j * 22 // n, 0, (j + 1) * 22 // n - j * 22 // n, 12, 1, f"m0re{c}")
                 for j, c in enumerate(dynamic)])
    else:  # Disabled is crossed out
        sw.add(fill("Look", 0, 0, 22, 12, 1, C_MENU), image("Cross", 0, 0, 22, 12, 2, IMG + "disabled"))
    return sw.add(bordered("Edge", 0, 0, 22, 12, 3, B_SWATCH_SMALL))


def color_row(name, text, w, y, default="White", extras=(), dynamic=None):
    """A colour control's row (SettingRow's colour rows, SpeedoColorRow), without its picker. Returns (row, its click
    (no command yet), the control's Open layer, look(value): the changes that show value on the control)."""
    x = w - RIGHT - SWATCH_W
    row = box(name, 0, y, w, ROW, 1)
    ctl = box("Control", x, 2, SWATCH_W, 20, 2)
    words = [e for e in extras if e in ("Default", "Disabled")]
    colour = fill("Colour", 0, 0, SWATCH_W, 20, 3, f"m0re{default}" if default in COLORS else "m0reWhite",
                  visible=default in COLORS)
    rainbow = image("Rainbow", 0, 0, SWATCH_W, 20, 4, IMG + "rainbow", visible=default == "Rainbow")
    # Default and Disabled show their name on the menu colour (SettingRow.svelte, isExtra)
    word_labels = {wd: label(f"Word_{wd}", 0, 0, SWATCH_W, 20, 5, wd, "Menu_Option", C_TEXT, "center",
                             visible=default == wd, PaintBackground=1, BGColor_Override=C_MENU)
                   for wd in words}
    stripes = []
    if dynamic:
        sw = SWATCH_W // len(dynamic)
        stripes = [fill(f"Stripe{i}", i * sw, 0, sw if i < len(dynamic) - 1 else SWATCH_W - i * sw, 20, 4,
                        f"m0re{c}", visible=default == "Dynamic") for i, c in enumerate(dynamic)]
    opened = box("Open", 0, 0, SWATCH_W, 20, 12, visible=False, MouseInputEnabled=0)
    opened.add(bordered("Edge", 0, 0, SWATCH_W, 20, 1, B_SWATCH_OPEN), rounded(SWATCH_W, 20, 2, "Section", "Lamp"))
    ctl.add(colour, rainbow, *word_labels.values(), *stripes, bordered("Edge", 0, 0, SWATCH_W, 20, 6, B_SWATCH),
            rounded(SWATCH_W, 20, 7, "Section", "Control"), opened)
    # The click is 1 unit bigger all round, so its hover outline is outside the control, like the mockup's outline
    c = click("Click", x - 1, 1, SWATCH_W + 2, 22, 10, None, hover_image("outline", (SWATCH_W + 2, 22)), pressed=False)
    row.add(_label(text, w, z=1), ctl, c)

    def look(value):
        changes = [(colour, "Visible", int(value in COLORS)), (rainbow, "Visible", int(value == "Rainbow"))]
        if value in COLORS:
            changes.append((colour, "BGColor_Override", f"m0re{value}"))
        changes += [(lbl, "Visible", int(value == wd)) for wd, lbl in word_labels.items()]
        changes += [(s, "Visible", int(value == "Dynamic")) for s in stripes]
        return changes

    return row, c, opened, look


def picker_size(extras):
    """A colour picker's (width, height): list items for extras, a heading and a line, then the 20 colours."""
    bw = 5 * COLOR_TILE_W + 4 * 2 + 6
    th = COLOR_SWATCH_H + COLOR_BAR_H
    grid_top = 3 + len(extras) * ITEM + 16 + 3 if extras else 3
    return bw, grid_top + 4 * th + 3 * 2 + 3


def color_picker(menu, b, extras, default_look, dynamic, picks, close, chosen, name=None, again=None):
    """A colour picker's content in its popover Box b (PickerOptions.svelte): extras as list items, then the colours.
    picks(value): an item's or tile's command. Clicking the chosen item picks it again; clicking the chosen colour runs
    again (its command, which has to know which colour is chosen), or close without it. chosen: the value shown as
    picked in the .res. Returns selection(value): the changes that show value as picked."""
    bw, _ = picker_size(extras)
    items, grid_top = {}, 3
    if extras:
        for i, extra in enumerate(extras):
            k = list_item(f"Item_{extra}", 3, 3 + i * ITEM, bw - 6, ITEM, 1, extra, picks(extra),
                          selected=extra == chosen, inset=32, first=i == 0, close=close)
            _repick(child(k, "On"), child(k, "Click"))
            k.add(_swatch(extra, default_look, dynamic))
            items[extra] = k
            b.add(k)
        b.add(*list_dividers(3, 3, bw - 6, len(extras), 5))
        line_y = 3 + len(extras) * ITEM + 16
        b.add(label("Heading", 5, line_y - 16, bw - 10, 16, 1, "Static" if dynamic else "Colors", "Menu_Option", C_LABEL,
                    "south-west"),
              bordered("Line", 3, line_y, bw - 6, 2, 1, B_LINE_TOP))
        grid_top = line_y + 3
    sel, sel_name, _ = _color_grid(b, grid_top, chosen if chosen in COLORS else None, picks, close, again)

    def selection(value):
        changes = [(child(items[e], "On"), "Visible", int(value == e)) for e in extras]
        changes.append((sel, "Visible", int(value in COLORS)))
        if value in COLORS:
            changes += [(sel, "Pin_To_Sibling", f"Tile_{value}"), (sel_name, "LabelText", value)]
        return changes

    return selection


def color(menu, name, text, w, y, default="White", extras=(), default_look="m0reWhite", dynamic=None):
    """A colour control and its own picker (the test bed's). extras go above the colours as list items (Default,
    Rainbow, Disabled; Dynamic and Rainbow for a speedo). dynamic: the 3 colours a speedo's Dynamic stripes show. The
    HUD Settings menu shares pickers instead (build_settings_menu.py, shared_color)."""
    log = LogFile(menu.alias(name))
    row, c, opened, look = color_row(name, text, w, y, default, extras, dynamic)
    x = w - RIGHT - SWATCH_W
    bw, bh = picker_size(extras)
    ox, oy = menu.origin
    b, open_alias = menu.popover(name, ox + x + SWATCH_W - bw, oy + y + 22, bw, bh, opened)
    c.keys["Command"] = f"engine {open_alias}; jh_reload_keepmenu"

    def pick_alias(value):
        return menu.alias(name, value[:4].lower())   # 4 letters: Grey and Green

    selection = color_picker(menu, b, extras, default_look, dynamic,
                             lambda v: menu.act(name, v, pick_alias(v), close=True), f"{menu.popup.name}_clear", default)
    for value in [*extras, *COLORS]:
        log.value(pick_alias(value), [] if value == default else look(value) + selection(value))
    return row, ROW


HEADING = 12   # a list group's heading (PickerOptions.svelte's h-11, 24.75 px at 1080p): 12 keeps items whole pixels apart


def dropdown(menu, name, text, w, y, options, default, fonts=None, max_rows=None, list_w=None, groups=None, keys=None):
    """A dropdown and its list. Each option has its own value label in the control and an On layer in the list, since an
    option's text can have spaces and can't be logged. fonts: each option's scheme font (the mockup's font list, which
    shows each font in itself and its digits on the right). max_rows: the list scrolls past that many items (a
    CExScrollingEditablePanel inside the popover). list_w: the popover's width (the control's by default).
    groups: [{title, options}] puts a small heading over each group (the mockup's optionGroups), like the colour
    pickers' Static heading; in a scrolling list the headings scroll with it. keys: a short name per option for its
    panels and alias (Item_<key>, Value_<key>), in place of its index, so a logged pick still lights the right option
    after the list is reordered."""
    log = LogFile(menu.alias(name))
    x = w - RIGHT - DROPDOWN_W
    row = box(name, 0, y, w, ROW, 1)
    ox, oy = menu.origin
    ctl, opened, ctl_click = _control_key("Control", x, 2, DROPDOWN_W, 20)
    lw = list_w or DROPDOWN_W
    groups = [(g["title"], g["options"]) for g in groups] if groups else [(None, options)]
    assert [o for _, opts in groups for o in opts] == list(options), f"{name}: its groups aren't its options"
    full_h = len(options) * ITEM + HEADING * sum(1 for title, _ in groups if title)
    shown_h = min(full_h, max_rows * ITEM if max_rows else full_h)
    scrolls = full_h > shown_h
    # the items are inside the popover's edge, like the hotbar's lists, so it doesn't cover their lamps
    b, open_alias = menu.popover(name, ox + x + DROPDOWN_W - lw, oy + y + 22, lw, shown_h + 2, opened)
    ctl_click.keys["Command"] = f"engine {open_alias}; jh_reload_keepmenu"
    font_of = (lambda o: fonts.get(o, "Menu_Option")) if fonts else (lambda o: "Menu_Option")
    tag = (lambda i, o: f"_{keys[o]}") if keys else (lambda i, o: str(i))
    values = [label(f"Value{tag(i, o)}", 0, 0, DROPDOWN_W - 16, 20, 13, o, font_of(o), C_TEXT, inset=5,
                    visible=o == default)
              for i, o in enumerate(options)]
    ctl.add(*values, label("Arrow", 0, 0, DROPDOWN_W, 20, 13, "6", "Menu_Arrow", C_LABEL, "east", 5))
    row.add(_label(text, w, z=1), key_shadow("Shadow", x, 2, DROPDOWN_W, 20, 1), ctl)
    iw = lw - 2 - (6 if scrolls else 0)     # room for the scroll bar
    x0 = 0 if scrolls else 1
    gy, i, items, extras = x0, 0, [], []
    for g, (title, opts) in enumerate(groups):
        if title:
            # the hotbar's heading text with a line under it, like the colour pickers' Static label
            # 1 unit down, so it has room under the item above; the line is the panel's bottom pixel, flush with
            # the first item (a top border on a short panel can't land on the item's edge at every resolution)
            extras += [label(f"Heading{g}", x0 + 5, gy + 1, iw - 10, HEADING - 2, 2, title, "Menu_Option_Small", C_LABEL,
                             "south-west"),
                       bordered(f"HeadingLine{g}", x0, gy, iw, HEADING, 1, B_LINE_BOTTOM)]
            gy += HEADING
        for j, o in enumerate(opts):
            items.append(list_item(f"Item{tag(i, o)}", x0, gy + j * ITEM, iw, ITEM, 1, o, None, selected=o == default,
                                   first=j == 0, close=f"{menu.popup.name}_clear"))
            i += 1
        for d in list_dividers(x0, gy, iw, len(opts), 5):   # between a group's items: its heading's line is above the first
            if len(groups) > 1:
                d.name = f"{d.name}_{g}"
            extras.append(d)
        gy += len(opts) * ITEM
    if fonts:
        for k, o in zip(items, options):
            f = font_of(o)
            child(k, "Text").keys["Font"] = f
            child(k, "On").text.keys["Font"] = f
            # a localized string: a .res value of only digits is read as a number, so "0123456789" showed 123456789
            k.add(label("Digits", 0, 0, iw, ITEM, 6, "#JH_Menu_Digits", f, C_LABEL, "east", 5))
    if scrolls:
        sp = Panel("Scroll", "CExScrollingEditablePanel", 1, 1, lw - 2, shown_h, 1, PaintBackground=0,
                   restrict_width=0)
        # the items are in one box with no YPos, so a hud_reloadscheme doesn't put them back at the top while the
        # scroll bar stays where it was (see build_settings_menu.scroll_panel)
        content = box("Content", 0, 0, lw - 2, full_h, 1)
        del content.keys["YPos"]
        content.add(*items, *extras)
        sp.add(settings_block("ScrollBar", XPos="rs1+1", YPos=0, Wide=7, Tall="f0", ZPos=1000, nobuttons=1,
                              ProportionalToParent=1), content)
        b.add(sp)
    else:
        b.add(*items, *extras)
    d = options.index(default)
    for i, k in enumerate(items):
        alias = menu.alias(name, keys[options[i]] if keys else f"o{i}")
        log.value(alias, [] if i == d else [(values[d], "Visible", 0), (values[i], "Visible", 1),
                                            (child(items[d], "On"), "Visible", 0), (child(k, "On"), "Visible", 1)])
        child(k, "Click").keys["Command"] = f"engine {menu.act(name, options[i], alias, close=True)}; jh_reload_keepmenu"
        _repick(child(k, "On"), child(k, "Click"))
    return row, ROW


def glyphs(menu, name, text, w, y, options, default, font="Crosshair_Size_18", columns=11):
    """A crosshair picker: the control shows the glyph, and its popover is a grid of flat glyph cells that rise on hover
    (the mockup's menu-glyph). One Selected layer is pinned to the chosen cell and logs the glyph as its text."""
    log = LogFile(menu.alias(name))
    x = w - RIGHT - SWATCH_W
    row = box(name, 0, y, w, ROW, 1)
    rows = -(-len(options) // columns)
    bw, bh = 6 + columns * GLYPH_CELL + (columns - 1), 6 + rows * GLYPH_CELL + (rows - 1)
    ox, oy = menu.origin
    ctl, opened, ctl_click = _control_key("Control", x, 2, SWATCH_W, 20)
    b, open_alias = menu.popover(name, ox + x + SWATCH_W - bw, oy + y + 22, bw, bh, opened)
    ctl_click.keys["Command"] = f"engine {open_alias}; jh_reload_keepmenu"
    value = label("Value", 5, 0, SWATCH_W - 21, 20, 13, default, font, C_TEXT)
    ctl.add(value, label("Arrow", 0, 0, SWATCH_W, 20, 13, "6", "Menu_Arrow", C_LABEL, "east", 5))
    row.add(_label(text, w, z=1), key_shadow("Shadow", x, 2, SWATCH_W, 20, 1), ctl)
    d = options.index(default)
    acts = [menu.act(name, g, menu.alias(name, f"o{i}"), close=True) for i, g in enumerate(options)]
    rp = menu.repick(name, acts, d)
    if rp:
        ctl_click.keys["Command"] = f"engine {open_alias}; {rp['open']}; jh_reload_keepmenu"
    for i, g in enumerate(options):
        cx, cy = 3 + (i % columns) * (GLYPH_CELL + 1), 3 + (i // columns) * (GLYPH_CELL + 1)
        b.add(key(f"Cell{i}", cx, cy, GLYPH_CELL, GLYPH_CELL, 1, g, f"{acts[i]}; {rp['pick'][i]}" if rp else acts[i],
                  font=font, kind="glyph"))
    # one selected() button pinned to the chosen cell: clicking it picks that glyph again (or closes the picker)
    sel = selected_button("Selected", 0, 0, GLYPH_CELL, GLYPH_CELL, 5, default, font, "bottom", shadow=B_SUNKEN_TOP,
                   command=rp["again"] if rp else f"{menu.popup.name}_clear", Pin_To_Sibling=f"Cell{d}", Pin_Corner_To_Sibling="PIN_TOPLEFT",
                   Pin_To_Sibling_Corner="PIN_TOPLEFT")
    sel_glyph = sel.text
    b.add(sel)
    for i, g in enumerate(options):
        log.value(menu.alias(name, f"o{i}"), [] if i == d else
                  [(value, "LabelText", g), (sel, "Pin_To_Sibling", f"Cell{i}"), (sel_glyph, "LabelText", g)])
    return row, ROW


SPRAY_SWATCH = 44                    # a spray picker's thumbnail control (SettingRow.svelte's size-44)
SPRAY_TILE_W, SPRAY_IMG_H, SPRAY_BAR_H = 68, 66, 16   # a spray tile: its image (the frame covers 1 all round) and name
# an FB or WH tile's image: a strip of its texture's (the mockup's h-18, plus the frame). Short, so the popover (363)
# fits the list's Content (387) with its shadow
SPRAY_STRIP_H = 20
SPRAY_COLUMNS = 4
# SprayBadge.svelte: a spray that draws unlike the rest gets a 15-unit badge 2 in from its image's top right corner,
# outlined like a word tag: the Utilities Fullbright icon ("F" in JumpHUDIcons) or the eye ("@" in m0rehud_icons)
BADGE = 15
BADGES = {"fullbright": ("F", "Menu_Badge_Icons"), "wallhack": ("@", "Menu_Badge_Symbols")}
BADGE_COMPACT = 12  # SprayBadge's compact size, to sit beside a 12-tall command field; its fonts are 8 (*_Small)


def spray_kind(name):
    """settings.svelte.ts sprayKind: WallhackLarge and the WH sprays draw through walls, the FB ones without lighting."""
    return ("wallhack" if name == "WallhackLarge" or name.endswith("WH") else
            "fullbright" if name.endswith("FB") else None)


def spray_badge(name, x, y, z, kind, visible=True, compact=False):
    glyph, font = BADGES[kind]
    size = BADGE_COMPACT if compact else BADGE
    font += "_Small" if compact else ""
    return label(name, x, y, size, size, z, glyph, font, C_LABEL, "center", visible=visible, PaintBackground=1,
                 BGColor_Override=C_MENU, PaintBorder=1, border="Menu_Tag")


def spray_badges(w, z, kind):
    """The badges for an image w wide (its top right corner), kind's shown: one for each kind, so a log file can swap
    them."""
    return [spray_badge(f"Badge_{k}", w - 2 - BADGE, 2, z, k, visible=k == kind) for k in BADGES]


SPRAY_VERSIONS = ("FB", "WH", "Lg")


def spray_families(names):
    """settings.svelte.ts sprayFamilies: the sprays with their own image, in order, each with its FB, WH and Lg (large)
    versions (which share it). Returns [(name, [versions])]."""
    return [(n, [n + v for v in SPRAY_VERSIONS if n + v in names]) for n in names if not n.endswith(SPRAY_VERSIONS)]


def spray_layout(names, top):
    """PickerOptions.svelte's spray grid under its Sprays line (top: the first unit under the line): a column per
    texture, 4 a band, its tile and then its versions' strip tiles under it; each band as tall as its tallest column.
    Returns ({name: (x, y, is_strip)}, popover width, popover height)."""
    th, sh = SPRAY_IMG_H + SPRAY_BAR_H, SPRAY_STRIP_H + SPRAY_BAR_H
    fams = spray_families(names)
    tiles, y = {}, top + 1
    for k in range(0, len(fams), SPRAY_COLUMNS):
        band = fams[k:k + SPRAY_COLUMNS]
        for j, (n, versions) in enumerate(band):
            x = 3 + j * (SPRAY_TILE_W + 2)
            tiles[n] = (x, y, False)
            for m, v in enumerate(versions):
                tiles[v] = (x, y + th + 2 + m * (sh + 2), True)
        y += max(th + len(vs) * (sh + 2) for _, vs in band) + 2
    return tiles, SPRAY_COLUMNS * SPRAY_TILE_W + (SPRAY_COLUMNS - 1) * 2 + 6, y - 2 + 3


def sprays(menu, name, text, w, y, options, default, images, default_text, strips=None):
    """A spray picker (the mockup's "sprays" control): a 44-unit thumbnail of the pick, two rows tall, and a popover with
    a Default item (the slot's own decal, named default_text, with its thumbnail) and then the sprays as image tiles like
    the colour picker, a column per texture (spray_layout): its tile, then its FB and WH versions as tiles with a strip
    of its image (the image at full size in a box the strip's height, which clips it). options[0] is "Default";
    images[i]: option i's thumbnail; strips[i], if any: a version's own strip image (4:1), shown whole in its strip in
    place of the clipped thumbnail. A Selected layer for each tile size is pinned to the picked tile, and picking logs
    the thumbnail's image, so the row shows the pick.
    The tile names are in the 8 font (Menu_Tag), the size that fits the longest (WallhackLarge) on one line in a tile:
    the mockup wraps its 9, but two-line names would make the popover taller."""
    assert options[0] == "Default"
    log = LogFile(menu.alias(name))
    h = NOTE_ROW
    sw = SPRAY_SWATCH
    x = w - RIGHT - sw
    row = box(name, 0, y, w, h, 1)
    ctl = box("Control", x, 2, sw, sw, 2)
    d = options.index(default)
    thumb = image("Thumb", 0, 0, sw, sw, 3, images[d])
    opened = box("Open", 0, 0, sw, sw, 12, visible=False, MouseInputEnabled=0)
    opened.add(bordered("Edge", 0, 0, sw, sw, 1, B_SWATCH_OPEN), rounded(sw, sw, 2, "Section", "Lamp"))
    badges = spray_badges(sw, 4, spray_kind(options[d]))
    ctl.add(thumb, *badges, bordered("Edge", 0, 0, sw, sw, 6, B_SWATCH), rounded(sw, sw, 7, "Section", "Control"), opened)
    # 1 unit bigger all round, so its hover outline is outside the control (like a colour control's)
    c = click("Click", x - 1, 1, sw + 2, sw + 2, 10, None, hover_image("outline", (sw + 2, sw + 2)), pressed=False)
    row.add(_label(text, w, h=h, z=1), ctl, c)
    line_y = 3 + ITEM + 16
    tiles, bw, bh = spray_layout(options[1:], line_y + 2)
    ox, oy = menu.origin
    b, open_alias = menu.popover(name, ox + x + sw - bw, oy + y + 2 + sw + 2, bw, bh, opened, ctl_h=sw + 2)
    acts = [menu.act(name, o, menu.alias(name, f"o{i}"), close=True) for i, o in enumerate(options)]
    rp = menu.repick(name, acts, d)
    cmds = [f"{a}; {rp['pick'][i]}" if rp else a for i, a in enumerate(acts)]
    c.keys["Command"] = f"engine {open_alias}; {rp['open']}; jh_reload_keepmenu" if rp else         f"engine {open_alias}; jh_reload_keepmenu"
    # Default: a list item like a colour picker's, with the slot's decal as its swatch
    item = list_item("Item_Default", 3, 3, bw - 6, ITEM, 1, f"Default ({default_text})", cmds[0], selected=d == 0,
                     inset=22, first=True, close=f"{menu.popup.name}_clear")
    _repick(child(item, "On"), child(item, "Click"))
    item.add(box("Swatch", 5, 4, 12, 12, 5, MouseInputEnabled=0).add(
        image("Look", 0, 0, 12, 12, 1, images[0]), bordered("Edge", 0, 0, 12, 12, 3, B_SWATCH_SMALL)))
    b.add(item, label("Heading", 5, line_y - 16, bw - 10, 16, 1, "Sprays", "Menu_Option", C_LABEL, "south-west"),
          bordered("Line", 3, line_y, bw - 6, 2, 1, B_LINE_TOP))
    tw = SPRAY_TILE_W
    for i, option in enumerate(options[1:], 1):
        tx, ty, strip = tiles[option]
        ih = SPRAY_STRIP_H if strip else SPRAY_IMG_H
        # a strip: the image at full size, centred in a box the strip's height, which clips it; or its own strip image
        # (4:1), as tall as the strip and centred across it, so the box clips its sides a little
        strip_img = strips[i] if strips else None
        top = box("Strip", 0, 0, tw, ih, 1, MouseInputEnabled=0).add(
            image("Image", (tw - ih * 4) // 2, 0, ih * 4, ih, 1, strip_img) if strip_img else
            image("Image", 0, (ih - SPRAY_IMG_H) // 2, tw, SPRAY_IMG_H, 1, images[i])) if strip else             image("Image", 0, 0, tw, ih, 1, images[i])
        t, _, _ = _tile(f"Tile{i}", tx, ty, tw, ih + SPRAY_BAR_H, 1, option, "Menu_Tag", SPRAY_BAR_H, "Popover",
                        cmds[i], False, top)
        if spray_kind(option):
            t.add(spray_badge("Badge", tw - 2 - BADGE, 2, 4, spray_kind(option)))
        t.children = [p for p in t.children if p.name != "On"]  # the Selected layers are shared instead
        b.add(t)

    # the selected tile (like _color_grid's), one for each tile size: clicking it picks that spray again, or closes the
    # picker
    def selected(sel_name, ih, first):
        th = ih + SPRAY_BAR_H
        sel = box(sel_name, 0, 0, tw, th, 5, visible=d == first, MouseInputEnabled=1,
                  Pin_To_Sibling=f"Tile{first}", Pin_Corner_To_Sibling="PIN_TOPLEFT",
                  Pin_To_Sibling_Corner="PIN_TOPLEFT")
        bar = selected_button("Name", 0, 0, tw, th, 5, options[first], "Menu_Tag", "bottom_edge",
                              command=rp["again"] if rp else f"{menu.popup.name}_clear", bar=(ih, SPRAY_BAR_H))
        sel.add(bar, bordered("Frame", 0, 0, tw, th, 6, B_TILE_ON), rounded(tw, th, 7, "Popover", "Lamp_Edge"))
        b.add(sel)
        return sel, bar

    is_strip = [False] + [tiles[o][2] for o in options[1:]]
    first_tile = next(i for i in range(1, len(options)) if not is_strip[i])
    first_strip = next(i for i in range(1, len(options)) if is_strip[i])
    sel_tile, bar_tile = selected("Selected", SPRAY_IMG_H, d if d and not is_strip[d] else first_tile)
    sel_strip, bar_strip = selected("Selected_Strip", SPRAY_STRIP_H, d if is_strip[d] else first_strip)
    sel_tile.keys["Visible"] = int(d != 0 and not is_strip[d])
    sel_strip.keys["Visible"] = int(is_strip[d])
    for i, option in enumerate(options):
        on_tile, on_strip = int(i != 0 and not is_strip[i]), int(is_strip[i])
        changes = [(thumb, "Image", images[i]), (sel_tile, "Visible", on_tile), (sel_strip, "Visible", on_strip),
                   (child(item, "On"), "Visible", int(i == 0))]
        changes += [(b_, "Visible", int(b_.name == f"Badge_{spray_kind(option)}")) for b_ in badges
                    if b_.keys.get("Visible", 1) != int(b_.name == f"Badge_{spray_kind(option)}")]
        if i:
            sel, bar = (sel_strip, bar_strip) if is_strip[i] else (sel_tile, bar_tile)
            changes += [(sel, "Pin_To_Sibling", f"Tile{i}"), (bar.text, "LabelText", option)]
        log.value(menu.alias(name, f"o{i}"), [] if i == d else changes)
    return row, h


RESTART_GLYPH = "R"   # JH Menu Glyphs' circular arrow (make_menu_font.py), in Menu_Restart


def tag_width(tag):
    """A tag's width. Widths are measured from the font files, since auto_wide_tocontents and pinning misplaced them
    in-game."""
    return 12 if tag == "Restart" else text_width(tag, "Medium", 10) + 2 * TAG_PAD + 2


def tag_label(name, x, y, z, tag):
    """One tag (Tags.svelte), 12 tall. Restart is a solid square with the restart arrow, because the player has to do
    something; the notice above Apply Changes explains it. The others are outlined words."""
    if tag == "Restart":
        return label(name, x, y, 12, 12, z, RESTART_GLYPH, "Menu_Restart", C_MENU, "center", PaintBackground=1,
                     BGColor_Override=C_TEXT, PaintBorder=1, border="Menu_Tag_Solid")
    return label(name, x, y, tag_width(tag), 12, z, tag, "Menu_Tag", C_LABEL, "center", PaintBackground=0,
                 BGColor_Override="Blank", PaintBorder=1, border="Menu_Tag")


def tags_row(menu, name, text, w, y, tags):
    """A label followed by its tags (Tags.svelte)."""
    row = box(name, 0, y, w, ROW, 1)
    x = LABEL_X + text_width(text, "Regular", 14)
    row.add(label("Label", LABEL_X, 0, x - LABEL_X + 2, ROW, 1, text, "Menu_Label", C_LABEL))
    for i, tag in enumerate(tags):
        x += 6
        row.add(tag_label(f"Tag{i}", x, 6, 2, tag))
        x += tag_width(tag)
    return row, ROW


def linux_stripe(always=False):
    """Marks a row that may not work on Linux (GroupList.svelte): a 2-unit stripe in its left padding. Shown only on Linux,
    unless always (for testing on Windows)."""
    visible = 1 if always else [(0, "[!$LINUX]"), (1, "[$LINUX]")]
    return fill("Linux", 6, 0, 2, ROW, 20, C_DANGER, visible=visible)


def text_click(c, text, font, colour, hover_colour):
    """Gives a click area its own text (instead of a label above it), so the text can change colour while hovered."""
    c.keys.update(LabelText=text, Font=font, TextAlignment="center", FGColor=colour, DefaultFGColor_Override=colour,
                  ArmedFGColor_Override=hover_colour, DepressedFGColor_Override=hover_colour,
                  SelectedFGColor_Override=hover_colour)
    return c


def reset_control(menu, name, x, y, text, title, message, reset_command, bw=None):
    """A Reset key (h 20, red on hover) and its confirm dialog (ResetButton.svelte), the dialog right-aligned under it. x, y:
    the key in its parent, which is at menu.origin. Returns (key, its shadow). The dialog is laid out like the mockup's: 8
    padding, a 14 title, a 10 message (as many lines as it wraps to), then Cancel and a lit Reset."""
    bw = bw or text_width(text, "Medium", 13) + 12 + 2
    dw = 200
    lines = wrap_lines(message, dw - 16)
    title_h, msg_h, btn_h = 17, 12 * lines, 24     # text lines are 1.2 x their size, like the mockup's
    msg_y = 8 + title_h + 4
    btn_y = msg_y + msg_h + 8
    dh = btn_y + btn_h + 8
    ox, oy = menu.origin
    ctl, opened, ctl_click = _control_key("Control", x, y, bw, 20, danger=True)
    b, open_alias = menu.popover(name, ox + x + bw - dw, oy + y + 20, dw, dh, opened)
    ctl_click.keys["Command"] = f"engine {open_alias}; jh_reload_keepmenu"
    ctl.add(key_text("Text", bw, 20, 13, text, "Menu_Option", C_TEXT))
    half = (dw - 16 - 4) // 2
    confirm = box("Confirm", 8 + half + 4, btn_y, half, btn_h, 2)
    # Its text is the click's own, so it can turn white on hover. A button's image draws over its text, so the hover
    # image is only the outline, lamp and highlight, the red face is its hover background (flat, its gradient's middle),
    # and a mask above rounds that background's corners.
    c = text_click(click("Click", 0, 0, half, btn_h, 10, menu.act(name, None, reset_command, close=True),
                         hover_image("ring", (half, btn_h, True, False)), down=B_BUTTON_DOWN),
                   "Reset", "Menu_Button", C_LIT_TEXT, C_HOVER_TEXT)
    c.keys.update(ArmedBGColor_Override="Menu_Danger_Face", DepressedBGColor_Override="Menu_Danger_Face",
                  SelectedBGColor_Override="Menu_Danger_Face")
    if FORCE_HOVER:
        c.keys.update(DefaultBGColor_Override="Menu_Danger_Face", DefaultFGColor_Override=C_HOVER_TEXT)
    confirm.add(image("Face", 0, 0, half, btn_h, 1, IMG + "lit"), *raised_edge(B_LIT_RAISED),
                rounded(half, btn_h, 9, "Popover"), c, rounded(half, btn_h, 11, "Popover", "None", name="Corners"))
    # the labels are a little taller than the mockup's lines, since a TF2 font's tall is 1.31 x its size
    b.add(label("Title", 8, 7, dw - 16, title_h + 2, 1, title, "Menu_Group", C_TEXT),
          label("Message", 8, msg_y - 1, dw - 16, 13 * lines, 1, message, "Menu_Item", C_LABEL, "north-west", wrap=1),
          key_shadow("CancelShadow", 8, btn_y, half, btn_h, 1), key_shadow("ConfirmShadow", 8 + half + 4, btn_y, half, btn_h, 1),
          key("Cancel", 8, btn_y, half, btn_h, 2, "Cancel", f"{menu.popup.name}_clear", font="Menu_Button", kind="button",
              round_bg="Popover"), confirm)
    return ctl, key_shadow("Shadow", x, y, bw, 20, 1)


def reset_button(menu, name, text, w, y, title, message, reset_command):
    """A row with a Reset key and its confirm dialog (the test bed's)."""
    row = box(name, 0, y, w, ROW, 1)
    bw = 48
    ox, oy = menu.origin
    menu.origin = (ox, oy + y)       # the key is in the row
    ctl, shadow = reset_control(menu, name, w - RIGHT - bw, 2, "Reset", title, message, reset_command, bw=bw)
    menu.origin = (ox, oy)
    row.add(_label(text, w, z=1), shadow, ctl)
    return row, ROW
