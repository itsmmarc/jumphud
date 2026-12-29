"""Builds resource/ui/mainmenu_largesaves.res: the large saveloc bar (HUD Settings > Jump > Hotbar > Use Large Saveloc Hotbar).

Layout from the old jumphud's Save Locations bar (v2.6.4, mainmenuoverride_base.res): top centre, a row of save slots 0-10 then
the Save key, and under it a row of teleport slots 0-10 then the Teleport key. Styled like the main menu hotbar, 10% smaller
(resource/ui/mainmenu_hotbar.res): its Inset Well panel, heading and grid, and each key is a copy of a hotbar key. Slots are
toggle keys whose _On layer shows the selected slot (logged by jh_lsave_sel_N / jh_ltele_sel_N, cfg/jh/binds/saveloc.cfg); Save and
Teleport are stateless keys like the hotbar's.

The bar is LargeSaves, a gamemenu.res entry (OnlyInGame, so it hides at the main menu, like Hotbar), and each key's click is a
gamemenu.res entry (<key>_Click). It's 0 x 0 here, so it's hidden; resource/ui/custom/largesaves/largesaves_on.res, #based by
cfg/jumphud/jh_largesaves.txt while the setting is on, gives it its size (keep it in step with BAR_W x BAR_H) and hides the hotbar's
Saves group.

Run from the HUD root: python tools/build_large_saves.py
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "resource/ui/mainmenu_largesaves.res"

KEY = 27            # the hotbar's grid is 30: this bar and its tiles are 10% smaller
SLOTS = 11          # slots 0-10
COLS = SLOTS + 1    # then the Save / Teleport key
GRID_W = COLS * KEY + 1
GRID_H = 2 * KEY + 1
BAR_W = 6 + GRID_W + 6      # 6 in from the edge, like the hotbar's groups
BAR_H = 20 + GRID_H + 6     # as the hotbar: heading at 6, grid at 20, 6 under it
SLOT_FONT = "Button_Letter_17"   # Button_Letter (19) and Button_Icon_H24 at 90%, for the smaller tiles
ACTION_FONT = "Button_Icon_H22"
# the pressed key's shadow is a fixed-size blurred glyph (Toggle_Button_Shadow): at the hotbar's 30 its square ends 11.5 under the key's top;
# keep that in proportion to the key
SHADOW_Y = round(11.5 * KEY / 30 - 60.5)


def label(font, text, fg, **extra):
    return {"ControlName": "CExLabel", "XPos": "0", "YPos": "0", "Wide": "f0", "Tall": "f0", "Visible": "1", "Enabled": "1",
            "MouseInputEnabled": "0", "ProportionalToParent": "1", "Font": font, "LabelText": text, "TextAlignment": "center",
            "FGColor": fg, **extra}


def image(img, z):
    return {"ControlName": "ImagePanel", "XPos": "0", "YPos": "0", "ZPos": z, "Wide": "f0", "Tall": "f0", "Visible": "1",
            "Enabled": "1", "MouseInputEnabled": "0", "Image": img, "ScaleImage": "1", "ProportionalToParent": "1"}


def lamp_clip(name, z, colour):
    return {"ControlName": "EditablePanel", "XPos": "0", "YPos": "rs1", "ZPos": z, "Wide": "f0", "Tall": "p0.0667", "Visible": "1",
            "Enabled": "1", "MouseInputEnabled": "0", "ProportionalToParent": "1",
            name: label("Toggle_Button_Fill", "g", colour, XPos="cs-0.5", YPos="cs-0.5", ZPos="1", Wide="p3", Tall="60")}


def edge(wide, tall):
    return {"ControlName": "EditablePanel", "XPos": "0", "YPos": "0", "ZPos": "11", "Wide": wide, "Tall": tall, "Visible": "1",
            "Enabled": "1", "MouseInputEnabled": "0", "PaintBackground": "1", "BGColor_Override": "Toggle_Button_Edge",
            "ProportionalToParent": "1"}


def click(font):
    """The key's click, a gamemenu.res entry: hover gradient and lamp, the press border (as the hotbar's)."""
    return {"ControlName": "EditablePanel", "XPos": "0", "YPos": "0", "ZPos": "10", "Wide": "f0", "Tall": "f0", "Visible": "1",
            "Enabled": "1",
            "SubButton": {
                "ControlName": "CExImageButton", "XPos": "0", "YPos": "0", "Wide": "f0", "Tall": "f0", "Visible": "1", "Enabled": "1",
                "ProportionalToParent": "1", "Use_Proportional_Insets": "0", "TextInsetX": "0", "TextInsetY": "0", "Font": font,
                "TextAlignment": "center", "Sound_Depressed": "UI/buttonclick.wav", "PaintBackground": "1", "PaintBorder": "1",
                "FGColor": "Blank", "DefaultFGColor_Override": "Blank", "ArmedFGColor_Override": "Button_Hover_Text",
                "DepressedFGColor_Override": "Button_Hover_Text", "SelectedFGColor_Override": "Button_Hover_Text",
                "DefaultBGColor_Override": "Blank", "ArmedBGColor_Override": "Blank",
                "DepressedBGColor_Override": "Button_Press_Background", "SelectedBGColor_Override": "Button_Press_Background",
                "border_default": "NoBorder", "border_armed": "Button_Hover_Lamp", "border_selected": "Button_Press",
                "image_drawcolor": "White", "image_armedcolor": "White", "image_default": "logos/jh/blank",
                "image_armed": "logos/jh/hotbar/hover", "image_selected": "logos/jh/blank",
                "SubImage": {"ControlName": "ImagePanel", "XPos": "0", "YPos": "0", "ZPos": "-1", "Wide": "f0", "Tall": "f0",
                             "Visible": "1", "Enabled": "1", "MouseInputEnabled": "0", "ScaleImage": "1",
                             "ProportionalToParent": "1"}},
            "ProportionalToParent": "1"}


def key(name, col, row, font, text, toggle, on=False):
    """A hotbar key. toggle: a logged toggle's layers (unlit icon, and an _On panel of pressed-key layers); else a stateless key."""
    k = {"ControlName": "EditablePanel", "XPos": str(col * KEY), "YPos": str(row * KEY), "ZPos": str(col + 1),
         "Wide": str(KEY + 1), "Tall": str(KEY), "Visible": "1", "Enabled": "1"}
    k[f"{name}_Face"] = image("logos/jh/settings/key", "0")
    k[f"{name}_Bevel"] = {"ControlName": "EditablePanel", "XPos": "0", "YPos": "0", "ZPos": "3", "Wide": "f0", "Tall": "f0",
                          "Visible": "1", "Enabled": "1", "MouseInputEnabled": "0", "PaintBackground": "0", "PaintBorder": "1",
                          "border": "Toggle_Button_Bevel", "ProportionalToParent": "1"}
    k[f"{name}_LampClip"] = lamp_clip(f"{name}_Lamp", "5", "Toggle_Button_Lamp_Off")
    k[f"{name}_Icon"] = label(font, text, "Toggle_Button_Icon_Off" if toggle else "Button_Icon", ZPos="7")
    if toggle:
        k[f"{name}_On"] = {
            "ControlName": "EditablePanel", "XPos": "0", "YPos": "0", "ZPos": "8", "Wide": "f0", "Tall": "f0",
            "Visible": "1" if on else "0", "Enabled": "1", "MouseInputEnabled": "0", "ProportionalToParent": "1",
            f"{name}_OnBody": image("logos/jh/settings/key_down", "1"),
            f"{name}_OnLampClip": lamp_clip(f"{name}_OnLamp", "2", "Toggle_Button_Lamp_On"),
            f"{name}_OnShadow": label("Toggle_Button_Shadow", "g", "Toggle_Button_Shadow", XPos="cs-0.5", YPos=str(SHADOW_Y), ZPos="3",
                                      Wide="p3", Tall="79"),
            f"{name}_OnIcon": label(font, text, "Toggle_Button_Icon_On", ZPos="4"),
        }
    k[f"{name}_Click"] = click(font)
    k[f"{name}_EdgeT"] = edge("f0", "1")
    k[f"{name}_EdgeL"] = edge("1", "f0")
    return k


