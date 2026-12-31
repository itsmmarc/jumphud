"""Builds the in-game slot key menus (Jump Mode): Saveloc, Visuals, Spray, Spraypaint, Timer and Speedo Position. The player binds a key to
each one (jh_savelocmenu, jh_visualsmenu, jh_spraymenu, jh_spraypaintmenu, jh_timermenu, jh_speedomenu), which opens and closes it, and their slot keys to jh_slot1 to
jh_slot10. While a menu is open, those keys run its options. Only one is open at a time. It writes:
  resource/ui/slotmenus_base.res                  the panels (slotmenus.res #bases it after the logged file)
  scripts/animations/hudanimations_slotmenus.txt  what shows and hides their parts
  cfg/jh/binds/slotmenus.cfg                      the binds and what the keys do
They're styled like SourceMod's menus, which TF2's HudMenu draws: the same font (Default, the Mono Font), colors (MenuColor,
ItemColor and MenuBoxBg in colors_scheme.res) and brighter text when an option is picked.
Usage, from the HUD root: python tools/build_slot_menus.py
"""
from collections import namedtuple

import build_tempus_speedo as TS

HOLDER = "SlotMenus"        # the panel the menus are in, a direct child of the viewport
SLOTS = range(11)
PAD_X, PAD_Y = 8, 7
ROW, GAP = 10, 7            # a row (as in HudMenu, with the default Mono Font), and the space between groups
TEXT_TALL = 20              # labels, centered on their row
NUMBER_WIDE = 30
# On and Off start here from the menu's right edge, and aren't right-aligned like the slot numbers: a CvarToggleCheckButton is
# always west. "Off" is 16 wide in the widest Mono Font.
STATE_X, STATE_WIDE = 25, 24
VALUE_X, VALUE_WIDE = 46, 40  # the same for Speedo Position's values, up to "Default": 38 wide
CHECK = 14                  # where a CvarToggleCheckButton's text starts: see cvar_toggle in tools/menu_controls.py
STRIP_WIDE, STRIP_TALL = 24, 8
# HudMenu shows a picked option by drawing its text up to 7 more times on top, which makes ItemColor solid and the edges bolder.
# Here, 4 copies in one panel show at once and fade. The game's MenuPulse lasts a second, too long for a menu that stays open.
PULSE_COPIES = 4
PULSE = [(255, "Linear", 0.0, 0.0), (0, "Linear", 0.0, 0.3)]     # alpha, interpolator, delay, time

FADE_IN, FADE_OUT = 0.1, 0.1    # seconds a menu takes to open and close

# What a row shows on its right:
#   slot   "Save" or "Tele": the selected slot's number
#   cvar   On or Off, read from the cvar itself, so it's right whatever changed it
#   state  On or Off, for what isn't a cvar: an animation and the logged file set it. (name, starts on)
#   spray  a strip of the spray's texture
#   value  text that an animation and the logged file pick from a few: see VALUES
#   color  a strip of a spraypaint color
# closes: picking it closes the menu first, for a command that opens a server menu in the same place
Row = namedtuple("Row", "text command slot cvar state spray closes value color", defaults=(None,) * 7)
# key: in its aliases. name: starts its panels and events. moves: rows above the others, for the movement keys, which run
# jh_slm_go_<way> instead of moving the player while it's open
# runs: a command to run when it opens
# more: the groups of each page after the first. Like in SourceMod's menus, 8 is the previous page and 9 the next, white when
# there's none that way. Pages need as many rows and groups, so the keys below stay in place. Opening the menu starts on the first
# fixed: groups under the pages' own, the same on every page
Menu = namedtuple("Menu", "key name title wide groups moves runs more fixed", defaults=((), None, (), ()))

SPRAYS = [("Wood", "Wood"), ("WoodL", "WoodL"), ("Concrete", "Concrete"), ("Dev Blu", "DevBlu"), ("Dev Red", "DevRed")]
SPRAY_MODES = [("fb", "FB", "Fullbright"), ("wh", "WH", "Wallhack")]     # alias, the spray name's suffix, text
# +jh_spraypaint_<color> in cfg/jh/binds/spraypaint.cfg, and m0re<color> in colors_scheme.res
COLORS = ["White", "Tan", "Grey", "Black", "Maroon", "Red", "Salmon", "Orange", "Yellow", "Olive",
          "Green", "Forest", "Teal", "Cyan", "Blue", "Navy", "Purple", "Violet", "Pink", "Magenta"]
START_COLOR = "Blue"
COLOR_PAGES = [[[Row(c, f"jh_slm_pcolor_{c.lower()}", color=c) for c in COLORS[i:i + 5]]] for i in range(0, len(COLORS), 5)]

# Speedo Position's values: the row's name -> its parts, each a set of labels in the same place with one showing at most. A
# position is three digits, so it doesn't take a label per position. Each digit's label has spaces before it to put it in
# its place in any Mono Font. The space after keeps KeyValues from reading the text as a number, which would drop the others
# and show 0.01 as 0.010000.
DIGITS = {"I": {n: f"{n}. " for n in (0, 1)}, "T": {n: f"  {n} " for n in range(10)}, "H": {n: f"   {n} " for n in range(10)}}
VALUES = {"Y": {"Word": {"Default": "Default"}, **DIGITS},
          "X": {"Word": {"Default": "Default", "Center": "Center"}, **DIGITS},
          "Step": {"Size": {1: "0.01 ", 10: "0.10 "}}}
