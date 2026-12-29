"""Builds the in-game saveloc menu (Jump Mode): the player binds a key to jh_savelocmenu, which opens and closes it, and
their slot keys to jh_slot1 to jh_slot10. While it's open, those keys save, teleport and pick slots. It writes:
  resource/ui/savelocmenu_base.res                  the panel (savelocmenu.res #bases it after its logged file)
  scripts/animations/hudanimations_savelocmenu.txt  what shows and hides its parts
  cfg/jh/binds/savelocmenu.cfg                      the binds and what the keys do
It's styled like SourceMod's menus, which TF2's HudMenu draws: the same font (Default, the Mono Font), colors (MenuColor, ItemColor
and MenuBoxBg in colors_scheme.res) and brighter text when an option is picked.
Usage, from the HUD root: python tools/build_saveloc_menu.py
"""
SLOTS = range(11)
WIDE = 110
PAD_X, PAD_Y = 8, 7
ROW, GAP = 10, 7            # a row (as in HudMenu, with the default Mono Font), and the space between groups
TEXT_TALL = 20              # labels, centered on their row
NUMBER_WIDE = 30
# HudMenu shows a picked option by drawing its text up to 7 more times on top, which makes ItemColor solid and the edges bolder.
# Here, 4 copies in one panel show at once and fade. The game's MenuPulse lasts a second, too long for a menu that stays open.
PULSE_COPIES = 4
PULSE = [(255, "Linear", 0.0, 0.0), (0, "Linear", 0.0, 0.3)]     # alpha, interpolator, delay, time
# (key, text, which selected slot it shows)
GROUPS = [
    [(1, "Save to", "Save"), (2, "Next save", None), (3, "Previous save", None)],
    [(4, "Teleport to", "Tele"), (5, "Next tele", None), (6, "Previous tele", None)],
    [(0, "Close", None)],
]

MADE = "Made by tools/build_saveloc_menu.py: change it there."


def write(path, lines):
    open(path, "w", encoding="utf-8", newline="").write("\r\n".join(lines) + "\r\n")
    print("wrote", path)


# ---------------------------------------------------------------------------------------------------------------------
# The panel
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