def grid():
    g = {"ControlName": "EditablePanel", "XPos": "6", "YPos": "20", "ZPos": "4", "Wide": str(GRID_W), "Tall": str(GRID_H),
         "Visible": "1", "Enabled": "1",
         "GridRound": {"ControlName": "EditablePanel", "XPos": "0", "YPos": "0", "ZPos": "12", "Wide": str(GRID_W),
                       "Tall": str(GRID_H), "Visible": "1", "Enabled": "1", "MouseInputEnabled": "0", "PaintBackground": "0",
                       "PaintBorder": "1", "border": "Toggle_Button_Grid_Round"},
         "GridEdgeR": {"ControlName": "EditablePanel", "XPos": str(GRID_W - 1), "YPos": "0", "ZPos": "10", "Wide": "1",
                       "Tall": str(GRID_H), "Visible": "1", "Enabled": "1", "MouseInputEnabled": "0", "PaintBackground": "1",
                       "BGColor_Override": "Toggle_Button_Edge"},
         "GridEdgeB": {"ControlName": "EditablePanel", "XPos": "0", "YPos": str(GRID_H - 1), "ZPos": "10", "Wide": str(GRID_W),
                       "Tall": "1", "Visible": "1", "Enabled": "1", "MouseInputEnabled": "0", "PaintBackground": "1",
                       "BGColor_Override": "Toggle_Button_Edge"}}
    for row, (prefix, action, icon) in enumerate([("LS", "LSave", "a"), ("LT", "LTele", "e")]):
        for n in range(SLOTS):
            # slot 0 is the default: an empty selection file (startup clears it, as jh_saveloc / jh_tele go back to slot 0)
            g[f"{prefix}{n}"] = key(f"{prefix}{n}", n, row, SLOT_FONT, str(n), True, on=n == 0)
        g[action] = key(action, SLOTS, row, ACTION_FONT, icon, False)
    return g


