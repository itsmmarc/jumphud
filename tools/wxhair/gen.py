"""Builds the Weapon Crosshairs page (per class and slot TF2 crosshairs).

Run from anywhere with TF2 installed:  python tools/wxhair/gen.py

How it works in game:
- Every weapon script (scripts/tf_weapon_*.txt) is TF2's own script, decrypted
  from tf2_misc_dir.vpk, with its crosshair pointed at a JumpHUD material:
  vgui/logos/jh/xh/w/<weapon>. The scripts never change after this.
- All crosshairs are frames of one texture (vgui/logos/jh/xh/sheet). A
  weapon's material picks its frame with an Equals proxy from $jhxh.
- $jhxh comes from a logged file per class and slot (cfg/jumphud/jh_xh_<row>.txt).
  An empty file falls back to the weapon's own TF2 crosshair, which is also a
  frame of the sheet.
- The page has one shared popover. Opening a row points the jh_xh_c/l/mc/ml/mp
  aliases at that row's files, so the popover's 97 options work for every row.

Frames: 0-7 TF2's vgui/crosshairs (Default, 1-7), 8-95 the HUD's crosshair
font, 96-101 the cells of sprites/crosshairs that weapons use by default.
"""
import os
import re
import subprocess
import sys
import tempfile

from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, os.path.dirname(__file__))
import ice  # noqa: E402
import vtf  # noqa: E402

HUD = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
TF = os.path.abspath(os.path.join(HUD, "..", ".."))
VPK = os.path.join(TF, "..", "bin", "vpk.exe")
ICE_KEY = b"E2NcUkG2"  # TF2's weapon script key

# ------------------------------------------------------------------------------
# Rows: (block title, [(row id, label, [weapon scripts without tf_weapon_])])
# Scripts follow TF2's class translation, so a Soldier shotgun uses
# shotgun_soldier, a Scout pistol pistol_scout and so on. The Half-Zatoichi is
# one script for Soldier and Demoman, so it has its own row.
# ------------------------------------------------------------------------------
BLOCKS = [
    ("Scout", [
        ("sc_p", "Primary", ["scattergun", "soda_popper", "handgun_scout_primary", "pep_brawler_blaster"]),
        ("sc_s", "Secondary", ["pistol_scout", "handgun_scout_secondary", "lunchbox_drink", "jar_milk", "cleaver"]),
        ("sc_m", "Melee", ["bat", "bat_wood", "bat_fish", "bat_giftwrap"]),
    ]),
    ("Soldier", [
        ("so_p", "Primary", ["rocketlauncher", "rocketlauncher_airstrike", "rocketlauncher_directhit", "particle_cannon"]),
        ("so_s", "Secondary", ["shotgun_soldier", "buff_item", "raygun", "parachute_secondary"]),
        ("so_m", "Melee", ["shovel"]),
    ]),
    ("Pyro", [
        ("py_p", "Primary", ["flamethrower", "rocketlauncher_fireball"]),
        ("py_s", "Secondary", ["shotgun_pyro", "flaregun", "flaregun_revenge", "jar_gas", "rocketpack"]),
        ("py_m", "Melee", ["fireaxe", "breakable_sign", "slap"]),
    ]),
    ("Demoman", [
        ("de_p", "Primary", ["grenadelauncher", "cannon", "parachute_primary"]),
        ("de_s", "Secondary", ["pipebomblauncher"]),
        ("de_m", "Melee", ["bottle", "sword", "stickbomb"]),
    ]),
    ("Heavy", [
        ("he_p", "Primary", ["minigun"]),
        ("he_s", "Secondary", ["shotgun_hwg", "lunchbox"]),
        ("he_m", "Melee", ["fists"]),
    ]),
    ("Engineer", [
        ("en_p", "Primary", ["shotgun_primary", "sentry_revenge", "drg_pomson", "shotgun_building_rescue"]),
        ("en_s", "Secondary", ["pistol", "laser_pointer", "mechanical_arm"]),
        ("en_m", "Melee", ["wrench", "robot_arm"]),
        ("en_d", "PDA", ["pda_engineer_build", "pda_engineer_destroy", "builder", "objectselection"]),
    ]),
    ("Medic", [
        ("me_p", "Primary", ["syringegun_medic", "crossbow"]),
        ("me_s", "Secondary", ["medigun"]),
        ("me_m", "Melee", ["bonesaw"]),
    ]),
    ("Sniper", [
        ("sn_p", "Primary", ["sniperrifle", "sniperrifle_decap", "sniperrifle_classic", "compound_bow"]),
        ("sn_s", "Secondary", ["smg", "charged_smg", "jar"]),
        ("sn_m", "Melee", ["club"]),
    ]),
    ("Spy", [
        ("sp_r", "Revolver", ["revolver"]),
        ("sp_b", "Sapper", ["sapper"]),
        ("sp_k", "Knife", ["knife"]),
        ("sp_d", "PDA", ["pda_spy", "invis"]),
    ]),
    ("Shared", [
        ("sh_k", "Half-Zatoichi", ["katana"]),
        ("sh_o", "Other", ["grapplinghook", "spellbook", "passtime_gun", "parachute"]),
    ]),
]
ROWS = [row for _, rows in BLOCKS for row in rows]

