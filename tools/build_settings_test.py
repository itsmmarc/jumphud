# Builds the HUD Settings control test bed: one of each control from the jumphud-svelte mockup, in the Dev Keys style,
# wired to test-only logged files so it can be tried in-game without changing any real setting (except the cvar rows).
# Usage, from the HUD root: python tools/build_settings_test.py
#
# Writes:
#   resource/ui/mainmenu_settings_test.res        the panels (complete, with their defaults)
#   resource/ui/mainmenu_settings_test_state.res  #base lines for its logged files, loaded before the panels
#   cfg/jh/dev/settings_test.cfg                      the aliases
# In-game: exec jh/dev/settings_test.cfg; jh_settest_show. Close it with its X, or jh_settest_hide.
#
# Before regenerating, diff the .res against the last generated version and move any hand-tuned values into
# menu_kit.py's constants or this file, so they aren't lost.
from menu_controls import (Menu, color, cvar_toggle, dropdown, glyphs, grid, linux_stripe, reset_button, segments, slider,
                           tags_row, tiles, toggle)
from menu_kit import (Panel, settings_block, hover_image, key, key_shadow, write_hover_textures, B_EDGE, B_HEADER, B_LINE_LEFT, B_SECTION_HEAD, C_LABEL,
                      C_MENU, C_SECTION, C_TEXT, HUD, IMG, LogFile, aliases, bordered, box, click, grid_lines, image,
                      label, write_cfg, write_res, write_state)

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
# The menu's background: 36-unit panels with thin gaps between them, darker towards the bottom (themes.css, .menu-frame).
# Open sections cover it with their own larger panels.
frame.add(grid_lines("Backdrop", 0, 0, W, H, -1, "frame", 36),
          image("Shade", 0, 0, W, H, 0, IMG + "frame_shade"))
show.value("jh_settest_hide", [])

menu = Menu(frame, popup, "jh_settest")

header = box("Header", 0, 0, W, HEADER, 1)
header.add(image("Face", 0, 0, W, HEADER, 1, IMG + "header"), bordered("Lines", 0, 0, W, HEADER, 2, B_HEADER),
           label("Title", 10, 0, 400, HEADER, 2, "Control test bed", "Menu_Group", C_TEXT),
           label("Note", 150, 0, 330, HEADER, 2, "Test files only, except the cvar rows. jh_settest_reset clears them.",
                 "Menu_Option_Small", C_LABEL),
           # opens the Text fields view (text_fields below)
           key_shadow("TextTabShadow", W - 24 - 4 - 70, 2, 70, 20, 3),
           key("TextTab", W - 24 - 4 - 70, 2, 70, 20, 3, "Text fields", None, kind="button", round_bg="Header"),
           key_shadow("CloseShadow", W - 24, 2, 20, 20, 3),
           key("Close", W - 24, 2, 20, 20, 3, "r", "jh_settest_hide; jh_settest_pop_clear", font="Menu_Close",
               kind="danger", round_bg="Header"))
frame.add(header)


sections = LogFile("jh_settest_sec")


def column(name, x, w, title, is_open):
    """A section: a header that opens and closes it, and a Body holding its rows. One section is open at a time, logged
    in jh_settest_sec (empty: Keys open). The header has two click areas, one shown while the section is closed (opens it)
    and one while it's open (closes it), like the mockup's SectionAccordion."""
    col = box(name, x, HEADER, w, H - HEADER, 2)
    body = box("Body", 0, SECTION, w, H - HEADER - SECTION, 1, visible=is_open, PaintBackground=1,
               BGColor_Override=C_SECTION)
    # an open section's larger panels, from 4 in from its right, like the mockup's
    body.add(grid_lines("Backdrop", 0, 0, w, H - HEADER - SECTION, 0, "section", 72, right=4))
    parts = {
        "Body": body,
        "Opener": click("Opener", 0, 0, w, SECTION, 2, None, IMG + "section_hover", visible=not is_open),
        "Closer": click("Closer", 0, 0, w, SECTION, 2, None, IMG + "section_hover", visible=is_open),
        "ArrowOpen": label("ArrowOpen", w - 20, 0, 14, SECTION, 4, "6", "Menu_Arrow_Large", "Toggle_Button_Lamp_On",
                           "center", visible=is_open),
        "ArrowClosed": label("ArrowClosed", w - 20, 0, 14, SECTION, 4, "4", "Menu_Arrow_Large", C_LABEL, "center",
                             visible=not is_open),
    }
    col.add(image("Head", 0, 0, w, SECTION, 1, IMG + "section"), bordered("Shine", 0, 0, w, SECTION, 3, B_SECTION_HEAD),
            label("Title", 6, 0, w - 30, SECTION, 3, title, "Menu_Section", C_TEXT), *parts.values())
    frame.add(col)
    return col, parts