STARTS = {("Y", "Word"): "Default", ("X", "Word"): "Default", ("Step", "Size"): 1}      # what shows at first

MENUS = [
    Menu("saveloc", "Saveloc", "Saveloc", 110, [
        [Row("Save to", "jh_saveloc", slot="Save"),
         Row("Next save", "jh_slm_save_next"),
         Row("Previous save", "jh_slm_save_prev")],
        [Row("Teleport to", "jh_tele", slot="Tele"),
         Row("Next tele", "jh_slm_tele_next"),
         Row("Previous tele", "jh_slm_tele_prev")],
    ]),
    Menu("visuals", "Visuals", "Visuals", 136, [
        [Row("Toggle triggers", "jh_showtriggers"),
         Row("Fullbright", "toggle mat_fullbright", cvar="mat_fullbright"),
         Row("Clip brushes", "toggle r_drawclipbrushes 0 2", cvar="r_drawclipbrushes"),
         Row("Luxels", "toggle mat_luxels", cvar="mat_luxels")],
        # Map text is in hudlayout.res, so it needs a reload. The logged file keeps the menu open
        [Row("Map text", "jh_hudmessage_toggle; hud_reloadscheme", state=("MapText", True)),
         Row("Viewmodels", "jh_viewmodeltoggle", cvar="r_drawviewmodel"),
         Row("Fog", "toggle fog_enable; toggle fog_override", cvar="fog_enable")],
    ], more=[[      # with Fog, all of HUD Settings > World > Visibility
        [Row("Water", "toggle mat_drawwater", cvar="mat_drawwater"),
         Row("Water fog", "toggle fog_enable_water_fog", cvar="fog_enable_water_fog"),
         Row("Water particles", "jh_slm_particles_go", state=("Particles", True))],
        [Row("Static props", "toggle r_drawstaticprops", cvar="r_drawstaticprops"),
         Row("Detail props", "toggle r_drawdetailprops", cvar="r_drawdetailprops"),
         Row("Overlay fragments", "toggle r_renderoverlayfragment", cvar="r_renderoverlayfragment"),
         Row("Brush models", "toggle r_drawbrushmodels", cvar="r_drawbrushmodels")],
    ]]),
    Menu("spray", "Spray", "Spray", 110, [
        [Row(text, f"jh_slm_paint_{i}", spray=name) for i, (text, name) in enumerate(SPRAYS, 1)],
        [Row(text, f"jh_slm_mode_{key}", state=(suffix, False)) for key, suffix, text in SPRAY_MODES],
        [Row("Clear sprays", "r_cleardecals permanent")],
    ]),
    # Picks what +jh_spraypaint sprays. The title shows the picked color
    Menu("spraypaint", "SprayPaint", "Spraypaint", 110, COLOR_PAGES[0], more=COLOR_PAGES[1:], fixed=[
        [Row(text, f"jh_slm_pmode_{key}", state=(suffix, False)) for key, suffix, text in SPRAY_MODES],
    ]),
    Menu("timer", "Timer", "Timer", 116, [
        [Row("Set start", "sm_setstart"),
         Row("Clear start", "sm_clearstart"),
         Row("Reset", "sm_restart"),
         Row("Toggle timer", "sm_timer"),
         Row("Noclip", "noclip; sm_noclip"),
         Row("Toggle Tempus HUD", "sm_hud")],
        [Row("Bounce check", "sm_bcheck", closes=True),
         Row("Bounce check 2", "sm_bcheck2", closes=True)],
    ]),
    # Moves the Tempus plugin's speedo. It runs HUD Settings' position aliases, so its preview shows it too
    Menu("speedo", "SpeedoPos", "Speedo Position", 130, [
        [Row("Step size", "jh_slm_step_next", value="Step"),
         Row("Center", "jh_m_tx_pc; jh_slm_moved"),
         Row("Reset", "jh_slm_pos_reset")],
    ], [Row("W/S Vertical", None, value="Y"), Row("A/D Horizontal", None, value="X")], "sm_speedo 1"),     # on, so there's a speedo to see
]

MADE = "Made by tools/build_slot_menus.py: change it there."


def pages(menu):
    return [menu.groups, *menu.more]


def keyed(menu, page=1):
    """A page's groups and the fixed ones, with each row's number key"""
    key, out = 0, []
    for group in [*pages(menu)[page - 1], *menu.fixed]:
        out.append([(key + i, row) for i, row in enumerate(group, 1)])
        key += len(group)
    assert key <= (7 if menu.more else 9), menu.title
    return out


def keys(menu, page=1):
    return [pair for group in keyed(menu, page) for pair in group]


def own_keys(menu, page=1):
    """keys, without the fixed rows after the first page: they only need making once"""
    return [(key, row) for key, row in keys(menu, page) if page == 1 or not is_fixed(menu, key)]


def is_fixed(menu, key):
    return any(row in group for k, row in keys(menu) if k == key for group in menu.fixed)


def row_id(menu, key, page=1):
    """What a row's panels, events and alias end with"""
    return key if page == 1 or is_fixed(menu, key) else f"{page}_{key}"


def write(path, lines):
    open(path, "w", encoding="utf-8", newline="").write("\r\n".join(lines) + "\r\n")
    print("wrote", path)


