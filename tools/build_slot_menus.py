"""Builds the in-game slot key menus (Jump Mode): Saveloc, Visuals, Spray and Timer. The player binds a key to each one
(jh_savelocmenu, jh_visualsmenu, jh_spraymenu, jh_timermenu), which opens and closes it, and their slot keys to jh_slot1 to
jh_slot10. While a menu is open, those keys run its options. Only one is open at a time. It writes:
  resource/ui/slotmenus_base.res                  the panels (slotmenus.res #bases it after the logged file)
  scripts/animations/hudanimations_slotmenus.txt  what shows and hides their parts
  cfg/jh/binds/slotmenus.cfg                      the binds and what the keys do
They're styled like SourceMod's menus, which TF2's HudMenu draws: the same font (Default, the Mono Font), colors (MenuColor,
ItemColor and MenuBoxBg in colors_scheme.res) and brighter text when an option is picked.
Usage, from the HUD root: python tools/build_slot_menus.py
"""
from collections import namedtuple

SLOTS = range(11)
PAD_X, PAD_Y = 8, 7
ROW, GAP = 10, 7            # a row (as in HudMenu, with the default Mono Font), and the space between groups
TEXT_TALL = 20              # labels, centered on their row
NUMBER_WIDE = 30
# On and Off start here from the menu's right edge, and aren't right-aligned like the slot numbers: a CvarToggleCheckButton is
# always west. "Off" is 16 wide in the widest Mono Font.
STATE_X, STATE_WIDE = 25, 24
CHECK = 14                  # where a CvarToggleCheckButton's text starts: see cvar_toggle in tools/menu_controls.py
STRIP_WIDE, STRIP_TALL = 24, 8
# HudMenu shows a picked option by drawing its text up to 7 more times on top, which makes ItemColor solid and the edges bolder.
# Here, 4 copies in one panel show at once and fade. The game's MenuPulse lasts a second, too long for a menu that stays open.
PULSE_COPIES = 4
PULSE = [(255, "Linear", 0.0, 0.0), (0, "Linear", 0.0, 0.3)]     # alpha, interpolator, delay, time

# What a row shows on its right:
#   slot   "Save" or "Tele": the selected slot's number
#   cvar   On or Off, read from the cvar itself, so it's right whatever changed it
#   state  On or Off, for what isn't a cvar: an animation and the logged file set it. (name, starts on)
#   spray  a strip of the spray's texture
# closes: picking it closes the menu first, for a command that opens a server menu in the same place
Row = namedtuple("Row", "text command slot cvar state spray closes", defaults=(None,) * 5)
# key: in its aliases. name: starts its panels and events
Menu = namedtuple("Menu", "key name title wide groups")

SPRAYS = [("Wood", "Wood"), ("WoodL", "WoodL"), ("Concrete", "Concrete"), ("Dev Blu", "DevBlu"), ("Dev Red", "DevRed")]
SPRAY_MODES = [("fb", "FB", "Fullbright"), ("wh", "WH", "Wallhack")]     # alias, the spray name's suffix, text