def rows(body, x, w, builders):
    """Stacks rows down a section's body. Each builder takes (menu, w, y) and returns (row, height)."""
    menu.origin = (x, HEADER + SECTION)
    y = 4
    for build in builders:
        row, h = build(menu, w, y)
        body.add(row)
        y += h
    return SECTION + y


col_a, sec_a = column("ColumnA", 0, COL_A, "Keys", True)
end_a = rows(sec_a["Body"], 0, COL_A, [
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

col_b, sec_b = column("ColumnB", COL_A, COL_B, "Pickers", False)
col_b.add(bordered("Divider", 0, 0, 2, H - HEADER, 9, B_LINE_LEFT))


def linux_row(m, w, y):
    row, h = toggle(m, "LinuxToggle", "Linux Stripe (always shown here)", w, y)
    return row.add(linux_stripe(always=True)), h


luxels = "logos/jh/custom/luxels/debugluxels_"
end_b = rows(sec_b["Body"], COL_A, COL_B, [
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



# ---------------------------------------------------------------------------------------------------------------------
# Text fields: TextEntry and RichText variants, to find out in-game what can be selected, copied and typed into on this
# menu, and which ones take the scroll wheel from a scrolling list. The HUD Settings menu's Sprays page wants commands
# players can copy; a CExRichText there showed its text but couldn't be copied, and took the list's wheel (user-tested
# 2026-12-09). A view over both columns, in jh_settest_sec ("text"), with its rows in a CExScrollingEditablePanel like
# the menu's lists.
# ---------------------------------------------------------------------------------------------------------------------
FIELD_X, FIELD_W = 224, W - 224 - 14
SAMPLE = "bind t +jh_spraypaint_blue"
LONG = ("sm_spray Wood; sm_spray WoodFB; sm_spray WoodL; sm_spray massiveWood; sm_spray massiveWoodL; "
        "sm_spray concrete; sm_spray massiveConcrete; sm_spray massiveConcreteFB; sm_spray noise; sm_spray noiseGrey")


def text_entry(name, h, **keys):
    return Panel(name, "TextEntry", FIELD_X, 0, FIELD_W, h, 2, font="Default", PaintBackground=1,
                 BGColor_Override=C_MENU, FGColor_Override=C_TEXT, **keys)


def rich_text(name, h, control="CExRichText", **keys):
    return Panel(name, control, FIELD_X, 0, FIELD_W, h, 2, font="Default", fgcolor=C_TEXT, PaintBackground=1,
                 BGColor_Override=C_MENU, **keys)


# (title, what to try, field height, field)
TEXT_ROWS = [
    ("1. TextEntry, editable", "Click, type, Ctrl+V. Does it take the keyboard on this menu? Its .res sets text: is it "
     "shown?", 12, text_entry("Field", 12, editable=1, text="text from the res")),
    ("2. TextEntry, read-only", "editable 0, selectallonfirstfocus 1, and a text key. Shown? Click: selected? Ctrl+C?",
     12, text_entry("Field", 12, editable=0, selectallonfirstfocus=1, text=SAMPLE)),
    ("3. CExRichText", "Drag to select, then Ctrl+C, or right-click > Copy. Paste in row 1, chat or Notepad.", 12,
     rich_text("Field", 12, text=SAMPLE, scrollbar=0)),
    ("4. RichText (plain vgui)", "Same as 3, in the base control: does copying work here?", 12,
     rich_text("Field", 12, control="RichText", text=SAMPLE, scrollbar=0)),
    ("5. CExRichText, double-click", "Double-click a word (selects it, RichText::OnMouseDoublePressed), then Ctrl+C.",
     12, rich_text("Field", 12, text=SAMPLE, scrollbar=0)),
    ("6. CExRichText, scroll bar", "Long text with its scroll bar. Wheel over it: does it scroll itself, the list, or "
     "neither?", 24, rich_text("Field", 24, text=LONG, scrollbar=1)),   # 2 of its 3 lines show, so it scrolls
    ("7. CExRichText, mouse off", "MouseInputEnabled 0. Wheel over it should scroll the list. Can't be selected.", 12,
     rich_text("Field", 12, text=SAMPLE, scrollbar=0, MouseInputEnabled=0)),
    ("8. CExRichText, disabled", "Enabled 0. Selectable? Does the wheel pass through?", 12,
     rich_text("Field", 12, text=SAMPLE, scrollbar=0, Enabled=0)),
    ("9. TextEntry, read-only, disabled", "editable 0, Enabled 0. Shown? Selectable? Wheel?", 12,
     text_entry("Field", 12, editable=0, Enabled=0, text=SAMPLE)),
    ("10. Label, mouse off", "What the Sprays page uses now: can't be copied, the wheel scrolls the list.", 12,
     label("Field", FIELD_X, 0, FIELD_W, 12, 2, SAMPLE, "Default", C_TEXT, inset=3, PaintBackground=1,
           BGColor_Override=C_MENU)),
]


def text_fields():
    """The Text fields view: a section header (its click goes back to Keys) and the rows in a scrolling list."""
    view = box("TextFields", 0, HEADER, W, H - HEADER, 5, visible=False, PaintBackground=1, BGColor_Override=C_SECTION)
    closer = click("Closer", 0, 0, W, SECTION, 2, None, IMG + "section_hover")
    view.add(image("Head", 0, 0, W, SECTION, 1, IMG + "section"), bordered("Shine", 0, 0, W, SECTION, 3, B_SECTION_HEAD),
             label("Title", 6, 0, 200, SECTION, 3, "Text fields", "Menu_Section", C_TEXT),
             label("Hint", 130, 0, W - 160, SECTION, 3, "Scroll with the wheel over each field. Click here to go back.",
                   "Menu_Option_Small", C_LABEL),
             label("Arrow", W - 20, 0, 14, SECTION, 4, "6", "Menu_Arrow_Large", "Toggle_Button_Lamp_On", "center"),
             closer)
    list_h = H - HEADER - SECTION
    lst = Panel("List", "CExScrollingEditablePanel", 0, SECTION, W, list_h, 1, PaintBackground=0, restrict_width=0)
    lst.add(settings_block("ScrollBar", XPos="rs1", YPos=0, Wide=4, Tall="f0", ZPos=1000, ProportionalToParent=1,
                           nobuttons=1).add(settings_block("Slider", PaintBackgroundType=0,
                                                           FGColor_Override="Button_Panel_Divider")))
    content = box("Content", 0, 0, W, 0, 1)
    del content.keys["YPos"]     # keeps its scroll position through hud_reloadscheme (see build_settings_menu.scroll_panel)
    y = 6
    for i, (title, hint, fh, field) in enumerate(TEXT_ROWS):
        row_h = max(fh, 12) + 30
        row = box(f"Row{i}", 0, y, W, row_h, 1)
        field.keys["YPos"] = 4
        row.add(label("Title", 14, 4, FIELD_X - 20, 13, 1, title, "Menu_Label", C_TEXT),
                label("Hint", 14, 18, W - 28, 13, 1, hint, "Menu_Item", C_LABEL),
                bordered("Edge", FIELD_X - 1, 3, FIELD_W + 2, fh + 2, 1, "Menu_Tag"), field)
        # the hint is under the field, so the row's whole width is the title and field's
        row.children[1].keys["YPos"] = 4 + fh + 4
        content.add(row)
        y += row_h + 6
    # room below the rows, so the list scrolls even with every row on screen
    content.add(label("End", 14, y, W - 28, 13, 1, "End of the list: the rest is room to scroll.", "Menu_Item",
                      C_LABEL))
    content.keys["Tall"] = max(y + 200, list_h + 100)
    lst.add(content)
    view.add(lst)
    frame.add(view)
    return view, closer


text_view, text_closer = text_fields()


def section_state(open_parts, closed_parts):
    """The changes that show one set of sections open and the other closed, against the defaults."""
    changes = []
    for parts, is_open in [(p, True) for p in open_parts] + [(p, False) for p in closed_parts]:
        for part, visible in (("Body", is_open), ("Closer", is_open), ("ArrowOpen", is_open), ("Opener", not is_open),
                              ("ArrowClosed", not is_open)):
            changes.append((parts[part], "Visible", int(visible)))
    return changes


open_keys = sections.value("jh_settest_sec_keys", [])
open_pickers = sections.value("jh_settest_sec_pickers", section_state([sec_b], [sec_a]))
close_all = sections.value("jh_settest_sec_none", section_state([], [sec_a, sec_b]))
open_text = sections.value("jh_settest_sec_text", [(text_view, "Visible", 1)])
for k in header.children:
    if k.name == "TextTab":
        next(c for c in k.children if c.name == "Click").keys["Command"] = \
            f"engine {open_text}; jh_settest_pop_clear; jh_reload_keepmenu"
text_closer.keys["Command"] = f"engine {open_keys}; jh_settest_pop_clear; jh_reload_keepmenu"
for parts, opens in ((sec_a, open_keys), (sec_b, open_pickers)):
    parts["Opener"].keys["Command"] = f"engine {opens}; jh_settest_pop_clear; jh_reload_keepmenu"
    parts["Closer"].keys["Command"] = f"engine {close_all}; jh_settest_pop_clear; jh_reload_keepmenu"

# checks: rows and popovers fit in the frame, which clips them
for name, end in (("ColumnA", end_a), ("ColumnB", end_b)):
    assert HEADER + end <= H, f"{name} ends at {HEADER + end}, past the frame ({H})"
for pop in [c for c in frame.children if c.name.startswith("Pop_")]:
    b = next(c for c in pop.children if c.name == "Box")
    bottom = b.keys["YPos"] + b.keys["Tall"]
    if bottom > H:
        print(f"warning: {pop.name} ends at {bottom}, past the frame ({H}), so it's cut off")

settings_logs = [log for log in LogFile.all if log not in (show, popup, sections)]
reset_line = 'alias jh_settest_reset "' + "; ".join(f"{log.name}_clear" for log in settings_logs) + '"'
assert len(reset_line) < 500

write_res(HUD / "resource/ui/mainmenu_settings_test.res", [frame], [
    "HUD SETTINGS CONTROL TEST BED: one of each control from the jumphud-svelte mockup, in the Dev Keys style.",
    "Made by tools/build_settings_test.py. Tune values there or in tools/menu_kit.py, or note hand edits before regenerating.",
    "Loaded by mainmenuoverride.res and scripts/hudlayout.res, after mainmenu_settings_test_state.res (its logged files).",
    "Hidden until jh_settest_show (cfg/jh/dev/settings_test.cfg).",
])
write_state(HUD / "resource/ui/mainmenu_settings_test_state.res", LogFile.all, "../../../../cfg/jumphud/")
body = ["// Popovers never survive a restart, and the test bed starts hidden", ""]
for log in LogFile.all:
    body += aliases(log) + [""]
body.append(reset_line)
write_cfg(HUD / "cfg/jh/dev/settings_test.cfg", [
    "=" * 100,
    "HUD SETTINGS CONTROL TEST BED (resource/ui/mainmenu_settings_test.res). Made by tools/build_settings_test.py.",
    "Not run at startup. In the console: exec jh/dev/settings_test.cfg; jh_settest_show",
    "=" * 100,
], body)
# the hotbar's slot lists (resource/ui/mainmenu_hotbar.res, hand-written) use the same list hover images
hover_image("list", (39, 16, True)), hover_image("list", (39, 16, False))
# and their Selected marker's text button: its lamp at rest, and lit (hovered) like selected_button's
hover_image("sel", (39, 16, "left", "lamp")), hover_image("sel", (39, 16, "left", "lit"))
write_hover_textures()
print(f"{len(LogFile.all)} logged files, columns end at {HEADER + end_a} and {HEADER + end_b} of {H}")