# ---------------------------------------------------------------------------------------------------------------------
# The panels
# ---------------------------------------------------------------------------------------------------------------------
def block(name, keys, children=(), depth=1):
    pad = "    " * depth
    out = [f'{pad}"{name}"', pad + "{"]
    out += [f'{pad}    "{k}"'.ljust(len(pad) + 36) + f'"{v}"' for k, v in keys]
    for child in children:
        out += block(*child, depth=depth + 1)
    return out + [pad + "}"]


def box(x, y, z, wide, tall):
    return [("XPos", x), ("YPos", y), ("ZPos", z), ("Wide", wide), ("Tall", tall), ("Visible", 1), ("Enabled", 1),
            ("MouseInputEnabled", 0)]


def text(name, label, x, y, wide, color, align="west"):
    return (name, [("ControlName", "CExLabel"), *box(x, y, 4, wide, TEXT_TALL), ("LabelText", label), ("TextAlignment", align),
                   ("Font", "Default"), ("FGColor", color)])


def clip(name, x, y, wide, tall, children):
    return (name, [("ControlName", "EditablePanel"), *box(x, y, 4, wide, tall), ("PaintBackground", 0)], children)


def color_strip(name, color, x, y):
    """Black gets a grey edge, or it wouldn't show on the menu's background"""
    fill = lambda n, c, *place: (n, [("ControlName", "EditablePanel"), *box(*place), ("PaintBackground", 1), ("BGColor_Override", c)])
    edge = 1 if color == "Black" else 0
    return clip(name, x, y, STRIP_WIDE, STRIP_TALL,
                [*([fill("Edge", "m0reGrey", 0, 0, 1, STRIP_WIDE, STRIP_TALL)] if edge else []),
                 fill("Color", f"m0re{color}", edge, edge, 2, STRIP_WIDE - 2 * edge, STRIP_TALL - 2 * edge)])


def cvar_text(name, label, cvar, off, on):
    """Text that's in one color while the cvar is off and another while it's on. It starts CHECK in, after its own check box,
    which the panel it's in clips off (cvar_toggle in tools/menu_controls.py explains the numbers)."""
    return (name, [("ControlName", "CvarToggleCheckButton"), *box(-CHECK, 0, 1, CHECK + STATE_WIDE, TEXT_TALL), ("cvar_name", cvar),
                   ("smallcheckimage", 1), ("textinsetx", -6), ("Font", "Default"), ("LabelText", label), ("PaintBackground", 0),
                   ("FGColor", off), ("defaultFgColor_override", off), ("armedFgColor_override", off),
                   ("selectedFgColor_override", on), ("depressedFgColor_override", on)])


