# Builds resource/ui/tfadvancedoptionsdialog.res (TF2's Advanced Options dialog) in the HUD Settings menu's style: its
# frame, header, Close key, footer and Apply key, from the same menu_kit parts, textures and fonts. Run from anywhere:
#   python tools/build_advanced_options.py
#
# Only the frame is ours. The dialog (CTFAdvancedOptionsDialog, game/client/tf/vgui/tf_controls.cpp) makes its rows in
# code: HudFontSmallestBold in TanDark, headings HudFontSmallBold in TanLight with OptionsCategoryBorder. Those are
# clientscheme names the rest of the HUD uses too, so they aren't changed here. It looks for PanelListPanel and
# TooltipPanel by name, and closes on the commands "Ok" (saves) and "Close", which reach it through ActionSignalLevel.
#
# Its hover rings go in materials/vgui/logos/jh/settings/hover_adv/ (write_hover_textures empties the folder it writes,
# so they can't share the menu's hover_menu/).
from pathlib import Path

import menu_kit
from make_menu_textures import SINK, SINK_LEFT
from menu_kit import (B_EDGE, B_FOOTER_FRAME, B_HEADER, B_LIT_RAISED, C_EDGE, C_LABEL, C_LIT_TEXT, C_MENU, C_POPOVER, C_SECTION, C_TEXT, HUD, IMG,
                      ROW, Panel, _write_panel, bordered, box, click, fill, grid_lines, hover_image, image, key,
                      key_shadow, label, raised_edge, text_width, write_hover_textures)

W, H = 584, 432                      # the HUD Settings menu's size
HEADER = 36
FOOTER = 4 + 36 + 4                  # like the menu's: Apply Changes with 4 around it
# Inset Well, like the HUD Settings window (build_settings_menu.py): the header is a plate on a 3-unit rim, and the list
# and footer are in the well, 3 under it
RIM = 3
WELL_X, WELL_Y, WELL_W = RIM, RIM + HEADER + RIM, W - 2 * RIM
WELL_H = H - WELL_Y - RIM
LIST_H = WELL_H - FOOTER
TITLE = "Advanced Options"

menu_kit.HOVER_DIR = "hover_adv"

dialog = Panel("TFAdvancedOptionsDialog", "EditablePanel")   # the root: its children are the file's top-level blocks


# the rim (darker toward the bottom) and its edge, then the well, like the HUD Settings window's
dialog.add(image("Shade", 0, 0, W, H, 0, "logos/jh/hotbar/panel_shade"),
           bordered("Rim", 0, 0, W, H, 1, "Button_Panel_Rim_Frame"),
           bordered("Well", WELL_X, WELL_Y, WELL_W, WELL_H, 1, "Button_Panel_Well_Frame"))

# Header: the title and Close, a plate on the rim
header = box("Header", RIM, RIM, WELL_W, HEADER, 20)
title_w = text_width(TITLE, "Bold", 31)
close_x = WELL_W - 6 - 20
header.add(image("Face", 0, 0, WELL_W, HEADER, 1, IMG + "header"),
           bordered("Plate", 0, 0, WELL_W, HEADER, 2, "Menu_Plate_Frame"),
           label("Title", 10, 0, title_w + 4, HEADER, 3, TITLE, "Menu_Title", C_TEXT),
           key_shadow("CloseShadow", close_x, 8, 20, 20, 3),
           key("Close", close_x, 8, 20, 20, 3, "r", None, font="Menu_Close", kind="danger", round_bg="Header"))
dialog.add(header)

# the rows, in the well above the footer, on an open section's body: its colour and 72-unit tile gaps, with the soft
# shadows the menu's sections have under their heading and along their left (--sink, --sink-left). The code sizes each
# row to the list's width.
body = box("Body", WELL_X, WELL_Y, WELL_W, LIST_H, 2, PaintBackground=1, BGColor_Override=C_SECTION, MouseInputEnabled=0)
body.add(grid_lines("Backdrop", 0, 0, WELL_W, LIST_H, 0, "section", 72, right=4),
         image("Sink", 0, 0, WELL_W, SINK, 1, IMG + "shadow_sink"),
         image("SinkLeft", 0, 0, SINK_LEFT, LIST_H, 1, IMG + "shadow_sink_left"))
