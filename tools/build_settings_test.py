# Builds the HUD Settings control test bed: one of each control from the jumphud-svelte mockup, in the Dev Keys style,
# wired to test-only logged files so it can be tried in-game without changing any real setting (except the cvar rows).
# Usage, from the HUD root: python tools/build_settings_test.py
#
# Writes:
#   resource/ui/mainmenu_settings_test.res        the panels (complete, with their defaults)
#   resource/ui/mainmenu_settings_test_state.res  #base lines for its logged files, loaded before the panels
#   cfg/jh_settings_test.cfg                      the aliases
# In-game: exec jh_settings_test; jh_settest_show. Close it with its X, or jh_settest_hide.
#
# Before regenerating, diff the .res against the last generated version and move any hand-tuned values into
# menu_kit.py's constants or this file, so they aren't lost.
from menu_controls import (Menu, color, cvar_toggle, dropdown, glyphs, grid, linux_stripe, reset_button, segments, slider,
                           tags_row, tiles, toggle)
from menu_kit import (B_EDGE, C_LABEL, C_LINE, C_MENU, C_SECTION, C_TEXT, HUD, IMG, LogFile, aliases, box, click, fill,
                      image, label, write_cfg, write_res, write_state)

W, H = 584, 432
HEADER = 24
SECTION = 28
COL_A, COL_B = 304, 280

LogFile.all.clear()
show = LogFile("jh_settest_show")
popup = LogFile("jh_settest_pop")

frame = box("SettingsTest", "c-292", "c-216", W, H, 100, visible=False, ProportionalToParent=1, PaintBackground=1,
            BGColor_Override=C_MENU, PaintBorder=1, border=B_EDGE)
show.value("jh_settest_show", [(frame, "Visible", 1)])
show.value("jh_settest_hide", [])

menu = Menu(frame, popup, "jh_settest")

header = box("Header", 0, 0, W, HEADER, 1)
header.add(image("Face", 0, 0, W, HEADER, 1, IMG + "header"),
           label("Title", 10, 0, 400, HEADER, 2, "Control test bed", "Menu_Group", C_TEXT),
           label("Note", 150, 0, 330, HEADER, 2, "Test files only, except the cvar rows. jh_settest_reset clears them.",
                 "Menu_Option_Small", C_LABEL),
           label("CloseX", W - 24, 2, 20, 20, 2, "r", "Marlett", C_LABEL, "center"),
           click("Close", W - 24, 2, 20, 20, 3, "jh_settest_hide; jh_settest_pop_clear", "r", "Marlett",
                 hover_image=IMG + "key_danger", lamp="Menu_Danger_Lamp"))
frame.add(header)


def column(name, x, w, title):
    col = box(name, x, HEADER, w, H - HEADER, 2, PaintBackground=1, BGColor_Override=C_SECTION)
    col.add(image("Head", 0, 0, w, SECTION, 1, IMG + "section"),
            label("Title", 6, 0, w - 30, SECTION, 2, title, "Menu_Section", C_TEXT),
            label("Arrow", w - 20, 0, 14, SECTION, 2, "6", "Menu_Arrow", "Toggle_Button_Lamp_On", "center"),  # open
            click("Hover", 0, 0, w, SECTION, 3, None, hover_image=IMG + "section_hover", lamp=None, reload=False))
    frame.add(col)
    return col


def rows(col, x, w, builders):
    """Stacks rows down a column. Each builder takes (menu, w, y) and returns (row, height)."""
    menu.origin = (x, HEADER)
    y = SECTION + 4
    for build in builders:
        row, h = build(menu, w, y)
        col.add(row)
        y += h
    return y


col_a = column("ColumnA", 0, COL_A, "Keys")
end_a = rows(col_a, 0, COL_A, [
    lambda m, w, y: toggle(m, "Toggle", "Logged Toggle", w, y),
    lambda m, w, y: cvar_toggle(m, "CvarToggle", "Cvar Toggle (Show Ping As Text)", w, y, "tf_scoreboard_ping_as_text"),
    lambda m, w, y: segments(m, "Segments", "Size", w, y, ["Small", "Medium", "Large"], "Medium"),
    lambda m, w, y: segments(m, "Stacked", "Ammo Style (stacked)", w, y, ["Disabled", "Clip Only", "Clip & Reserve"],
                             "Clip Only"),
    lambda m, w, y: grid(m, "Grid", "Position", w, y, ["Top Left", "Top Right", "Bottom Left", "Bottom Right"],
                         "Bottom Right"),
    lambda m, w, y: grid(m, "Sizes", "Size (half tiles)", w, y, [str(10 + i * 2) for i in range(12)], "18", columns=6),
    lambda m, w, y: slider(m, "Slider", "Viewmodel FOV (cvar)", w, y, "viewmodel_fov", 0, 150),
    lambda m, w, y: tags_row(m, "Tags", "Tags", w, y, ["Restart", "Jump only", "Casual only"]),
])

