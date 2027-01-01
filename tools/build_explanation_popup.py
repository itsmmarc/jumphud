# Builds resource/ui/explanationpopup.res: the first-run tips and TF2's casual/competitive ones (globalexplanations.res).
# Run from anywhere: python tools/build_explanation_popup.py. Restart TF2 if hover textures changed.
# The tail is materials/vgui/callout_tail.vmt.
#
# How TF2 lays it out (econ_controls.cpp, CExplanationPopup):
# - The popup's height is the body's height + its YPos + 30, so the bottom 30 units hold the position and the keys.
# - It moves PrevButton, NextButton, PositionLabel and CloseButton to its corners by name, whatever their XPos and YPos. So
#   each is a see-through box with a margin, and the key inside sends its command to the popup (ActionSignalLevel).
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import menu_kit  # noqa: E402
from menu_kit import (C_LABEL, C_TEXT, HUD, IMG, Panel, _write_panel, bordered, box, child, image, key,  # noqa: E402
                      key_shadow, label, write_hover_textures)

menu_kit.HOVER_DIR = "hover_popup"

RIM, HEADER = 3, 28
WELL_Y = RIM + HEADER + RIM
PAD = 8                       # the text's inset in the well, like the menu window's
CLOSE = 20                    # the dialogs' Close key
CLOSE_IN = 4                  # its gap to the title bar's top and right
KEY_W, KEY_H = 56, 18         # Back and Next
KEY_BOTTOM = 6                # from the popup's bottom: 3 rim + 3, which leaves 6 between the body and the keys
SHADOW_L, SHADOW_T, SHADOW_B = 2, 1, 3      # how far key_shadow reaches past a key

root = Panel("ExplanationPopup", None)      # the popup: its children are the file's top-level blocks

# The popup animates to its own height after the controls load, so AutoResize keeps the frame's distance from its right and
# bottom edges: 3 down and right, 1 right only.
DOWN_RIGHT, RIGHT = 3, 1
root.add(image("Shade", 0, 0, "f0", "f0", 0, "logos/jh/hotbar/panel_shade", AutoResize=DOWN_RIGHT),   # darker toward the bottom
         bordered("Rim", 0, 0, "f0", "f0", 1, "Button_Panel_Rim_Frame", AutoResize=DOWN_RIGHT),
         bordered("Well", RIM, WELL_Y, "f6", f"f{WELL_Y + RIM}", 1, "Button_Panel_Well_Frame", AutoResize=DOWN_RIGHT))

header = box("Header", RIM, RIM, "f6", HEADER, 2, MouseInputEnabled=0, AutoResize=RIGHT)
header.add(image("Face", 0, 0, "f0", "f0", 1, IMG + "header", AutoResize=RIGHT),
           bordered("Plate", 0, 0, "f0", "f0", 2, "Menu_Plate_Frame", AutoResize=RIGHT))
root.add(header)
# the title over the title bar: a label the code fills (%title%), clear of Close
root.add(label("TitleLabel", RIM + PAD, RIM, f"f{2 * (RIM + PAD) + CLOSE}", HEADER, 5, "%title%", "Menu_Group", C_TEXT,
               AutoResize=RIGHT))

# Close, top right: CLOSE_IN from the title bar's top and right
close = box("CloseButton", 0, 0, CLOSE + CLOSE_IN + RIM + SHADOW_L, RIM + CLOSE_IN + CLOSE + SHADOW_B, 10,
            PaintBackground=0, skip_autoresize=1)
close.add(key_shadow("Shadow", SHADOW_L, RIM + CLOSE_IN, CLOSE, CLOSE, 1),
          key("Key", SHADOW_L, RIM + CLOSE_IN, CLOSE, CLOSE, 2, "r", None, font="Menu_Close", kind="danger",
              round_bg="Header"))
root.add(close)

root.add(label("TextLabel", RIM + PAD, WELL_Y + PAD, f"f{2 * (RIM + PAD)}", 135, 5, "%body%", "Menu_Window_Item", C_TEXT,
               "north-west", Wrap=1, auto_tall_tocontents=1))

# the bottom row: Back at the left, the position in the middle, Next at the right
row_h = KEY_H + KEY_BOTTOM + SHADOW_T        # each box, from the key's shadow top to the popup's bottom
prev = box("PrevButton", 0, 0, RIM + PAD + KEY_W + SHADOW_L, row_h, 10, PaintBackground=0, skip_autoresize=1)
prev.add(key_shadow("Shadow", RIM + PAD, SHADOW_T, KEY_W, KEY_H, 1),
         key("Key", RIM + PAD, SHADOW_T, KEY_W, KEY_H, 2, "Back", None, font="Menu_Button", kind="button",
             round_bg="Well"))
nxt = box("NextButton", 0, 0, SHADOW_L + KEY_W + RIM + PAD, row_h, 10, PaintBackground=0, skip_autoresize=1)
nxt.add(key_shadow("Shadow", SHADOW_L, SHADOW_T, KEY_W, KEY_H, 1),
        key("Key", SHADOW_L, SHADOW_T, KEY_W, KEY_H, 2, "Next", None, font="Menu_Button", kind="button",
            round_bg="Well"))
# centred on the keys: as tall as twice the keys' centre's height above the bottom
pos_h = 2 * (KEY_BOTTOM + KEY_H // 2)
root.add(prev, label("PositionLabel", 0, 0, 60, pos_h, 5, "%explanationnumber%", "Menu_Item", C_LABEL, "center",
                     skip_autoresize=1), nxt)

# the popup's own commands, sent to it through ActionSignalLevel (key() writes an engine command, or none)
for k, command in ((child(close, "Key"), "close"), (child(prev, "Key"), "prevexplanation"),
                   (child(nxt, "Key"), "nextexplanation")):
    child(k, "Click").keys["Command"] = command

lines = ["// FIRST-RUN TIPS (CExplanationPopup controls) in the menu window's style, built by tools/build_explanation_popup.py.",
         "// Tune values there, or note hand edits before regenerating.",
         '"Resource/UI/ExplanationPopup.res"', "{"]
for c in root.children:
    _write_panel(c, 1, lines)
lines.append("}")
Path(HUD / "resource/ui/explanationpopup.res").write_bytes(("\r\n".join(lines) + "\r\n").encode("utf-8"))
write_hover_textures()
print("wrote resource/ui/explanationpopup.res")
