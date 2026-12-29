"""Builds the first-run resolution prompt: resource/ui/mainmenu_resolution_prompt.res.

A window over the main menu (and the pause menu) that asks for the screen height, for the Display > Resolution
setting (window borders and the inventory background). It's hidden until cfg/jumphud/jh_resprompt.txt shows it: cfg/jh/firstrun/firstrun.cfg runs jh_resprompt_show once, and
picking a resolution runs the setting's alias, the HUD Settings menu's log alias for it (so the menu shows the pick) and
jh_resprompt_clear. Skip only hides it, which keeps the plain default borders. The aliases are in
cfg/jh/settings/tfsettings.cfg.

Styled like the pause menu window (tools/build_menu_window.py), an Inset Well: the rim with its shade and frame, a
title bar plate with the title, and the well with the message, the keys, and the restart note and Skip. The
keys use the HUD Settings menu's helpers (menu_kit): a grid like Tempus Position's, whose hover textures (key_22,
key_open_22, button_68x20) build_settings_menu.py already makes; this script checks that they exist and writes no
textures. Their corners are rounded over the well by Menu_Round_Well_Edge (tools/make_menu_textures.py).

Usage, from the HUD root: python tools/build_resolution_prompt.py
"""
import json

import menu_kit
from menu_kit import (HUD, IMG, ROW, C_LABEL, C_POPOVER_DIM, C_TEXT, B_POPOVER_SHADOW, box, bordered, image, key,
                      key_shadow, label, rounded, wrap_lines, tracks, write_res)
from menu_controls import tag_label

menu_kit.HOVER_DIR = "hover_menu"     # the HUD Settings menu's hover textures

RESOLUTIONS = ["2160p", "1440p", "1200p", "1080p", "1024p", "900p", "768p", "720p", "664p", "600p"]
# the HUD Settings menu's Resolution options (None first), whose item numbers its log aliases use
MENU_OPTIONS = next(s["options"] for p in json.loads((HUD / "tools/mockup_settings.json").read_text(encoding="utf-8"))["pages"]
                    for sec in p["sections"] for g in sec["groups"] for s in g["settings"] if s["id"] == "windowResolution")
assert set(RESOLUTIONS) <= set(MENU_OPTIONS), "a prompt key isn't in the menu's Resolution options"
COLUMNS = 5
COL = 52                              # a column; the outer two keys are 2 narrower (tracks)
RIM, HEADER = 3, 24                   # the menu window's
PAD = 8                               # inside the well, like the menu window's text inset
SKIP_W, SKIP_H = 68, 20
BOTTOM = 20                           # from the screen's bottom
TITLE = "Choose your resolution"
MESSAGE = ("Some settings need to be tweaked to match your resolution. This can be changed later in HUD Settings "
           "under HUD > General.")
NOTE = "Restart the game to finish setup."
OUT = HUD / "resource/ui/mainmenu_resolution_prompt.res"


def starts(sizes):
    out, s = [], 0
    for size in sizes:
        out.append(s)
        s += size
    return out