def panel():
    children, y, wide = [], PAD_Y, WIDE - 2 * PAD_X
    children.append(text("SavelocTitle", "Saveloc", PAD_X, y + (ROW - TEXT_TALL) // 2, wide, "MenuColor"))
    y += ROW
    for group in GROUPS:
        y += GAP
        for key, label, slot in group:
            text_y, label = y + (ROW - TEXT_TALL) // 2, f"{key}. {label}"
            # Close is white, like SourceMod's exit option
            children.append(text(f"SavelocText_{key}", label, PAD_X, text_y, wide, "ItemColor" if key else "MenuColor"))
            if key:
                children.append((f"SavelocPulse_{key}", [("ControlName", "EditablePanel"), *box(PAD_X, text_y, 5, wide, TEXT_TALL),
                                                         ("Alpha", 0), ("PaintBackground", 0)],
                                 [text(f"Copy{i}", label, 0, 0, wide, "ItemColor") for i in range(1, PULSE_COPIES + 1)]))
            if slot:
                for n in SLOTS:
                    name, keys = text(f"Saveloc{slot}_{n}", n, WIDE - PAD_X - NUMBER_WIDE, text_y, NUMBER_WIDE, "MenuColor", "east")
                    children.append((name, [*keys, ("Alpha", 0 if n else 255)]))
            y += ROW
    tall = y + PAD_Y
    keys = [("ControlName", "EditablePanel"), *box(5, "cs-0.5", 10, WIDE, tall), ("Alpha", 0), ("PaintBackground", 1),
            ("PaintBackgroundType", 2), ("BGColor_Override", "MenuBoxBg")]
    write("resource/ui/savelocmenu_base.res", [
        "// " + "=" * 117,
        f"// SAVELOC MENU. {MADE}",
        "// Hidden until its key is pressed (hudanimations_savelocmenu.txt). Animations can't change a label's text, so each slot number",
        "// is 11 labels in the same place, and only the selected one shows.",
        "// " + "=" * 117,
        '"savelocmenu_base.res"', "{", *block("SavelocMenu", keys, children), "}"])


# ---------------------------------------------------------------------------------------------------------------------
# Animations
# ---------------------------------------------------------------------------------------------------------------------
def animate(name, value, how="Linear", delay=0.0, time=0.0):
    return f"    Animate          {name:<20}    Alpha    {value:<4}    {how:<8}    {delay}    {time}"


def event(name, lines):
    return [f"event {name}", "{", *lines, "}", ""]


def in_status(name, inner, lines):
    return event(name, [f"    RunEventChild    HudPlayerStatus    {inner}    0.0"]) + event(inner, lines)


def animations():
    out = ["// " + "=" * 123, f"// SAVELOC MENU. {MADE}", "// " + "=" * 123,
           "// The panels are in resource/ui/savelocmenu_base.res, and cfg/jh/binds/savelocmenu.cfg runs these.",
           "// Each event only passes on to one inside HudPlayerStatus: see hudanimations_pipetimer.txt for why", "",
           "// Opening also takes over the slot keys (jh_slm_opened). It's done from here because testhudanim needs sv_cheats 1: without it,",
           "// the menu can't show, so the keys have to stay as they are."]
    out += event("SavelocMenu_Open", ["    RunEventChild    HudPlayerStatus     SavelocMenu_Show    0.0",
                                      "    RunEventChild    MainMenuOverride    SavelocMenu_Keys    0.0001"])
    out += event("SavelocMenu_Show", [animate("SavelocMenu", 255)])
    out += event("SavelocMenu_Keys", ['    FireCommand      0.0    "engine jh_slm_opened"'])
    out += in_status("SavelocMenu_Close", "SavelocMenu_Hide", [animate("SavelocMenu", 0)])
    out.append("// A key was pressed: its text lights up and fades")
    for key in range(1, 7):
        out += in_status(f"SavelocMenu_Press_{key}", f"SavelocMenu_Pulse_{key}",
                         [animate(f"SavelocPulse_{key}", *step) for step in PULSE])
    out.append("// The selected slots")
    for slot in ("Save", "Tele"):
        for n in SLOTS:
            out += in_status(f"SavelocMenu_{slot}_{n}", f"SavelocMenu_{slot}Show_{n}",
                             [animate(f"Saveloc{slot}_{i}", 255 if i == n else 0) for i in SLOTS])
    write("scripts/animations/hudanimations_savelocmenu.txt", out[:-1])


# ---------------------------------------------------------------------------------------------------------------------
# Binds
# ---------------------------------------------------------------------------------------------------------------------
def config():
    out = []

    def add(name, *commands):
        line = "; ".join(commands)
        assert len(name) <= 31, name
        assert len(line) + len(name) + 9 <= 510, (name, len(line))
        out.append(f'alias {name}'.ljust(30) + f' "{line}"')

    def note(*lines):
        out.extend(["", *(f"// {ln}" for ln in lines)])

    rule = "//" + "=" * 118
    out += [rule, f"// SAVELOC MENU (Jump Mode). {MADE}", rule, "// BIND THESE", "//-------------",
            "// jh_savelocmenu       open or close",
            "// jh_slot1 to jh_slot10 (10 is the 0 key)", "//-------------",
            "// It needs sv_cheats 1, like the input display. Without it, the slot keys keep working as normal.",
            "// jh_slot1 to 3 are also set by each mode (cfg/jh/modes/jump_keys.cfg, casual_keys.cfg), which turn this on and off."]
    add("jh_slm_none", "")
    add("jh_savelocmenu", "jh_slm_toggle")

    note("Jump Mode turns it on. Casual Mode turns it off, before setting its own jh_slot1 to 3")
    add("jh_slm_on", "jh_slm_close_now", "alias jh_slm_open jh_slm_open_now", "alias jh_slm_close jh_slm_close_now")
    add("jh_slm_off", "jh_slm_close_now", "alias jh_slm_open jh_slm_none", "alias jh_slm_close jh_slm_none")

    note("Opening shows the selected slots, then the menu. SavelocMenu_Open runs jh_slm_opened, which takes the slot keys.",
         "Closing clears jh_slm_opened, so closing it first can't leave them taken.")
    add("jh_slm_open_now", "alias jh_slm_opened jh_slm_take", "jh_slm_save_anim", "jh_slm_tele_anim", "testhudanim SavelocMenu_Open")
    add("jh_slm_take", "alias jh_slm_opened jh_slm_none", "alias jh_slm_toggle jh_slm_close", "alias jh_slm_save_new jh_slm_save_update",
        "alias jh_slm_tele_new jh_slm_tele_update", "jh_slm_keys_menu", "jh_slm_write")
    add("jh_slm_close_now", "alias jh_slm_opened jh_slm_none", "alias jh_slm_toggle jh_slm_open", "alias jh_slm_save_new jh_slm_none",
        "alias jh_slm_tele_new jh_slm_none", "jh_slm_keys_slots", "testhudanim SavelocMenu_Close", "jh_slm_clear")

    note("The slot keys: the menu's, then their own")
    add("jh_slm_keys_menu", *(f"alias jh_slot{k or 10} jh_slm_key_{k}" for k in [*range(1, 7), 0]),
        *(f"alias jh_slot{k} jh_slm_none" for k in (7, 8, 9)))
    add("jh_slm_keys_slots", *(f"alias jh_slot{k} jhj_slot{k}" for k in (1, 2, 3)), *(f"alias jh_slot{k} slot{k}" for k in range(4, 11)))
    for key, command in enumerate(("jh_saveloc", "jh_slm_save_next", "jh_slm_save_prev", "jh_tele", "jh_slm_tele_next", "jh_slm_tele_prev"), 1):
        add(f"jh_slm_key_{key}", command, f"testhudanim SavelocMenu_Press_{key}")
    add("jh_slm_key_0", "jh_slm_close")

    note("The open menu is logged, so it's still there after hud_reloadscheme. Empty means closed. #based by resource/ui/savelocmenu.res")
    add("jh_slm_clear", "sixense_clear_bindings", "sixense_write_bindings jumphud/jh_savelocmenu.txt")
    add("jh_slm_log", "con_logfile cfg/jumphud/jh_savelocmenu.txt")
    add("jh_slm_write", "jh_slm_clear", "jh_slm_log", "echo X", "echo {", "echo SavelocMenu", "echo {", "echo Alpha", "echo 255",
        "jh_slm_save_part", "jh_slm_tele_part", "echo }}", "console_unlog")

    for slot, what in (("save", "Save"), ("tele", "Tele")):
        note(f"The {slot} slots. jh_{slot}_<n> (saveloc.cfg) runs jh_slm_{slot}_<n>, so the pause menu and this one pick the same slot")
        add(f"jh_slm_{slot}_update", f"jh_slm_{slot}_anim", "jh_slm_write")
        for n in SLOTS:
            add(f"jh_slm_{slot}_{n}", f"alias jh_slm_{slot}_next jh_{slot}_{(n + 1) % 11}", f"alias jh_slm_{slot}_prev jh_{slot}_{(n - 1) % 11}",
                f"alias jh_slm_{slot}_anim testhudanim SavelocMenu_{what}_{n}", f"alias jh_slm_{slot}_part jh_slm_{slot}_part_{n}",
                f"jh_slm_{slot}_new")
        add(f"jh_slm_{slot}_part_0", "")
        for n in SLOTS[1:]:
            add(f"jh_slm_{slot}_part_{n}", *(c for i, a in ((0, 0), (n, 255)) for c in
                                            (f"echo Saveloc{what}_{i}", "echo {", "echo Alpha", f"echo {a}", "echo }")))
    note("Start closed, on slot 0 like jh_saveloc and jh_tele, and off until a mode loads")
    out += ["jh_slm_off", "jh_slm_save_0", "jh_slm_tele_0"]
    write("cfg/jh/binds/savelocmenu.cfg", out)


if __name__ == "__main__":
    panel()
    animations()
    config()