BUILTIN = ["default"] + [f"crosshair{i}" for i in range(1, 8)]
GLYPHS = list("!#$%'()*+,-./0123456789:<=>?@ABCDEFGHIJKLMNOPQRSTUVWXYZ[]^_`abcdefghijklmnopqrstuvwxyz|~")
# The cells of sprites/crosshairs that TF2's weapon scripts use: x, y, size
CELLS = [(0, 0, 32), (32, 32, 32), (64, 0, 32), (0, 48, 24), (0, 64, 32), (64, 64, 64)]
FIRST_CELL_FRAME = len(BUILTIN) + len(GLYPHS)  # 96
PICKS = len(BUILTIN) + len(GLYPHS)  # frames the popover offers

MAT = "vgui/logos/jh/xh"


def out(path, text, mode="w"):
    full = os.path.join(HUD, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, mode, encoding="utf-8", newline="\n") as f:
        f.write(text)


# ------------------------------------------------------------------------------
# Game files
# ------------------------------------------------------------------------------
def extract(tmp):
    """Extracts the weapon scripts and crosshair textures from TF2's VPKs."""
    def files(vpk, pattern):
        listing = subprocess.run([VPK, "l", vpk], capture_output=True, text=True).stdout
        return [l.strip() for l in listing.splitlines() if re.match(pattern, l.strip())]

    misc = os.path.join(TF, "tf2_misc_dir.vpk")
    textures = os.path.join(TF, "tf2_textures_dir.vpk")
    for d in ("scripts", "materials/vgui/crosshairs", "materials/sprites"):
        os.makedirs(os.path.join(tmp, d), exist_ok=True)
    subprocess.run([VPK, "x", misc, *files(misc, r"^scripts/tf_weapon_.*\.ctx$")], cwd=tmp, check=True, capture_output=True)
    wanted = [f"materials/vgui/crosshairs/{n}.vtf" for n in BUILTIN] + ["materials/sprites/crosshairs.vtf"]
    subprocess.run([VPK, "x", textures, *wanted], cwd=tmp, check=True, capture_output=True)


def scripts(tmp):
    """Returns {weapon: decrypted script bytes}."""
    result = {}
    for name in os.listdir(os.path.join(tmp, "scripts")):
        if name.endswith(".ctx"):
            data = open(os.path.join(tmp, "scripts", name), "rb").read()
            result[name[len("tf_weapon_"):-4]] = ice.decrypt(data, ICE_KEY)
    return result


