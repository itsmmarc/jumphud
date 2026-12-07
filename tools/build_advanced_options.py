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
from menu_kit import (B_EDGE, B_HEADER, B_LIT_RAISED, C_EDGE, C_LABEL, C_LIT_TEXT, C_MENU, C_POPOVER, C_SECTION, C_TEXT, HUD, IMG,
                      ROW, Panel, _write_panel, bordered, box, click, fill, grid_lines, hover_image, image, key,
                      key_shadow, label, raised_edge, text_width, write_hover_textures)

W, H = 584, 432                      # the HUD Settings menu's size
HEADER = 36
FOOTER = 4 + 36 + 4                  # like the menu's: Apply Changes with 4 around it
LIST_H = H - HEADER - FOOTER
TITLE = "Advanced Options"

menu_kit.HOVER_DIR = "hover_adv"

dialog = Panel("TFAdvancedOptionsDialog", "EditablePanel")   # the root: its children are the file's top-level blocks


# Header: the title and Close
header = box("Header", 0, 0, W, HEADER, 20)
title_w = text_width(TITLE, "Bold", 31)
close_x = W - 6 - 20
header.add(image("Face", 0, 0, W, HEADER, 1, IMG + "header"), bordered("Lines", 0, 0, W, HEADER, 2, B_HEADER),
           label("Title", 10, 0, title_w + 4, HEADER, 3, TITLE, "Menu_Title", C_TEXT),
           key_shadow("CloseShadow", close_x, 8, 20, 20, 3),
           key("Close", close_x, 8, 20, 20, 3, "r", None, font="Menu_Close", kind="danger", round_bg="Header"))
dialog.add(header)

# the rows, between the header and the footer, on an open accordion's body: its colour and 72-unit tile gaps. The code
# sizes each row to the list's width.
body = box("Body", 0, HEADER, W, LIST_H, 0, PaintBackground=1, BGColor_Override=C_SECTION, MouseInputEnabled=0)
body.add(grid_lines("Backdrop", 0, 0, W, LIST_H, 0, "section", 72, right=4))
dialog.add(body)
dialog.add(Panel("PanelListPanel", "CPanelListPanel", 0, HEADER, W, LIST_H, 1, PaintBackground=0,
                 BGColor_Override="Blank"))

# Footer: the menu's footer under the whole list, an edge above it, and Apply Changes, always lit (the menu's look while
# it has changes to apply)
foot = box("Footer", 0, H - FOOTER, W, FOOTER, 3, PaintBackground=1, BGColor_Override=C_SECTION)
foot.add(fill("Edge", 0, 0, W, 1, 1, C_EDGE), grid_lines("Gaps", 2, 2, W - 4, FOOTER - 2, 0, "section", 400, top=0))
aw = W - 8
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
             "PaintBackground": 1, "PaintBackgroundType": 0, "BGColor_Override": C_MENU, "PaintBorder": 1,
             "border": B_EDGE,
             # the rows' heights: a row like the menu's, a slider row with room for its ticks
             "control_w": W, "control_h": ROW, "slider_w": W, "slider_h": 30}.items():
    lines.append(f'\t\t"{k}"\t"{v}"')
lines.append("\t}")
for c in dialog.children:
    _write_panel(c, 1, lines)
lines.append("}")
Path(HUD / "resource/ui/tfadvancedoptionsdialog.res").write_bytes(("\r\n".join(lines) + "\r\n").encode("utf-8"))
write_hover_textures()