dialog.add(body)
dialog.add(Panel("PanelListPanel", "CPanelListPanel", WELL_X, WELL_Y, WELL_W, LIST_H, 3, PaintBackground=0,
                 BGColor_Override="Blank"))

# Footer: the menu's footer under the whole list, its edge all round (like the menu's), and Apply Changes, always lit
# (the menu's look while it has changes to apply)
foot = box("Footer", WELL_X, WELL_Y + LIST_H, WELL_W, FOOTER, 4, PaintBackground=1, BGColor_Override=C_SECTION)
foot.add(bordered("Frame", 0, 0, WELL_W, FOOTER, 1, B_FOOTER_FRAME),
         grid_lines("Gaps", 1, 1, WELL_W - 1, FOOTER - 1, 0, "section", 400, top=0))
aw = WELL_W - 8
apply_key = box("Apply", 4, 5, aw, 36, 2)
apply_key.add(image("Face", 0, 0, aw, 36, 1, IMG + "lit"), *raised_edge(B_LIT_RAISED),
              click("Click", 0, 0, aw, 36, 10, None, IMG + "lit_hover", down=menu_kit.B_BUTTON_DOWN),
              label("Text", 0, 0, aw, 36, 11, "Apply Changes", "Menu_Section", C_LIT_TEXT, "center"))
foot.add(key_shadow("ApplyShadow", 4, 5, aw, 36, 1), apply_key)
dialog.add(foot)

# the dialog's own commands, sent to it by ActionSignalLevel (click() writes an engine command, or none)
for k, command in ((header.children[-1], "Close"), (apply_key, "Ok")):
    next(c for c in k.children if c.name == "Click").keys["Command"] = command

# the tooltip, a popover: the code fills TipLabel's %tiptext% and places it at the mouse
tip = box("TooltipPanel", 0, 0, 240, 50, 100, visible=False, PaintBackground=1, BGColor_Override=C_POPOVER,
          PaintBorder=1, border=B_EDGE)
tip.add(label("TipLabel", 10, 6, 220, 38, 2, "%tiptext%", "Menu_Item", C_LABEL, "center", CenterWrap=1))
dialog.add(tip)

lines = ["// ADVANCED OPTIONS DIALOG in the HUD Settings menu's style, built by tools/build_advanced_options.py.",
         "// Tune values there, or note hand edits before regenerating. The rows are made by the game's code.",
         '"Resource/UI/TFAdvancedOptionsDialog.res"', "{",
         '\t"TFAdvancedOptionsDialog"', "\t{"]
for k, v in {"ControlName": "EditablePanel", "FieldName": "TFAdvancedOptionsDialog", "XPos": "cs-0.5",
             "YPos": "cs-0.5", "Wide": W, "Tall": H, "Visible": 1, "Enabled": 1, "settitlebarvisible": "",
             "PaintBackground": 1, "PaintBackgroundType": 0, "BGColor_Override": "Button_Panel_Rim",
             "PaintBorder": 0,
             # the rows' heights: a row like the menu's, a slider row with room for its ticks
             "control_w": WELL_W, "control_h": ROW, "slider_w": WELL_W, "slider_h": 30}.items():
    lines.append(f'\t\t"{k}"\t"{v}"')
lines.append("\t}")
for c in dialog.children:
    _write_panel(c, 1, lines)
lines.append("}")
Path(HUD / "resource/ui/tfadvancedoptionsdialog.res").write_bytes(("\r\n".join(lines) + "\r\n").encode("utf-8"))
write_hover_textures()