def bar():
    b = {"ControlName": "EditablePanel", "XPos": "cs-0.5", "YPos": "20", "ZPos": "15",
         "Wide": "0", "Tall": "0",      # hidden: largesaves_on.res sizes it (a gamemenu entry's Visible is set by the game)
         "Visible": "1", "Enabled": "1", "ProportionalToParent": "1", "PaintBackground": "1", "BGColor_Override": "Button_Panel_Rim",
         "PaintBorder": "0", "border": "NoBorder"}
    b["Shade"] = {"ControlName": "ImagePanel", "XPos": "0", "YPos": "0", "ZPos": "1", "Wide": str(BAR_W), "Tall": str(BAR_H),
                  "Visible": "1", "Enabled": "1", "MouseInputEnabled": "0", "Image": "logos/jh/hotbar/panel_shade", "ScaleImage": "1"}
    b["Rim"] = {"ControlName": "EditablePanel", "XPos": "0", "YPos": "0", "ZPos": "2", "Wide": str(BAR_W), "Tall": str(BAR_H),
                "Visible": "1", "Enabled": "1", "MouseInputEnabled": "0", "PaintBackground": "0", "PaintBorder": "1",
                "border": "Button_Panel_Rim_Frame"}
    b["Well"] = {"ControlName": "EditablePanel", "XPos": "3", "YPos": "3", "ZPos": "2", "Wide": str(BAR_W - 6),
                 "Tall": str(BAR_H - 6), "Visible": "1", "Enabled": "1", "MouseInputEnabled": "0", "PaintBackground": "0",
                 "PaintBorder": "1", "border": "Button_Panel_Well_Frame"}
    b["SavesHeading"] = {"ControlName": "CExLabel", "XPos": "6", "YPos": "6", "ZPos": "3", "Wide": str(GRID_W), "Tall": "11",
                         "Visible": "1", "Enabled": "1", "MouseInputEnabled": "0", "Font": "Button_Panel_Heading",
                         "LabelText": "Save Locations", "TextAlignment": "west", "FGColor": "Button_Panel_Heading"}
    b["Grid"] = grid()
    return b


def write(name, block, depth):
    tab = "\t" * depth
    out = [f'{tab}"{name}"', f"{tab}{{"]
    for k, v in block.items():
        if isinstance(v, dict):
            out += write(k, v, depth + 1)
        else:
            out.append(f'{tab}\t"{k}"\t"{v}"')
    out.append(f"{tab}}}")
    return out


HEADER = f"""// ==================================================================================================================================================
// LARGE SAVELOC BAR, built by tools/build_large_saves.py (edit that, then rebuild). HUD Settings > Jump > Hotbar > Use Large Saveloc Hotbar.
// The old jumphud's Save Locations layout (slots 0-10 and Save, then slots 0-10 and Teleport) in the hotbar's style; each key copies a hotbar key.
// Hidden (0 x 0) unless cfg/jumphud/jh_largesaves.txt #bases resource/ui/custom/largesaves/largesaves_on.res. The selected slots' _On layers
// are logged by jh_lsave_sel_N and jh_ltele_sel_N (cfg/jh/binds/saveloc.cfg), #based before this file.
// ==================================================================================================================================================
"""


def main():
    lines = write("Resource/UI/MainMenuOverride.res", {"MainMenuOverride": {"LargeSaves": bar()}}, 0)
    OUT.write_text(HEADER + "\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    print(f"wrote {OUT.relative_to(ROOT)} ({BAR_W} x {BAR_H})")


if __name__ == "__main__":
    main()
