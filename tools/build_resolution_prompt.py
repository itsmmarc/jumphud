"""Builds the first-run resolution prompt: resource/ui/mainmenu_resolution_prompt.res.

A dialog over the main menu (and the pause menu) that asks for the screen height, for the Window Borders > Resolution
setting. It's hidden until cfg/jumphud/jh_resprompt.txt shows it: jh_first_run.cfg runs jh_resprompt_show once, and
picking a resolution runs the setting's alias, the HUD Settings menu's log alias for it (so the menu shows the pick) and
jh_resprompt_clear. The aliases are in cfg/customization/jh_tfsettings.cfg.

Styled like the HUD Settings menu's Reset All dialog, with its helpers (menu_kit). The keys are a grid like Tempus
Position's, so their hover textures (key_22, key_open_22) are ones build_settings_menu.py already makes; this script
checks that they exist and writes no textures.

Usage, from the HUD root: python tools/build_resolution_prompt.py
"""
import menu_kit
from menu_kit import (HUD, IMG, ROW, C_LABEL, C_POPOVER, C_POPOVER_DIM, C_TEXT, B_EDGE, B_POPOVER_SHADOW, box,
                      bordered, key, label, rounded, wrap_lines, tracks, write_res)

menu_kit.HOVER_DIR = "hover_menu"     # the HUD Settings menu's hover textures

RESOLUTIONS = ["2160p", "1440p", "1200p", "1080p", "1024p", "900p", "768p", "720p", "664p", "600p"]
COLUMNS = 5
COL = 48                              # a column, like a half tile; the outer two keys are 2 narrower (tracks)
PAD = 10
TITLE = "Choose your resolution"
MESSAGE = ("JumpHUD draws the borders of its windows (options, console, server browser) for your screen's height. "
           "Pick the resolution you play at. You can change it later in HUD Settings, under General.")
NOTE = "Takes effect the next time you start the game."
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
    w = grid_w + 2 * PAD
    lines = wrap_lines(MESSAGE, w - 2 * PAD)
    title_y, title_h = 8, 19
    msg_y, msg_h = title_y + title_h + 2, 13 * lines
    grid_y = msg_y + msg_h + 8
    note_y = grid_y + grid_h + 6
    h = note_y + 13 + PAD

    prompt = box("ResolutionPrompt", 0, 0, "f0", "f0", 1000, visible=False, ProportionalToParent=1)
    # covers the menu, so nothing else takes a click until a resolution is picked
    prompt.add(box("Catch", 0, 0, "f0", "f0", 0, PaintBackground=1, BGColor_Override=C_POPOVER_DIM,
                   ProportionalToParent=1))
    x, y = f"c-{w // 2}", f"c-{h // 2}"
    # the popover's soft shadow: 8 units bigger all round, 3 lower
    prompt.add(bordered("Shadow", f"c-{w // 2 + 8}", f"c-{h // 2 + 5}", w + 16, h + 16, 1, B_POPOVER_SHADOW,
                        ProportionalToParent=1))
    b = box("Box", x, y, w, h, 2, PaintBackground=1, BGColor_Override=C_POPOVER, PaintBorder=1, border=B_EDGE,
            ProportionalToParent=1)
    prompt.add(b)
    b.add(label("Title", PAD, title_y, w - 2 * PAD, title_h, 1, TITLE, "Menu_Group", C_TEXT),
          label("Message", PAD, msg_y - 1, w - 2 * PAD, msg_h, 1, MESSAGE, "Menu_Item", C_LABEL, "north-west", wrap=1),
          label("Note", PAD, note_y, w - 2 * PAD, 13, 1, NOTE, "Menu_Item", C_LABEL))

    # the keys: a strip with thin edges and rounded corners, like menu_controls.grid
    col_sizes, row_sizes = tracks(COLUMNS, COL), tracks(rows, ROW)
    col_starts, row_starts = starts(col_sizes), starts(row_sizes)
    strip = box("Strip", PAD, grid_y, grid_w, grid_h, 2)
    for i, res in enumerate(RESOLUTIONS):
        c, r = i % COLUMNS, i // COLUMNS
        edges = "LT" + ("R" if c == COLUMNS - 1 else "") + ("B" if r == rows - 1 else "")
        kx, ky = col_starts[c], row_starts[r]
        last_col, last_row = c == COLUMNS - 1, r == rows - 1
        command = f"jh_resolution_{res[:-1]}; jh_m_windowresolution_o{i}; jh_m_restart_on; jh_resprompt_clear"
        strip.add(key(f"Res{res[:-1]}", kx, ky, col_sizes[c], row_sizes[r], 2, res, command, edges=edges,
                      wide=f"f{kx}" if kx and last_col else None, tall=f"f{ky}" if ky and last_row else None))
    strip.add(rounded(grid_w, grid_h, 20, "Popover"))
    b.add(strip)

    for name in menu_kit._hover_textures:
        vtf = HUD / f"materials/vgui/{IMG}{menu_kit.HOVER_DIR}/{name}.vtf"
        assert vtf.exists(), f"{vtf.name} is missing: build_settings_menu.py makes the hover textures"

    write_res(OUT, [prompt], [
        "FIRST-RUN RESOLUTION PROMPT, made by tools/build_resolution_prompt.py.",
        "Hidden until cfg/jumphud/jh_resprompt.txt shows it (jh_resprompt_show, run once by cfg/jh_first_run.cfg).",
        "#base'd by resource/ui/mainmenuoverride.res and scripts/hudlayout.res, after jh_resprompt.txt.",
    ])
    print(f"wrote {OUT.relative_to(HUD)}: {w} x {h}")


if __name__ == "__main__":
    main()