MENUS = [
    Menu("saveloc", "Saveloc", "Saveloc", 110, [
        [Row("Save to", "jh_saveloc", slot="Save"),
         Row("Next save", "jh_slm_save_next"),
         Row("Previous save", "jh_slm_save_prev")],
        [Row("Teleport to", "jh_tele", slot="Tele"),
         Row("Next tele", "jh_slm_tele_next"),
         Row("Previous tele", "jh_slm_tele_prev")],
    ]),
    Menu("visuals", "Visuals", "Visuals", 110, [
        [Row("Toggle triggers", "jh_showtriggers"),
         Row("Fullbright", "toggle mat_fullbright", cvar="mat_fullbright"),
         Row("Clip brushes", "toggle r_drawclipbrushes 0 2", cvar="r_drawclipbrushes"),
         Row("Luxels", "toggle mat_luxels", cvar="mat_luxels")],
        # Map text is in hudlayout.res, so it needs a reload. The logged file keeps the menu open
        [Row("Map text", "jh_hudmessage_toggle; hud_reloadscheme", state=("MapText", True)),
         Row("Viewmodels", "jh_viewmodeltoggle", cvar="r_drawviewmodel")],
    ]),
    Menu("spray", "Spray", "Spray", 110, [
        [Row(text, f"jh_slm_paint_{i}", spray=name) for i, (text, name) in enumerate(SPRAYS, 1)],
        [Row(text, f"jh_slm_mode_{key}", state=(suffix, False)) for key, suffix, text in SPRAY_MODES],
        [Row("Clear sprays", "r_cleardecals permanent")],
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
]

MADE = "Made by tools/build_slot_menus.py: change it there."


def keyed(menu):
    """Its groups, with each row's number key"""
    key, out = 0, []
    for group in menu.groups:
        out.append([(key + i, row) for i, row in enumerate(group, 1)])
        key += len(group)
    assert key <= 9, menu.title
    return out


def keys(menu):
    return [pair for group in keyed(menu) for pair in group]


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
    if row.spray:
        # The middle of the settings menu's thumbnail, which is square
        image = ("Image", [("ControlName", "ImagePanel"), *box(0, (STRIP_TALL - STRIP_WIDE) // 2, 1, STRIP_WIDE, STRIP_WIDE),
                           ("Image", f"logos/jh/settings/sprays/{row.spray.lower()}"), ("ScaleImage", 1)])
        yield clip(f"{menu.name}Strip_{key}", menu.wide - PAD_X - STRIP_WIDE, row_y + (ROW - STRIP_TALL) // 2, STRIP_WIDE, STRIP_TALL, [image])


def panel(menu):
    y, wide = PAD_Y, menu.wide - 2 * PAD_X
    children = [text(f"{menu.name}Title", menu.title, PAD_X, y + (ROW - TEXT_TALL) // 2, wide, "MenuColor")]
    y += ROW
    for group in [*keyed(menu), [(0, Row("Close", None))]]:
        y += GAP
        for key, row in group:
            text_y, label = y + (ROW - TEXT_TALL) // 2, f"{key}. {row.text}"
            # Close is white, like SourceMod's exit option
            children.append(text(f"{menu.name}Text_{key}", label, PAD_X, text_y, wide, "ItemColor" if key else "MenuColor"))
            if key and not row.closes:
                children.append((f"{menu.name}Pulse_{key}", [("ControlName", "EditablePanel"), *box(PAD_X, text_y, 5, wide, TEXT_TALL),
                                                             ("Alpha", 0), ("PaintBackground", 0)],
                                 [text(f"Copy{i}", label, 0, 0, wide, "ItemColor") for i in range(1, PULSE_COPIES + 1)]))
            children += right_side(menu, key, row, y, text_y)
            y += ROW
    keys = [("ControlName", "EditablePanel"), *box(5, "cs-0.5", 10, menu.wide, y + PAD_Y), ("Alpha", 0), ("PaintBackground", 1),
            ("PaintBackgroundType", 2), ("BGColor_Override", "MenuBoxBg")]
    return block(f"{menu.name}Menu", keys, children)


def panels():
    write("resource/ui/slotmenus_base.res", [
        "// " + "=" * 117,
        f"// SLOT KEY MENUS. {MADE}",
        "// Hidden until their keys are pressed (hudanimations_slotmenus.txt). Animations can't change a label's text, so each slot",
        "// number is 11 labels in the same place, and only the selected one shows. On and Off are two, or for a cvar, two",
        "// CvarToggleCheckButtons, which follow it by themselves.",
        "// " + "=" * 117,
        '"slotmenus_base.res"', "{", *(line for menu in MENUS for line in panel(menu)), "}"])


# ---------------------------------------------------------------------------------------------------------------------
# Animations
# ---------------------------------------------------------------------------------------------------------------------
def animate(name, value, how="Linear", delay=0.0, time=0.0):
    return f"    Animate          {name:<20}    Alpha    {value:<4}    {how:<8}    {delay}    {time}"


def event(name, lines):
    return [f"event {name}", "{", *lines, "}", ""]


def in_status(name, inner, lines):
    return event(name, [f"    RunEventChild    HudPlayerStatus    {inner}    0.0"]) + event(inner, lines)


def show_state(prefix, on):
    return [animate(f"{prefix}_On", 255 if on else 0), animate(f"{prefix}_Off", 0 if on else 255)]


def animations():
    out = ["// " + "=" * 123, f"// SLOT KEY MENUS. {MADE}", "// " + "=" * 123,
           "// The panels are in resource/ui/slotmenus_base.res, and cfg/jh/binds/slotmenus.cfg runs these.",
           "// Each event only passes on to one inside HudPlayerStatus: see hudanimations_pipetimer.txt for why", "",
           "// Opening also takes over the slot keys (jh_slm_opened). It's done from here because testhudanim needs sv_cheats 1: without it,",
           "// the menu can't show, so the keys have to stay as they are."]
    out += event("SlotMenu_Keys", ['    FireCommand      0.0    "engine jh_slm_opened"'])
    for menu in MENUS:
        name = f"{menu.name}Menu"
        out.append(f"// {menu.title}")
        out += event(f"{name}_Open", [f"    RunEventChild    HudPlayerStatus     {name}_Show    0.0",
                                      "    RunEventChild    MainMenuOverride    SlotMenu_Keys    0.0001"])
        out += event(f"{name}_Show", [animate(name, 255)])
        out += in_status(f"{name}_Close", f"{name}_Hide", [animate(name, 0)])
        out.append("// A key was pressed: its text lights up and fades")
        for key, row in keys(menu):
            if not row.closes:
                out += in_status(f"{name}_Press_{key}", f"{name}_Pulse_{key}", [animate(f"{menu.name}Pulse_{key}", *step) for step in PULSE])
    out.append("// Saveloc's selected slots")
    for slot in ("Save", "Tele"):
        for n in SLOTS:
            out += in_status(f"SavelocMenu_{slot}_{n}", f"SavelocMenu_{slot}Show_{n}",
                             [animate(f"Saveloc{slot}_{i}", 255 if i == n else 0) for i in SLOTS])
    out.append("// Visuals' Map text")
    for label in ("On", "Off"):
        out += in_status(f"VisualsMenu_MapText_{label}", f"VisualsMenu_MapTextShow_{label}", show_state("VisualsMapText", label == "On"))
    out.append("// Spray's Fullbright and Wallhack")
    for mode in ("None", *(suffix for _, suffix, _ in SPRAY_MODES)):
        out += in_status(f"SprayMenu_Mode_{mode}", f"SprayMenu_ModeShow_{mode}",
                         [ln for _, suffix, _ in SPRAY_MODES for ln in show_state(f"Spray{suffix}", suffix == mode)])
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
        out.append(f'alias {name}'.ljust(30) + f' "{line}"')

    def note(*lines):
        out.extend(["", *(f"// {ln}" for ln in lines)])

    rule = "//" + "=" * 118
    out += [rule, f"// SLOT KEY MENUS (Jump Mode). {MADE}", rule, "// BIND THESE", "//-------------",
            *(f"// jh_{menu.key}menu".ljust(24) + "open or close" for menu in MENUS),
            "// jh_slot1 to jh_slot10 (10 is the 0 key)", "//-------------",
            "// They need sv_cheats 1, like the input display. Without it, the slot keys keep working as normal.",
            "// jh_slot1 to 3 are also set by each mode (cfg/jh/modes/jump_keys.cfg, casual_keys.cfg), which turn these on and off."]
    add("jh_slm_none", "")
    for menu in MENUS:
        add(f"jh_{menu.key}menu", f"jh_slm_{menu.key}")

    note("Jump Mode turns them on. Casual Mode turns them off, before setting its own jh_slot1 to 3")
    add("jh_slm_on", "alias jh_slm_ready jh_slm_ready_on", "jh_slm_close")
    add("jh_slm_off", "alias jh_slm_ready jh_slm_ready_off", "jh_slm_close")
    note("What the menus' binds do while none is open")
    add("jh_slm_ready_on", *(f"alias jh_slm_{menu.key} jh_slm_{menu.key}_open" for menu in MENUS))
    add("jh_slm_ready_off", *(f"alias jh_slm_{menu.key} jh_slm_none" for menu in MENUS))

    note("Closes the open one. Clearing jh_slm_opened means closing it before it has opened can't leave the slot keys taken.")
    add("jh_slm_close", "alias jh_slm_opened jh_slm_none", "alias jh_slm_new jh_slm_none", "jh_slm_ready", "jh_slm_keys_slots",
        "jh_slm_hide", "alias jh_slm_hide jh_slm_none", "jh_slm_clear")
    add("jh_slm_hide", "")
    add("jh_slm_keys_slots", *(f"alias jh_slot{k} jhj_slot{k}" for k in (1, 2, 3)), *(f"alias jh_slot{k} slot{k}" for k in range(4, 11)))

    note("The open menu is logged, so it's still there after hud_reloadscheme. Empty means closed. #based by resource/ui/slotmenus.res")
    add("jh_slm_clear", "sixense_clear_bindings", "sixense_write_bindings jumphud/jh_slotmenus.txt")
    add("jh_slm_log", "con_logfile cfg/jumphud/jh_slotmenus.txt")
    add("jh_slm_write", "jh_slm_clear", "jh_slm_log", "echo X", "echo {", "jh_slm_part", "echo }}", "console_unlog")
    note("Runs when something a menu shows has changed (jh_slm_new, while one is open)")
    add("jh_slm_update", "jh_slm_anims", "jh_slm_write")

    # The animations and logged parts that show each menu's state
    shows = {"saveloc": ["save", "tele"], "visuals": ["maptext"], "spray": ["mode"], "timer": []}
    for menu in MENUS:
        m, name = f"jh_slm_{menu.key}", f"{menu.name}Menu"
        note(f"{menu.title}. Opening closes any other, shows the menu's state, then the menu. {name}_Open runs jh_slm_opened, which",
             "takes the slot keys.")
        add(f"{m}_open", "jh_slm_close", f"alias jh_slm_opened {m}_take", f"alias jh_slm_hide testhudanim {name}_Close", f"{m}_anims",
            f"testhudanim {name}_Open")
        add(f"{m}_take", "alias jh_slm_opened jh_slm_none", f"alias {m} jh_slm_close", f"alias jh_slm_anims {m}_anims",
            f"alias jh_slm_part {m}_part", "alias jh_slm_new jh_slm_update", f"{m}_keys", "jh_slm_write")
        add(f"{m}_anims", *(f"jh_slm_{s}_anim" for s in shows[menu.key]))
        add(f"{m}_part", f"echo {name}", "echo {", "echo Alpha", "echo 255", *(f"jh_slm_{s}_part" for s in shows[menu.key]))
        rows = keys(menu)
        add(f"{m}_keys", *(f"alias jh_slot{k} {m}_{k}" for k, _ in rows),
            *(f"alias jh_slot{k} jh_slm_none" for k in range(len(rows) + 1, 10)), "alias jh_slot10 jh_slm_close")
        for key, row in rows:
            # Closing first gives the slot keys back before the server's menu needs them
            add(f"{m}_{key}", *(["jh_slm_close", row.command] if row.closes else [row.command, f"testhudanim {name}_Press_{key}"]))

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

    note("Spray's Fullbright and Wallhack. They pick which version of each spray its key uses. No spray is both, so each turns the other",
         "off. jh_slm_mode_<fb|wh> is what its key runs next")
    for mode, suffix in [("none", ""), *((key, suffix) for key, suffix, _ in SPRAY_MODES)]:
        add(f"jh_slm_set_{mode}", *(f"alias jh_slm_paint_{i} sm_spray {name}{suffix}" for i, (_, name) in enumerate(SPRAYS, 1)),
            f"jh_slm_set_{mode}_2")
        add(f"jh_slm_set_{mode}_2", *(f"alias jh_slm_mode_{key} jh_slm_set_{'none' if key == mode else key}" for key, _, _ in SPRAY_MODES),
            f"alias jh_slm_mode_anim testhudanim SprayMenu_Mode_{suffix or 'None'}", f"alias jh_slm_mode_part jh_slm_mode_p_{mode}",
            "jh_slm_new")
        add(f"jh_slm_mode_p_{mode}", *(alpha(f"Spray{suffix}_On", 255) + alpha(f"Spray{suffix}_Off", 0) if suffix else [""]))

    note("Start closed and off until a mode loads, on slot 0 like jh_saveloc and jh_tele, with map text on (jh_setup.cfg turns it on too)")
    out += ["jh_slm_off", "jh_slm_save_0", "jh_slm_tele_0", "jh_slm_maptext_on", "jh_slm_set_none"]
    write("cfg/jh/binds/slotmenus.cfg", out)


if __name__ == "__main__":
    panels()
    animations()
    config()