col_b = column("ColumnB", COL_A, COL_B, "Pickers")
col_b.add(fill("Divider", 0, 0, 1, H - HEADER, 9, "Toggle_Button_Edge"))


def linux_row(m, w, y):
    row, h = toggle(m, "LinuxToggle", "Linux Stripe (always shown here)", w, y)
    return row.add(linux_stripe(always=True)), h


luxels = "logos/jh/custom/luxels/debugluxels_"
end_b = rows(col_b, COL_A, COL_B, [
    lambda m, w, y: tiles(m, "Tiles", "Luxels", w, y, ["Default", "Glass", "Clear"], "Default",
                          [luxels + "default", luxels + "glass", luxels + "glassclear"]),
    lambda m, w, y: color(m, "Color", "Color", w, y, "White"),
    lambda m, w, y: color(m, "Damage", "Color With Extras", w, y, "Default", ["Default", "Rainbow", "Disabled"],
                          default_look="m0reRed"),
    lambda m, w, y: color(m, "Speedo", "Speedo Color", w, y, "Dynamic", ["Dynamic", "Rainbow"],
                          dynamic=["White", "Blue", "Green"]),
    lambda m, w, y: dropdown(m, "Dropdown", "Slot 1", w, y,
                             ["None", "Horizontal Speedo", "Vertical Speedo", "Absolute Speedo", "Heighto"], "Heighto"),
    lambda m, w, y: glyphs(m, "Glyphs", "Hitmarker Style", w, y, list("0468>?FJNQUX[]aklnorux"), "8"),
    linux_row,
    lambda m, w, y: reset_button(m, "Reset", "Reset Button", w, y, "Reset the test bed?",
                                 "Every test setting goes back to its default. The cvar rows aren't changed.",
                                 "jh_settest_reset"),
])

# checks: rows and popovers fit in the frame, which clips them
for name, end in (("ColumnA", end_a), ("ColumnB", end_b)):
    assert HEADER + end <= H, f"{name} ends at {HEADER + end}, past the frame ({H})"
for pop in [c for c in frame.children if c.name.startswith("Pop_")]:
    b = pop.children[1]
    bottom = b.keys["YPos"] + b.keys["Tall"]
    if bottom > H:
        print(f"warning: {pop.name} ends at {bottom}, past the frame ({H}), so it's cut off")

settings_logs = [log for log in LogFile.all if log not in (show, popup)]
reset_line = 'alias jh_settest_reset "' + "; ".join(f"{log.name}_clear" for log in settings_logs) + '"'
assert len(reset_line) < 500

write_res(HUD / "resource/ui/mainmenu_settings_test.res", [frame], [
    "HUD SETTINGS CONTROL TEST BED: one of each control from the jumphud-svelte mockup, in the Dev Keys style.",
    "Made by tools/build_settings_test.py. Tune values there or in tools/menu_kit.py, or note hand edits before regenerating.",
    "Loaded by mainmenuoverride.res and scripts/hudlayout.res, after mainmenu_settings_test_state.res (its logged files).",
    "Hidden until jh_settest_show (cfg/jh_settings_test.cfg).",
])
write_state(HUD / "resource/ui/mainmenu_settings_test_state.res", LogFile.all, "../../../../cfg/jumphud/")
body = ["// Popovers never survive a restart, and the test bed starts hidden", ""]
for log in LogFile.all:
    body += aliases(log) + [""]
body.append(reset_line)
write_cfg(HUD / "cfg/jh_settings_test.cfg", [
    "=" * 100,
    "HUD SETTINGS CONTROL TEST BED (resource/ui/mainmenu_settings_test.res). Made by tools/build_settings_test.py.",
    "Not run at startup. In the console: exec jh_settings_test; jh_settest_show",
    "=" * 100,
], body)
print(f"{len(LogFile.all)} logged files, columns end at {HEADER + end_a} and {HEADER + end_b} of {H}")