# ------------------------------------------------------------------------------
# Texture
# ------------------------------------------------------------------------------
def build_sheet(tmp):
    frames = []
    for name in BUILTIN:
        _, _, px = vtf.read_first_frame(os.path.join(tmp, f"materials/vgui/crosshairs/{name}.vtf"))
        frames.append(px)

    font = ImageFont.truetype(os.path.join(HUD, "resource/scheme/fonts/tf2crosshairs.ttf"), 32)
    for glyph in GLYPHS:
        mask = Image.new("L", (64, 64), 0)
        ImageDraw.Draw(mask).text((32, 32), glyph, font=font, fill=255, anchor="mm")
        frames.append([(255, 255, 255, a) for a in mask.getdata()])

    w, h, px = vtf.read_first_frame(os.path.join(tmp, "materials/sprites/crosshairs.vtf"))
    atlas = Image.new("RGBA", (w, h))
    atlas.putdata(px)
    for x, y, size in CELLS:
        frame = Image.new("RGBA", (64, 64), (255, 255, 255, 0))
        # Native size, centered, so it draws exactly as big as TF2 draws it
        frame.paste(atlas.crop((x, y, x + size, y + size)), ((64 - size) // 2, (64 - size) // 2))
        frames.append(list(frame.getdata()))

    full = os.path.join(HUD, "materials", MAT, "sheet.vtf")
    os.makedirs(os.path.dirname(full), exist_ok=True)
    vtf.write_sheet(full, frames)
    return len(frames)


# ------------------------------------------------------------------------------
# Materials
# ------------------------------------------------------------------------------
def write_materials(cell_of):
    head = '"UnlitGeneric"\n{\n    "$basetexture"      "%s/sheet"\n    "$translucent"      "1"\n    "$vertexcolor"      "1"\n    "$no_fullbright"    "1"\n    "$ignorez"          "1"\n' % MAT
    # A weapon's default: its own TF2 crosshair. A row's logged $jhxh beats it.
    for k in range(len(CELLS)):
        out(f"materials/{MAT}/d/{k}.vmt",
            "// Generated by tools/wxhair/gen.py\n" + head +
            f'    "$jhxh"             "{FIRST_CELL_FRAME + k}"    // TF2\'s own crosshair for these weapons\n'
            '    "Proxies"\n    {\n        "Equals"\n        {\n            "srcVar1"       "$jhxh"\n            "resultVar"     "$frame"\n        }\n    }\n}\n')
    for row, _, weapons in ROWS:
        for weapon in weapons:
            out(f"materials/{MAT}/w/{weapon}.vmt",
                f"// tf_weapon_{weapon}'s crosshair. Generated by tools/wxhair/gen.py\n"
                f'"#base"         "../../../../../../../cfg/jumphud/jh_xh_{row}.txt"     // the class and slot\'s pick: empty = TF2\'s own\n'
                f'"#base"         "../d/{cell_of[weapon]}.vmt"\n'
                '"UnlitGeneric"\n{\n}\n')
    # The popover's previews, one per frame
    for i in range(PICKS):
        out(f"materials/{MAT}/p/{i}.vmt",
            "// Generated by tools/wxhair/gen.py\n" + head.replace('    "$ignorez"          "1"\n', "") +
            f'    "$frame"            "{i}"\n}}\n')


def write_scripts(sources, cell_of):
    for row, _, weapons in ROWS:
        for weapon in weapons:
            text = sources[weapon].decode("latin-1")
            block = re.search(r'("crosshair"\s*\{)([^}]*)(\})', text, re.I)
            nl = "\r\n" if "\r\n" in text else "\n"
            indent = re.search(r"\n([ \t]*)\"file\"", block.group(2), re.I).group(1)
            closing = re.search(r"(\r?\n[ \t]*)$", block.group(2)).group(1)  # keeps the brace's indent
            body = (f'{nl}{indent}"file"\t\t"{MAT}/w/{weapon}"\t// JumpHUD Weapon Crosshairs{nl}'
                    f'{indent}"x"\t\t"0"{nl}{indent}"y"\t\t"0"{nl}{indent}"width"\t\t"64"{nl}{indent}"height"\t"64"'
                    + closing)
            text = text[:block.start(2)] + body + text[block.end(2):]
            header = ("// TF2's tf_weapon_%s script with its crosshair pointed at JumpHUD's Weapon\n"
                      "// Crosshairs material. Generated by tools/wxhair/gen.py: rerun it after TF2\n"
                      "// changes its weapon scripts, rather than editing this.\n") % weapon
            header = header.replace("\n", nl)
            full = os.path.join(HUD, "scripts", f"tf_weapon_{weapon}.txt")
            with open(full, "w", encoding="latin-1", newline="") as f:
                f.write(header + text)


def default_cells(sources):
    cell_of = {}
    for weapon, data in sources.items():
        block = re.search(rb'"crosshair"\s*\{([^}]*)\}', data, re.I).group(1)
        kv = {k.lower(): v for k, v in re.findall(rb'"(\w+)"\s*"([^"]*)"', block)}
        cell = (int(kv[b"x"]), int(kv[b"y"]), int(kv[b"width"]))
        cell_of[weapon] = CELLS.index(cell)
    return cell_of


# ------------------------------------------------------------------------------
# Menu page
# ------------------------------------------------------------------------------
PAGE = "HUD_WeaponXhair_Selection"
CELL, COLS, PAD = 20, 12, 3
POP_W = PAD * 2 + CELL * COLS                       # 246
GRID_Y = PAD + 18                                    # below the Default bar
POP_H = GRID_Y + CELL * (PICKS // COLS) + PAD        # 184
COL_X = [4, 152, 300]
COL_W = 140
ROW_H, ROW_GAP = 20, 2
LABEL_W = 72
BOX_X = 74
BOX_W = COL_W - BOX_X
TOP = 56


def layout():
    """Returns ({row: (x, y)}, block headers [(title, x, y)], content height)."""
    rows, headers = {}, []
    y = TOP
    for start in range(0, len(BLOCKS), 3):
        band = BLOCKS[start:start + 3]
        tallest = 0
        for col, (title, block_rows) in enumerate(band):
            x = COL_X[col]
            headers.append((title, x, y))
            for i, (row, _, _) in enumerate(block_rows):
                rows[row] = (x, y + 21 + i * (ROW_H + ROW_GAP))
            tallest = max(tallest, 21 + len(block_rows) * (ROW_H + ROW_GAP))
        y += tallest + 8
    return rows, headers, y


def popover_pos(x, y, bottom):
    px = COL_X[0] + BOX_X if x == COL_X[0] else 448 - POP_W - 10
    py = y + ROW_H if y + ROW_H + POP_H <= bottom else y - POP_H
    return px, py


def marker(i):
    """Geometry of the selected marker for popover option i (0 = Default)."""
    if i == 0:
        return PAD, PAD + 14, CELL * COLS, 2
    c = i - 1
    return PAD + (c % COLS) * CELL, GRID_Y + (c // COLS) * CELL + CELL - 2, CELL, 2


def panel(name, control, x, y, z, w, h, extra="", indent=4, children=""):
    pad = " " * (indent * 4)
    lines = [f'{pad}"{name}"', f"{pad}{{",
             f'{pad}    "ControlName"                   "{control}"',
             f'{pad}    "FieldName"                     "{name}"',
             f'{pad}    "XPos"                          "{x}"',
             f'{pad}    "YPos"                          "{y}"',
             f'{pad}    "ZPos"                          "{z}"',
             f'{pad}    "Wide"                          "{w}"',
             f'{pad}    "Tall"                          "{h}"']
    for line in extra.strip("\n").split("\n"):
        if line.strip():
            k, v = line.split("=", 1)
            lines.append(f'{pad}    "{k.strip()}"'.ljust(len(pad) + 36) + f'"{v.strip()}"')
    out_text = "\n".join(lines) + "\n"
    if children:
        out_text += children
    return out_text + f"{pad}}}\n"


def label(name, x, y, z, w, h, text, font, color, indent, align="west", visible=1, extra="", allcaps=1):
    return panel(name, "CExLabel", x, y, z, w, h, f"""
Visible={visible}
Enabled=1
MouseInputEnabled=0
ProportionalToParent=1
AllCaps={allcaps}
LabelText={text}
Font={font}
TextAlignment={align}
FGColor={color}
{extra}""", indent)


def button(name, x, y, z, w, h, command, signal, indent, visible=1, hover="BorderSelectionGray"):
    return panel(name, "CExButton", x, y, z, w, h, f"""
Visible={visible}
Enabled=1
Font=
LabelText=
Command=engine {command}; hud_reloadscheme
ActionSignalLevel={signal}
Sound_Depressed=UI/buttonclick.wav
ProportionalToParent=1
PaintBackground=0
PaintBorder=1
border_default=NoBorder
border_armed={hover}""", indent)


def image(name, x, y, z, w, h, img, indent):
    return panel(name, "ImagePanel", x, y, z, w, h, f"""
Visible=1
Enabled=1
MouseInputEnabled=0
ProportionalToParent=1
image={img}
drawcolor=White
ScaleImage=1""", indent)


def bar(name, x, y, z, w, h, color, indent, visible=1):
    return panel(name, "EditablePanel", x, y, z, w, h, f"""
Visible={visible}
Enabled=1
MouseInputEnabled=0
ProportionalToParent=1
PaintBackground=1
BGColor_Override={color}""", indent)


def write_page():
    rows, headers, bottom = layout()
    first_weapon = {row: weapons[0] for row, _, weapons in ROWS}
    p = []
    p.append(label("Title_Icon", 4, 0, 0, 20, 25, "+", "Symbols24", "Gray", 4, "center", allcaps=0))
    p.append(label("Title", 30, 0, 0, "f25", 25, "WEAPON CROSSHAIRS", "HudFontMediumbold", "Gray", 4))
    p.append(label("SubTitle", 30, 22, 0, "f0", 12,
                   "TF2's own crosshair for each class and slot. Picking one also clears cl_crosshair_file.",
                   "Menu_Tiny", "Gray", 4, allcaps=0))
    p.append(bar("Separator_1", 3, 35, 0, "f40", 2, "Background_Bright", 4))
    p.append(label("Note", 4, 39, 0, "f8", 14,
                   "Default is TF2's crosshair for each weapon. Changes show after Reload to Apply Changes.",
                   "Menu_Tiny", "Gray", 4, allcaps=0))

    for title, x, y in headers:
        p.append(label(f"H_{title}", x, y, 0, COL_W, 15, title, "HudFontSmallBold", "Gray", 4))
        p.append(bar(f"S_{title}", x, y + 16, 0, COL_W, 1, "Background_Bright", 4))

    for row, text, _ in ROWS:
        x, y = rows[row]
        kids = (label("Label", 0, 0, 1, LABEL_W, ROW_H, text, "HudFontSmallestBold", "White", 5)
                + bar("Box", BOX_X, 0, 1, BOX_W, ROW_H, "CustomizationOptionBG", 5)
                # the first weapon's own material, so it shows the row's current pick
                + image("Current", BOX_X + 2, 0, 2, ROW_H, ROW_H, f"logos/jh/xh/w/{first_weapon[row]}", 5)
                + label("Arrow", BOX_X, 0, 2, BOX_W - 4, ROW_H, "v", "HudFontSmallestBold", "White", 5, "east")
                + button("Open", BOX_X, 0, 5, BOX_W, ROW_H, f"jh_xh_open_{row}", 5, 5))
        p.append(panel(f"R_{row}", "EditablePanel", x, y, 1, COL_W, ROW_H, """
Visible=1
Enabled=1
ProportionalToParent=1""", 4, kids))

    # Clicking outside the popover closes it
    p.append(button("XH_Catch", 0, 0, 40, "f0", bottom, "jh_customization_submenu_clear", 4, 4, visible=0, hover="NoBorder"))

    kids = bar("BG", 0, 0, 0, POP_W, POP_H, "Black", 5)
    kids += label("Default_Label", PAD, PAD, 2, CELL * COLS, 14, "TF2 Default", "HudFontSmallestBold", "White", 5, "center")
    kids += button("Default", PAD, PAD, 5, CELL * COLS, 16, "jh_xh_o_0", 5, 5)
    for i in range(PICKS):
        cx, cy = PAD + (i % COLS) * CELL, GRID_Y + (i // COLS) * CELL
        kids += image(f"I_{i}", cx, cy, 2, CELL, CELL, f"logos/jh/xh/p/{i}", 5)
        kids += button(f"B_{i}", cx, cy, 5, CELL, CELL, f"jh_xh_o_{i + 1}", 5, 5)
    for row, _, _ in ROWS:
        mx, my, mw, mh = marker(0)
        kids += bar(f"M_{row}", mx, my, 3, mw, mh, "Menu_Accent", 5, visible=0)
    p.append(panel("XH_Popover", "EditablePanel", 0, 0, 50, POP_W, POP_H, """
Visible=0
Enabled=1
ProportionalToParent=1""", 4, kids))

    head = f'''"Resource/UI/custom/#Customization_Menu/HUD_Customization_WeaponXhair.res"
{{
    // Generated by tools/wxhair/gen.py. Edit the generator, not this file.
    "SafeMode"
    {{
        "Customizations_Panel"
        {{
            "{PAGE}"
            {{
                "ControlName"                   "CScrollableList"
                "FieldName"                     "{PAGE}"
                "XPos"                          "cs-0.5"
                "YPos"                          "cs-0.5"
                "ZPos"                          "0"
                "Wide"                          "f0"
                "Tall"                          "f0"
                "Visible"                       "0"
                "Enabled"                       "1"
                "ProportionalToParent"          "1"
                "PaintBackground"               "0"
                "Scrollbar"
                {{
                    "XPos"                          "rs1+1"
                    "YPos"                          "0"
                    "Wide"                          "6"
                    "Tall"                          "f0"
                    "ZPos"                          "1000"
                    "ProportionalToParent"          "1"
                    "Slider"
                    {{
                        "PaintBackgroundType"           "0"
                        "FGColor_Override"              "ScrollBar"
                    }}
                    "nobuttons"                     "1"
                }}
'''
    out("resource/ui/custom/#customization_menu/hud_customization_weaponxhair.res",
        head + "".join(p) + "            }\n        }\n    }\n}\n")
    return rows, bottom


def write_hudlayout_block():
    """The page's part of hudlayout_customization.res: hidden on reload, and
    each marker back at Default when its file is empty."""
    mx, my, mw, mh = marker(0)
    markers = "".join(
        f'                        "M_{row}"\n                        {{\n'
        f'                            "Visible"           "0"\n'
        f'                            "XPos"              "{mx}"\n                            "YPos"              "{my}"\n'
        f'                            "Wide"              "{mw}"\n                            "Tall"              "{mh}"\n'
        f"                        }}\n" for row, _, _ in ROWS)
    return (f'                "{PAGE}"\n                {{\n                    "Visible"           "0"\n'
            f'                    "XH_Catch"\n                    {{\n                        "Visible"           "0"\n                    }}\n'
            f'                    "XH_Popover"\n                    {{\n                        "Visible"           "0"\n{markers}'
            f"                    }}\n                }}\n")


# ------------------------------------------------------------------------------
# Aliases
# ------------------------------------------------------------------------------
def write_cfg(rows, bottom):
    sel = f"X{{MainMenuOverride{{SafeMode{{Customizations_Panel{{{PAGE}"
    lines = [
        "//" + "=" * 120,
        "// WEAPON CROSSHAIRS. Generated by tools/wxhair/gen.py",
        "//" + "=" * 120,
        "// Rows point these at their files when their popover opens. Until then they do nothing.",
        'alias "jh_xh_none"            ""',
        'alias "jh_xh_c"               "jh_xh_none"',
        'alias "jh_xh_l"               "jh_xh_none"',
        'alias "jh_xh_mc"              "jh_xh_none"',
        'alias "jh_xh_ml"              "jh_xh_none"',
        'alias "jh_xh_mp"              "jh_xh_none"',
        "",
    ]
    for row, _, _ in ROWS:
        x, y = rows[row]
        px, py = popover_pos(x, y, bottom)
        lines += [
            f"// {row}",
            f'alias "jh_xh_c_{row}"          "sixense_clear_bindings; sixense_write_bindings jumphud/jh_xh_{row}.txt"',
            f'alias "jh_xh_l_{row}"          "con_logfile cfg/jumphud/jh_xh_{row}.txt"',
            f'alias "jh_xh_mc_{row}"         "sixense_clear_bindings; sixense_write_bindings jumphud/jh_xh_{row}_m.txt"',
            f'alias "jh_xh_ml_{row}"         "con_logfile cfg/jumphud/jh_xh_{row}_m.txt"',
            f'alias "jh_xh_mp_{row}"         "echo {sel}{{XH_Popover{{M_{row}{{"',
            f'alias "jh_xh_open_{row}"       "jh_customization_submenu_clear; jh_customization_submenu_log; '
            f'echo {sel}{{XH_Catch{{Visible 1}}XH_Popover{{Visible 1 xpos {px} ypos {py} M_{row}{{Visible 1}}}}}}}}}}}}}}; console_unlog; '
            f'alias jh_xh_c jh_xh_c_{row}; alias jh_xh_l jh_xh_l_{row}; alias jh_xh_mc jh_xh_mc_{row}; alias jh_xh_ml jh_xh_ml_{row}; alias jh_xh_mp jh_xh_mp_{row}"',
            "",
        ]
    lines += ["// Options. 0 is TF2's own crosshair: both files empty.",
              'alias "jh_xh_o_0"             "jh_xh_c; jh_xh_mc; jh_customization_submenu_clear"']
    for i in range(1, PICKS + 1):
        mx, my, mw, mh = marker(i)
        lines.append(
            f'alias "jh_xh_o_{i}"'.ljust(31) +
            f'"exec jh_xh_use; jh_xh_c; jh_xh_l; echo x{{; echo $jhxh; echo {i - 1}; echo }}; console_unlog; '
            f'jh_xh_mc; jh_xh_ml; jh_xh_mp; echo xpos {mx} ypos {my} wide {mw} tall {mh}}}}}}}}}}}}}}}; console_unlog; '
            f'jh_customization_submenu_clear"')
    # One alias per block, since a console line can't be longer than 511 characters
    lines += ["", "// Reset HUD To Default"]
    for b, (_, block_rows) in enumerate(BLOCKS):
        lines.append(f'alias "jh_xh_reset_{b}"'.ljust(31) + '"' + "; ".join(f"jh_xh_c_{r}; jh_xh_mc_{r}" for r, _, _ in block_rows) + '"')
    lines += ['alias "jh_xh_reset"           "' + "; ".join(f"jh_xh_reset_{b}" for b in range(len(BLOCKS))) + '"', ""]
    assert max(len(l) for l in lines) < 500, "a console line is too long"
    out("cfg/customization/jh_weaponxhair.cfg", "\n".join(lines))
    out("cfg/jh_xh_use.cfg",
        "// Weapon Crosshairs only show while no crosshair file is set (TF2's own crosshair option sets one)\n"
        'cl_crosshair_file ""\n')


# ------------------------------------------------------------------------------
# Hooks into existing files. Each is skipped if it's already there.
# ------------------------------------------------------------------------------
def hook(path, marker_text, old, new):
    full = os.path.join(HUD, path)
    text = open(full, encoding="utf-8").read()
    if marker_text in text:
        return
    assert old in text, f"{path}: couldn't find {old!r}"
    text = text.replace(old, new, 1)
    open(full, "w", encoding="utf-8", newline="").write(text)


def write_hooks():
    nl = "\r\n" if "\r\n" in open(os.path.join(HUD, "scripts/hudlayout.res"), encoding="utf-8").read() else "\n"
    menu_files = "".join(f'"#base"         "../../../cfg/jumphud/jh_xh_{r}_m.txt"     // Weapon Crosshairs markers{nl}'
                         for r, _, _ in ROWS)
    hook("scripts/hudlayout.res", "jh_xh_", '"#base"         "../../../cfg/jumphud/jh_customization_submenu.txt"',
         menu_files + '"#base"         "../../../cfg/jumphud/jh_customization_submenu.txt"')

    hook("resource/ui/custom/#customization_menu/hud_customization.res", "weaponxhair",
         '// ==============================================================\n// RESOLUTIONS',
         '// ==============================================================\n// WEAPON CROSSHAIRS\n'
         '// ==============================================================\n"#base"         "hud_customization_weaponxhair.res"\n'
         '// ==============================================================\n// RESOLUTIONS')

    hook("cfg/jh_setup.cfg", "jh_weaponxhair", "exec customization/jh_crosshairs.cfg",
         "exec customization/jh_crosshairs.cfg\nexec customization/jh_weaponxhair.cfg")

    hook("cfg/customization/jh_general.cfg", "jh_custom_wxhair", '// SUB MENUS',
         'alias "jh_custom_wxhair"				"jh_customization_menu_clear; jh_customization_menu_log; echo X{MainMenuOverride { SafeMode { '
         f'Customizations_Panel {{ HUD_Customization_Home_Panel {{Visible 0}} {PAGE} {{Visible 1}}}}}}}}}}; console_unlog"\n\n// SUB MENUS')

    hook("cfg/customization/jh_reset.cfg", "jh_xh_reset", 'alias "jh_customization_reset"		    "',
         'alias "jh_customization_reset"		    "jh_xh_reset; ')

    reload = "\n// weapon crosshairs (tools/wxhair/gen.py)\n" + "".join(
        f"mat_reloadmaterial {MAT}/w/{w}\n" for _, _, ws in ROWS for w in ws)
    full = os.path.join(HUD, "cfg/jh_reloadkeymaterials.cfg")
    if "jh/xh/" not in open(full, encoding="utf-8").read():
        out("cfg/jh_reloadkeymaterials.cfg", reload, mode="a")

    frame = "resource/ui/custom/#customization_menu/hud_customization_frame.res"
    button_res = '''                "WeaponCrosshairs"
                {
                    "ControlName"                       "CExButton"
                    "FieldName"                         "WeaponCrosshairs"
                    "XPos"                              "0"
                    "YPos"                              "2"
                    "ZPos"                              "20"
                    "Wide"                              "f4"
                    "Tall"                              "22"
                    "Visible"                           "1"
                    "Enabled"                           "1"
                    "ProportionalToParent"              "1"
                    "AllCaps"                           "1"
                    "LabelText"                         "Weapon Crosshairs"
                    "Font"                              "Menu_Small"
                    "TextAlignment"                     "east"
                    "Command"                           "engine jh_custom_wxhair; hud_reloadscheme"
                    "ActionSignalLevel"                 "4"
                    "Sound_Depressed"                   "UI/buttonclick.wav"
                    "DefaultBGColor_Override"           "Background_Dark"
                    "Pin_To_Sibling"                    "Crosshairs"
                    "Pin_Corner_To_Sibling"             "PIN_TOPLEFT"
                    "Pin_To_Sibling_Corner"             "PIN_BOTTOMLEFT"
                }
'''
    text = open(os.path.join(HUD, frame), encoding="utf-8").read()
    if '"WeaponCrosshairs"' not in text:
        nl = "\r\n" if "\r\n" in text else "\n"
        start = text.index('"Resolutions"')
        start = text.rindex("\n", 0, start) + 1
        pin = text.index('"Pin_To_Sibling"                    "Crosshairs"', start)
        text = (text[:start] + button_res.replace("\n", nl) + text[start:pin]
                + '"Pin_To_Sibling"                    "WeaponCrosshairs"' + text[pin + len('"Pin_To_Sibling"                    "Crosshairs"'):])
        open(os.path.join(HUD, frame), "w", encoding="utf-8", newline="").write(text)

    layout_path = "scripts/layouts/hudlayout_customization.res"
    text = open(os.path.join(HUD, layout_path), encoding="utf-8").read()
    if PAGE not in text:
        nl = "\r\n" if "\r\n" in text else "\n"
        anchor = text.index('"HUD_Resolution_Selection"')
        anchor = text.rindex("\n", 0, anchor) + 1
        text = text[:anchor] + write_hudlayout_block().replace("\n", nl) + text[anchor:]
        open(os.path.join(HUD, layout_path), "w", encoding="utf-8", newline="").write(text)


def main():
    assigned = [w for _, _, ws in ROWS for w in ws]
    assert len(assigned) == len(set(assigned)), "a weapon is in two rows"
    with tempfile.TemporaryDirectory() as tmp:
        extract(tmp)
        sources = scripts(tmp)
        missing = set(sources) - set(assigned)
        extra = set(assigned) - set(sources)
        assert not missing and not extra, f"unassigned: {missing}, unknown: {extra}"
        frames = build_sheet(tmp)
    cell_of = default_cells(sources)
    write_materials(cell_of)
    write_scripts(sources, cell_of)
    rows, bottom = write_page()
    write_cfg(rows, bottom)
    write_hooks()
    print(f"{frames} frames, {len(assigned)} weapon scripts, {len(ROWS)} rows, page {bottom} tall")


if __name__ == "__main__":
    main()