def right_side(menu, key, row, row_y, text_y):
    if row.slot:
        for n in SLOTS:
            name, keys = text(f"{menu.name}{row.slot}_{n}", n, menu.wide - PAD_X - NUMBER_WIDE, text_y, NUMBER_WIDE, "MenuColor", "east")
            yield name, [*keys, ("Alpha", 0 if n else 255)]
    x = menu.wide - STATE_X
    if row.cvar:
        yield clip(f"{menu.name}Cvar_{key}", x, text_y, STATE_WIDE, TEXT_TALL,
                   [cvar_text("Off", "Off", row.cvar, "MenuColor", "Blank"), cvar_text("On", "On", row.cvar, "Blank", "MenuColor")])
    if row.state:
        state, starts_on = row.state
        for label in ("Off", "On"):
            name, keys = text(f"{menu.name}{state}_{label}", label, x, text_y, STATE_WIDE, "MenuColor")
            yield name, [*keys, ("Alpha", 255 if starts_on == (label == "On") else 0)]
    if row.value:
        for part, labels in VALUES[row.value].items():
            for n, label in labels.items():
                name, keys = text(f"{menu.name}{row.value}_{part}{n}", label, menu.wide - VALUE_X, text_y, VALUE_WIDE, "MenuColor")
                yield name, [*keys, ("Alpha", 255 if STARTS.get((row.value, part)) == n else 0)]
    if row.color:
        yield color_strip(f"{menu.name}Strip_{key}", row.color, menu.wide - PAD_X - STRIP_WIDE, row_y + (ROW - STRIP_TALL) // 2)
    if row.spray:
        # The middle of the settings menu's thumbnail, which is square
        image = ("Image", [("ControlName", "ImagePanel"), *box(0, (STRIP_TALL - STRIP_WIDE) // 2, 1, STRIP_WIDE, STRIP_WIDE),
                           ("Image", f"logos/jh/settings/sprays/{row.spray.lower()}"), ("ScaleImage", 1)])
        yield clip(f"{menu.name}Strip_{key}", menu.wide - PAD_X - STRIP_WIDE, row_y + (ROW - STRIP_TALL) // 2, STRIP_WIDE, STRIP_TALL, [image])


def rows(menu, group, y, page=1):
    """A group's panels, with the first row at y"""
    wide = menu.wide - 2 * PAD_X
    for key, row in group:
        rid, text_y, label = row_id(menu, key, page), y + (ROW - TEXT_TALL) // 2, row.text if row in menu.moves else f"{key}. {row.text}"
        yield text(f"{menu.name}Text_{rid}", label, PAD_X, text_y, wide, "ItemColor")
        if not row.closes and row not in menu.moves:
            yield (f"{menu.name}Pulse_{rid}", [("ControlName", "EditablePanel"), *box(PAD_X, text_y, 5, wide, TEXT_TALL),
                                               ("Alpha", 0), ("PaintBackground", 0)],
                   [text(f"Copy{i}", label, 0, 0, wide, "ItemColor") for i in range(1, PULSE_COPIES + 1)])
        yield from right_side(menu, rid, row, y, text_y)
        y += ROW


def panel(menu):
    y, wide = PAD_Y, menu.wide - 2 * PAD_X
    children = [text(f"{menu.name}Title", menu.title, PAD_X, y + (ROW - TEXT_TALL) // 2, wide, "MenuColor")]
    if menu.key == "spraypaint":
        for c in COLORS:
            name, strip, inner = color_strip(f"SprayPaintPicked_{c}", c, menu.wide - PAD_X - STRIP_WIDE, y + (ROW - STRIP_TALL) // 2)
            children.append((name, [*strip, ("Alpha", 255 if c == START_COLOR else 0)], inner))
    y += ROW
    moves = [[(f"Move{row.value}", row) for row in menu.moves]] if menu.moves else []
    if menu.more:
        # Each page is a panel as big as the menu, with its own rows 8 and 9. An animation and the logged file pick the one that shows
        assert len({(len(g), len(sum(g, []))) for g in pages(menu)}) == 1 and not moves, menu.title
        top, y = y, y + sum(GAP + ROW * len(g) for g in menu.groups) + GAP
        for group in keyed(menu)[len(menu.groups):]:
            children += rows(menu, group, y)
            y += ROW * len(group) + GAP
        tall = y + 3 * ROW + PAD_Y
        for page in range(1, len(pages(menu)) + 1):
            inner, row_y = [], top
            for group in keyed(menu, page)[:len(menu.groups)]:
                inner += rows(menu, group, row_y + GAP, page)
                row_y += GAP + ROW * len(group)
            for i, (key, label, turns) in enumerate(((8, "[<]", page > 1), (9, "[>]", page < len(pages(menu))))):
                inner.append(text(f"{menu.name}Text_{row_id(menu, key, page)}", f"{key}. {label}", PAD_X, y + i * ROW + (ROW - TEXT_TALL) // 2,
                                  wide, "ItemColor" if turns else "MenuColor"))
            children.append((f"{menu.name}Page_{page}", [("ControlName", "EditablePanel"), *box(0, 0, 4, menu.wide, tall),
                                                         ("Alpha", 255 if page == 1 else 0), ("PaintBackground", 0)], inner))
        y += 2 * ROW
    else:
        for group in [*moves, *keyed(menu)]:
            children += rows(menu, group, y + GAP)
            y += GAP + ROW * len(group)
        y += GAP
    # White, like SourceMod's exit option
    children.append(text(f"{menu.name}Text_0", "0. [X]", PAD_X, y + (ROW - TEXT_TALL) // 2, wide, "MenuColor"))
    y += ROW
    keys = [("ControlName", "EditablePanel"), *box(5, "cs-0.5", 10, menu.wide, y + PAD_Y), ("Alpha", 0), ("PaintBackground", 1),
            ("PaintBackgroundType", 2), ("BGColor_Override", "MenuBoxBg")]
    return (f"{menu.name}Menu", keys, children)


def panels():
    holder = [("ControlName", "EditablePanel"), *box(0, 0, 1, "f0", 480), ("PaintBackground", 0)]
    write("resource/ui/slotmenus_base.res", [
        "// " + "=" * 117,
        f"// SLOT KEY MENUS. {MADE}",
        "// Hidden until their keys are pressed (hudanimations_slotmenus.txt). Animations can't change a label's text, so each slot",
        "// number is 11 labels in the same place, and only the selected one shows. On and Off are two, or for a cvar, two",
        "// CvarToggleCheckButtons, which follow it by themselves. Pages are panels in the same place.",
        f"// {HOLDER} is a panel of its own in scripts/hudlayout.res, as the game hides HudPlayerStatus while dead or spectating.",
        "// " + "=" * 117,
        '"slotmenus_base.res"', "{", *block(HOLDER, holder, [panel(menu) for menu in MENUS]), "}"])


# ---------------------------------------------------------------------------------------------------------------------
# Animations
# ---------------------------------------------------------------------------------------------------------------------
def animate(name, value, how="Linear", delay=0.0, time=0.0):
    return f"    Animate          {name:<20}    Alpha    {value:<4}    {how:<8}    {delay}    {time}"


# For two events that animate the same panel: both would run at once, as starting one doesn't cancel the other
def stop(name):
    return f"    StopEvent        {name}    0.0"


def event(name, lines):
    return [f"event {name}", "{", *lines, "}", ""]


def in_holder(name, inner, lines):
    return event(name, [f"    RunEventChild    {HOLDER}    {inner}    0.0"]) + event(inner, lines)


def show_state(prefix, on):
    return [animate(f"{prefix}_On", 255 if on else 0), animate(f"{prefix}_Off", 0 if on else 255)]


def animations():
    out = ["// " + "=" * 123, f"// SLOT KEY MENUS. {MADE}", "// " + "=" * 123,
           "// The panels are in resource/ui/slotmenus_base.res, and cfg/jh/binds/slotmenus.cfg runs these.",
           f"// Each event only passes on to one inside {HOLDER}: see hudanimations_pipetimer.txt for why", "",
           "// Opening also takes over the slot keys (jh_slm_opened). It's done from here because testhudanim needs sv_cheats 1: without it,",
           "// the menu can't show, so the keys have to stay as they are."]
    out += event("SlotMenu_Keys", ['    FireCommand      0.0    "engine jh_slm_opened"'])
    for menu in MENUS:
        name = f"{menu.name}Menu"
        out.append(f"// {menu.title}")
        out += event(f"{name}_Open", [f"    RunEventChild    {HOLDER}           {name}_Show    0.0",
                                      "    RunEventChild    MainMenuOverride    SlotMenu_Keys    0.0001"])
        out += event(f"{name}_Show", [stop(f"{name}_Hide"), animate(name, 255, time=FADE_IN)])
        out += in_holder(f"{name}_Close", f"{name}_Hide", [stop(f"{name}_Show"), animate(name, 0, time=FADE_OUT)])
        out.append("// A key was pressed: its text lights up and fades")
        for page in range(1, len(pages(menu)) + 1):
            for key, row in own_keys(menu, page):
                rid = row_id(menu, key, page)
                if not row.closes:
                    out += in_holder(f"{name}_Press_{rid}", f"{name}_Pulse_{rid}", [animate(f"{menu.name}Pulse_{rid}", *step) for step in PULSE])
        if menu.more:
            out.append("// Its pages")
            numbers = range(1, len(pages(menu)) + 1)
            for page in numbers:
                out += in_holder(f"{name}_Page_{page}", f"{name}_PageShow_{page}",
                                 [animate(f"{menu.name}Page_{p}", 255 if p == page else 0) for p in numbers])
    out.append("// Saveloc's selected slots")
    for slot in ("Save", "Tele"):
        for n in SLOTS:
            out += in_holder(f"SavelocMenu_{slot}_{n}", f"SavelocMenu_{slot}Show_{n}",
                             [animate(f"Saveloc{slot}_{i}", 255 if i == n else 0) for i in SLOTS])
    out.append("// Visuals' Map text and Water particles")
    for state in ("MapText", "Particles"):
        for label in ("On", "Off"):
            out += in_holder(f"VisualsMenu_{state}_{label}", f"VisualsMenu_{state}Show_{label}", show_state(f"Visuals{state}", label == "On"))
    for name in ("Spray", "SprayPaint"):
        out.append(f"// {name}'s Fullbright and Wallhack")
        for mode in ("None", *(suffix for _, suffix, _ in SPRAY_MODES)):
            out += in_holder(f"{name}Menu_Mode_{mode}", f"{name}Menu_ModeShow_{mode}",
                             [ln for _, suffix, _ in SPRAY_MODES for ln in show_state(f"{name}{suffix}", suffix == mode)])
    out.append("// SprayPaint's picked color")
    for color in COLORS:
        out += in_holder(f"SprayPaintMenu_Color_{color}", f"SprayPaintMenu_ColorShow_{color}",
                         [animate(f"SprayPaintPicked_{c}", 255 if c == color else 0) for c in COLORS])
    out.append("// Speedo Position's values. Each event picks one label of a part, or none. A digit hides the word and the other way around")
    for value, parts in VALUES.items():
        for part, labels in parts.items():
            for n in labels:
                p = f"SpeedoPos{value}_"
                others = [f"{p}{o}{i}" for o in parts if o != part and "Word" in (o, part) for i in parts[o]]
                out += in_holder(f"SpeedoPosMenu_{value}_{part}{n}", f"SpeedoPosMenu_{value}Show_{part}{n}",
                                 [animate(f"{p}{part}{i}", 255 if i == n else 0) for i in labels] + [animate(o, 0) for o in others])
    write("scripts/animations/hudanimations_slotmenus.txt", out[:-1])


# ---------------------------------------------------------------------------------------------------------------------
# Binds
# ---------------------------------------------------------------------------------------------------------------------
def alpha(name, value):
    """Logs a panel's alpha"""
    return [f"echo {name}", "echo {", "echo Alpha", f"echo {value}", "echo }"]


def config():
    out, names = [], set()

    def add(name, *commands):
        line = "; ".join(commands)
        assert len(name) <= 31 and name not in names, name
        assert len(line) + len(name) + 9 <= 510, (name, len(line))
        names.add(name)
        out.append(f'alias {name} "{line}"')

    def note(*lines):
        out.extend(["", *(f"// {ln}" for ln in lines)])

    rule = "//" + "=" * 118
    out += [rule, f"// SLOT KEY MENUS (Jump Mode). {MADE}", rule, "// BIND THESE", "//-------------",
            *(f"// jh_{menu.key}menu".ljust(24) + "open or close" for menu in MENUS),
            "// jh_slot1 to jh_slot10 (10 is the 0 key)", "//-------------",
            "// They need sv_cheats 1. Without it, the slot keys keep working as normal.",
            "// jh_slot1 to 3 are also set by each mode (cfg/jh/modes/jump.cfg, casual.cfg), which turn these on and off."]
    add("jh_slm_none", "")
    for menu in MENUS:
        add(f"jh_{menu.key}menu", f"jh_slm_{menu.key}")

    note("Jump Mode turns them on. Casual Mode turns them off, before setting its own jh_slot1 to 3")
    add("jh_slm_on", "alias jh_slm_ready jh_slm_ready_on", "jh_slm_exit")
    add("jh_slm_off", "alias jh_slm_ready jh_slm_ready_off", "jh_slm_exit")
    note("What the menus' binds do while none is open")
    add("jh_slm_ready_on", *(f"alias jh_slm_{menu.key} jh_slm_{menu.key}_open" for menu in MENUS))
    add("jh_slm_ready_off", *(f"alias jh_slm_{menu.key} jh_slm_none" for menu in MENUS))

    note("Closes the open one. Clearing jh_slm_opened means closing it before it has opened can't leave the slot keys taken.")
    add("jh_slm_close", "alias jh_slm_opened jh_slm_none", "alias jh_slm_new jh_slm_none", "jh_slm_ready", "jh_slm_keys_slots",
        "jh_slm_moves", "jh_slm_hide", "alias jh_slm_hide jh_slm_none", "jh_slm_clear")
    add("jh_slm_hide", "")
    note("Closing for good, not to open another. If the Tempus speedo was moved, its background follows with a HUD reload. When",
         "another menu opens instead, that waits until it's logged (jh_slm_<menu>_take), or the reload would hide it.")
    add("jh_slm_exit", "jh_slm_close", "jh_slm_reload")
    add("jh_slm_moved", "alias jh_slm_reload jh_slm_reload_now")
    add("jh_slm_reload_now", "alias jh_slm_reload jh_slm_none", "hud_reloadscheme")
    add("jh_slm_reload", "")
    add("jh_slm_keys_slots", *(f"alias jh_slot{k} jhj_slot{k}" for k in (1, 2, 3)), *(f"alias jh_slot{k} slot{k}" for k in range(4, 11)))

    note("The open menu is logged, so it's still there after hud_reloadscheme. Empty means closed. #based by resource/ui/slotmenus.res")
    add("jh_slm_clear", "sixense_clear_bindings", "sixense_write_bindings jumphud/jh_slotmenus.txt")
    add("jh_slm_log", "con_logfile cfg/jumphud/jh_slotmenus.txt")
    add("jh_slm_write", "jh_slm_clear", "jh_slm_log", "echo X", "echo {", f"echo {HOLDER}", "echo {", "jh_slm_part", "echo }}}", "console_unlog")
    note("Runs when something a menu shows has changed (jh_slm_new, while one is open)")
    add("jh_slm_update", "jh_slm_anims", "jh_slm_write")

    note("Opens Speedo Position, or keeps it open: HUD Settings' Move Speedo button. In Casual Mode it does nothing, like its bind")
    add("jh_slm_speedo_show", "jh_slm_close", "jh_speedomenu")

    # The animations and logged parts that show each menu's state
    # With pages, the logged parts are inside the page's block, so they're listed per page
    page_shows = {"visuals": (["maptext"], ["particles"]), "spraypaint": ([],) * len(COLOR_PAGES)}
    fixed_shows = {"spraypaint": ["pcolor", "pmode"]}
    add("jh_slm_page_show", "echo Alpha", "echo 255")
    add("jh_slm_page_hide", "echo Alpha", "echo 0")
    shows = {"saveloc": ["save", "tele"], "visuals": ["maptext", "particles"], "spray": ["mode"], "spraypaint": ["pcolor", "pmode"], "timer": [], "speedo": ["y", "x", "step"]}
    for menu in MENUS:
        m, name = f"jh_slm_{menu.key}", f"{menu.name}Menu"
        note(f"{menu.title}. Opening closes any other, shows the menu's state, then the menu. {name}_Open runs jh_slm_opened, which",
             "takes the slot keys.")
        add(f"{m}_open", "jh_slm_close", *([f"{m}_set_1"] if menu.more else []), f"alias jh_slm_opened {m}_take", f"alias jh_slm_hide testhudanim {name}_Close", f"{m}_anims",
            f"testhudanim {name}_Open")
        add(f"{m}_take", "alias jh_slm_opened jh_slm_none", f"alias {m} jh_slm_exit", f"alias jh_slm_anims {m}_anims",
            f"alias jh_slm_part {m}_part", "alias jh_slm_new jh_slm_update", f"{m}_keys", *(["jh_slm_moves_on"] if menu.moves else []), "jh_slm_write", "jh_slm_reload", *([menu.runs] if menu.runs else []))
        add(f"{m}_anims", *([f"{m}_page_anim"] if menu.more else []), *(f"jh_slm_{s}_anim" for s in shows[menu.key]))
        parts = [f"jh_slm_{s}_part" for s in shows[menu.key]]
        if menu.more:
            parts = [c for page, inside in enumerate(page_shows[menu.key], 1)
                     for c in (f"echo {menu.name}Page_{page}", "echo {", f"{m}_page_{page}", *(f"jh_slm_{s}_part" for s in inside), "echo }")]
            parts += [f"jh_slm_{s}_part" for s in fixed_shows.get(menu.key, [])]
        add(f"{m}_part", f"echo {name}", "echo {", "echo Alpha", "echo 255", *parts)
        for page in range(1, len(pages(menu)) + 1):
            page_rows = keys(menu, page)
            runs = {k: f"{m}_{row_id(menu, k, page)}" for k, _ in page_rows}
            if menu.more:
                numbers = range(1, len(pages(menu)) + 1)
                runs.update({k: f"{m}_go_{p}" for k, p in ((8, page - 1), (9, page + 1)) if p in numbers})
                add(f"{m}_set_{page}", f"alias {m}_keys {m}_keys_{page}", f"alias {m}_page_anim testhudanim {name}_Page_{page}",
                    *(f"alias {m}_page_{p} jh_slm_page_{'show' if p == page else 'hide'}" for p in numbers))
                add(f"{m}_go_{page}", f"{m}_set_{page}", f"{m}_keys", "jh_slm_new")
            add(f"{m}_keys_{page}" if menu.more else f"{m}_keys",
                *(f"alias jh_slot{k} {runs.get(k, 'jh_slm_none')}" for k in range(1, 10)), "alias jh_slot10 jh_slm_exit")
            for key, row in own_keys(menu, page):
                # Closing first gives the slot keys back before the server's menu needs them
                rid = row_id(menu, key, page)
                add(f"{m}_{rid}", *(["jh_slm_close", row.command] if row.closes else [row.command, f"testhudanim {name}_Press_{rid}"]))

    for slot, what in (("save", "Save"), ("tele", "Tele")):
        note(f"Saveloc's {slot} slots. jh_{slot}_<n> (saveloc.cfg) runs jh_slm_{slot}_<n>, so the pause menu and this one pick the same slot")
        for n in SLOTS:
            add(f"jh_slm_{slot}_{n}", f"alias jh_slm_{slot}_next jh_{slot}_{(n + 1) % 11}", f"alias jh_slm_{slot}_prev jh_{slot}_{(n - 1) % 11}",
                f"alias jh_slm_{slot}_anim testhudanim SavelocMenu_{what}_{n}", f"alias jh_slm_{slot}_part jh_slm_{slot}_part_{n}",
                "jh_slm_new")
        add(f"jh_slm_{slot}_part_0", "")
        for n in SLOTS[1:]:
            add(f"jh_slm_{slot}_part_{n}", *alpha(f"Saveloc{what}_0", 0), *alpha(f"Saveloc{what}_{n}", 255))

    note("Visuals' Map text. jh_hudmessage_toggle (cfg/jh/settings/health_maptext.cfg) runs these, so the pause menu's button counts too")
    for state in ("on", "off"):
        add(f"jh_slm_maptext_{state}", f"alias jh_slm_maptext_anim testhudanim VisualsMenu_MapText_{state.title()}",
            f"alias jh_slm_maptext_part jh_slm_maptext_p_{state}", "jh_slm_new")
    add("jh_slm_maptext_p_on", "")
    add("jh_slm_maptext_p_off", *alpha("VisualsMapText_On", 0), *alpha("VisualsMapText_Off", 255))

    note("Visuals' Water particles. jh_water_particles_<on|off> (cfg/jh/settings/visuals.cfg) runs these, so HUD Settings counts too.",
         "Its key also sets HUD Settings' checkbox, reloads the particles' materials, and reloads the HUD when the menu closes, so",
         "the checkbox shows it")
    for state, other in (("on", "off"), ("off", "on")):
        add(f"jh_slm_particles_{state}", f"alias jh_slm_particles_anim testhudanim VisualsMenu_Particles_{state.title()}",
            f"alias jh_slm_particles_part jh_slm_particles_p_{state}", f"alias jh_slm_particles_go jh_slm_particles_to_{other}", "jh_slm_new")
        add(f"jh_slm_particles_to_{state}", f"jh_water_particles_{state}", f"jh_m_drawwaterparticles_{state}", "jh_reloadwaterparticles",
            "jh_slm_moved")
    add("jh_slm_particles_p_on", "")
    add("jh_slm_particles_p_off", *alpha("VisualsParticles_On", 0), *alpha("VisualsParticles_Off", 255))

    note("Spray's Fullbright and Wallhack. They pick which version of each spray its key uses. No spray is both, so each turns the other",
         "off. jh_slm_mode_<fb|wh> is what its key runs next")
    for mode, suffix in [("none", ""), *((key, suffix) for key, suffix, _ in SPRAY_MODES)]:
        add(f"jh_slm_set_{mode}", *(f"alias jh_slm_paint_{i} sm_spray {name}{suffix}" for i, (_, name) in enumerate(SPRAYS, 1)),
            f"jh_slm_set_{mode}_2")
        add(f"jh_slm_set_{mode}_2", *(f"alias jh_slm_mode_{key} jh_slm_set_{'none' if key == mode else key}" for key, _, _ in SPRAY_MODES),
            f"alias jh_slm_mode_anim testhudanim SprayMenu_Mode_{suffix or 'None'}", f"alias jh_slm_mode_part jh_slm_mode_p_{mode}",
            "jh_slm_new")
        add(f"jh_slm_mode_p_{mode}", *(alpha(f"Spray{suffix}_On", 255) + alpha(f"Spray{suffix}_Off", 0) if suffix else [""]))

    note("Spraypaint's color, and its Fullbright and Wallhack, which turn each other off. +jh_spraypaint (which spraypaint.cfg leaves to",
         "this) runs the mode's +jh_slm_paint<_mode>, and each color sets all three. -jh_spraypaint in spraypaint.cfg stops them all")
    for c in COLORS:
        n = c.lower()
        add(f"jh_slm_pcolor_{n}", f"alias +jh_slm_paint +jh_spraypaint_{c}",
            *(f"alias +jh_slm_paint_{key} +jh_spraypaint_{c}{suffix}" for key, suffix, _ in SPRAY_MODES),
            f"alias jh_slm_pcolor_anim testhudanim SprayPaintMenu_Color_{c}", f"alias jh_slm_pcolor_part jh_slm_pcolor_p_{n}", "jh_slm_new")
        add(f"jh_slm_pcolor_p_{n}", *([""] if c == START_COLOR else
                                      alpha(f"SprayPaintPicked_{START_COLOR}", 0) + alpha(f"SprayPaintPicked_{c}", 255)))
    for mode, suffix in [("none", ""), *((key, suffix) for key, suffix, _ in SPRAY_MODES)]:
        add(f"jh_slm_pset_{mode}", f"alias +jh_spraypaint +jh_slm_paint{'_' + mode if suffix else ''}",
            *(f"alias jh_slm_pmode_{key} jh_slm_pset_{'none' if key == mode else key}" for key, _, _ in SPRAY_MODES),
            f"alias jh_slm_pmode_anim testhudanim SprayPaintMenu_Mode_{suffix or 'None'}", f"alias jh_slm_pmode_part jh_slm_pmode_p_{mode}",
            "jh_slm_new")
        add(f"jh_slm_pmode_p_{mode}", *(alpha(f"SprayPaint{suffix}_On", 255) + alpha(f"SprayPaint{suffix}_Off", 0) if suffix else [""]))

    note("Speedo Position takes the movement keys (and the null movement ones) while it's open. Only the presses: releasing a key",
         "still does what it did, so one that was held when the menu opened doesn't get stuck. Jump Mode picks jh_slm_moves_side",
         "(cfg/jh/modes/keys.cfg, keys_mirror.cfg).")
    ways = {"forward": "up", "back": "down", "moveleft": "left", "moveright": "right"}
    add("jh_slm_moves_on", "alias jh_slm_moves jh_slm_moves_off", *(f"alias +jh_{k} jh_slm_go_{way}" for k, way in ways.items()), "jh_slm_moves_on_2")
    add("jh_slm_moves_on_2", *(f"alias +jh_null_{k} jh_slm_go_{way}" for k, way in ways.items()))
    add("jh_slm_moves", "")
    add("jh_slm_moves_off", "alias jh_slm_moves jh_slm_none",
        *(f"alias +jh_{null}{k} +jhj_{null}{k}" for null in ("", "null_") for k in ("forward", "back")), "jh_slm_moves_side")
    for side, (left, right) in (("normal", ("moveleft", "moveright")), ("mirror", ("moveright", "moveleft"))):
        add(f"jh_slm_side_{side}", *(f"alias +jh_{null}{k} +jhj_{null}{to}" for null in ("", "null_") for k, to in (("moveleft", left), ("moveright", right))))
    add("jh_slm_moves_side", "jh_slm_side_normal")
    note("Each press runs one of the settings menu's position steps (jh_m_t<y|x>_k<0-3>: -.10, -.01, +.01, +.10 in settings_menu.cfg)")
    for way in ways.values():
        add(f"jh_slm_go_{way}", f"jh_slm_{way}", "jh_slm_moved")
    for size, other, low, high in ((1, 10, 1, 2), (10, 1, 0, 3)):
        add(f"jh_slm_step_{size}", f"alias jh_slm_up jh_m_ty_k{low}", f"alias jh_slm_down jh_m_ty_k{high}", f"alias jh_slm_left jh_m_tx_k{low}",
            f"alias jh_slm_right jh_m_tx_k{high}", f"alias jh_slm_step_next jh_slm_step_{other}",
            f"alias jh_slm_step_anim testhudanim SpeedoPosMenu_Step_Size{size}", f"alias jh_slm_step_part jh_slm_step_p_{size}", "jh_slm_new")
    add("jh_slm_step_p_1", "")
    add("jh_slm_step_p_10", *alpha("SpeedoPosStep_Size1", 0), *alpha("SpeedoPosStep_Size10", 255))
    note("Reset puts the plugin's own position back and empties the saved one, in HUD Settings too")
    add("jh_slm_pos_reset", "jh_tspeedo_yp_reset", "jh_tspeedo_xp_reset", *(f"jh_m_tspeedo{a}off{o}_clear" for a in "yx" for o in ("", "_o")),
        "jh_m_ty_sd", "jh_m_tx_sd", "jh_tspeedo_defaults", "jh_slm_moved")
    note("The positions it shows. settings_menu.cfg runs jh_slm_<y|x>_<n> when one is picked and when the game starts, d for none")
    for a in "yx":
        for v in ["d", *(range(101) if a == "y" else TS.XS)]:
            words = {"d": "Default", TS.CENTER: "Center"}
            shown = [("Word", words[v])] if v in words else list(zip("ITH", f"{v:03}"))
            labels = [f"{part}{n}" for part, n in shown]
            add(f"jh_slm_{a}_{v}", f"alias jh_slm_{a}_anim jh_slm_{a}_a_{v}", f"alias jh_slm_{a}_part jh_slm_{a}_p_{v}", "jh_slm_new")
            add(f"jh_slm_{a}_a_{v}", *(f"testhudanim SpeedoPosMenu_{a.upper()}_{n}" for n in labels))
            add(f"jh_slm_{a}_p_{v}", *([""] if v == "d" else alpha(f"SpeedoPos{a.upper()}_WordDefault", 0)
                                        + [c for n in labels for c in alpha(f"SpeedoPos{a.upper()}_{n}", 255)]))

    note("Start closed and off until a mode loads, on slot 0 like jh_saveloc and jh_tele, with map text on (jh_setup.cfg turns it on too)")
    out += ["jh_slm_off", "jh_slm_save_0", "jh_slm_tele_0", "jh_slm_maptext_on", "jh_slm_particles_on", "jh_slm_set_none", f"jh_slm_pcolor_{START_COLOR.lower()}", "jh_slm_pset_none",
            "jh_slm_step_1", "jh_slm_y_d", "jh_slm_x_d"]
    write("cfg/jh/binds/slotmenus.cfg", out)


if __name__ == "__main__":
    panels()
    animations()
    config()