def main():
    rows = -(-len(RESOLUTIONS) // COLUMNS)
    grid_w, grid_h = COLUMNS * COL - 4, rows * ROW - 4
    well_x, well_y, well_w = RIM, RIM + HEADER + RIM, grid_w + 2 * PAD
    w = well_w + 2 * RIM
    x0 = well_x + PAD
    lines = wrap_lines(MESSAGE, grid_w, "Medium", 14)
    msg_y, msg_h = well_y + PAD - 1, 15 * lines
    grid_y = msg_y + msg_h + 8
    foot_y = grid_y + grid_h + 8
    well_h = foot_y + SKIP_H + PAD - well_y
    h = well_y + well_h + RIM

    prompt = box("ResolutionPrompt", 0, 0, "f0", "f0", 1000, visible=False, ProportionalToParent=1)
    # covers the menu, so nothing else takes a click until a resolution is picked or it's skipped
    prompt.add(box("Catch", 0, 0, "f0", "f0", 0, PaintBackground=1, BGColor_Override=C_POPOVER_DIM,
                   ProportionalToParent=1))
    # the popover's soft shadow: 8 units bigger all round, 3 lower
    # at the bottom, under the first-run tips (globalexplanations.res FindAMatch, Settings, HudSettings, which reach
    # about y 270 beside the menu window), which open at the same time
    prompt.add(bordered("Shadow", f"c-{w // 2 + 8}", f"rs1-{BOTTOM - 11}", w + 16, h + 16, 1, B_POPOVER_SHADOW,
                        ProportionalToParent=1))
    win = box("Window", f"c-{w // 2}", f"rs1-{BOTTOM}", w, h, 2, PaintBackground=1, BGColor_Override="Button_Panel_Rim",
              ProportionalToParent=1)
    prompt.add(win)
    win.add(image("Shade", 0, 0, w, h, 1, "logos/jh/hotbar/panel_shade"),     # darker toward the bottom
            bordered("Rim", 0, 0, w, h, 2, "Button_Panel_Rim_Frame"),
            bordered("Well", well_x, well_y, well_w, well_h, 2, "Button_Panel_Well_Frame"))

    # the title bar, a plate on the rim like the menu window's, with the title at the well's text inset
    header = box("Header", RIM, RIM, well_w, HEADER, 3, MouseInputEnabled=0)
    header.add(image("Face", 0, 0, well_w, HEADER, 1, IMG + "header"),
               bordered("Plate", 0, 0, well_w, HEADER, 2, "Menu_Plate_Frame"),
               label("Title", PAD, 0, well_w - 2 * PAD, HEADER, 3, TITLE, "Menu_Group", C_TEXT))
    win.add(header)

    win.add(label("Message", x0, msg_y, grid_w, msg_h + 2, 5, MESSAGE, "Menu_Window_Item", C_TEXT, "north-west",
                  wrap=1))

    # the keys: a strip with thin edges and rounded corners, like menu_controls.grid
    col_sizes, row_sizes = tracks(COLUMNS, COL), tracks(rows, ROW)
    col_starts, row_starts = starts(col_sizes), starts(row_sizes)
    strip = box("Strip", x0, grid_y, grid_w, grid_h, 5)
    for i, res in enumerate(RESOLUTIONS):
        c, r = i % COLUMNS, i // COLUMNS
        edges = "LT" + ("R" if c == COLUMNS - 1 else "") + ("B" if r == rows - 1 else "")
        kx, ky = col_starts[c], row_starts[r]
        last_col, last_row = c == COLUMNS - 1, r == rows - 1
        # the menu's item for res: its place in the dropdown's options, which start with None
        item = MENU_OPTIONS.index(res)
        command = f"jh_resolution_{res[:-1]}; jh_m_windowresolution_o{item}; jh_m_restart_on; jh_resprompt_clear"
        strip.add(key(f"Res{res[:-1]}", kx, ky, col_sizes[c], row_sizes[r], 2, res, command, edges=edges,
                      wide=f"f{kx}" if kx and last_col else None, tall=f"f{ky}" if ky and last_row else None))
    strip.add(rounded(grid_w, grid_h, 20, "Well"))
    win.add(strip)

    # the restart note, with the HUD Settings menu's Restart tag, and Skip
    skip_x = well_x + well_w - PAD - SKIP_W
    win.add(tag_label("RestartTag", x0, foot_y + (SKIP_H - 12) // 2, 5, "Restart"),
            label("Note", x0 + 18, foot_y, skip_x - x0 - 22, SKIP_H, 5, NOTE, "Menu_Item", C_LABEL),
            key_shadow("SkipShadow", skip_x, foot_y, SKIP_W, SKIP_H, 4),
            key("Skip", skip_x, foot_y, SKIP_W, SKIP_H, 5, "Skip", "jh_resprompt_clear", font="Menu_Button",
                kind="button", round_bg="Well"))

    for name in menu_kit._hover_textures:
        vtf = HUD / f"materials/vgui/{IMG}{menu_kit.HOVER_DIR}/{name}.vtf"
        assert vtf.exists(), f"{vtf.name} is missing: build_settings_menu.py makes the hover textures"

    write_res(OUT, [prompt], [
        "FIRST-RUN RESOLUTION PROMPT, made by tools/build_resolution_prompt.py.",
        "Hidden until cfg/jumphud/jh_resprompt.txt shows it (jh_resprompt_show, run once by cfg/jh/firstrun/firstrun.cfg).",
        "#base'd by resource/ui/mainmenuoverride.res and scripts/hudlayout.res, after jh_resprompt.txt.",
    ])
    print(f"wrote {OUT.relative_to(HUD)}: {w} x {h}")


if __name__ == "__main__":
    main()
