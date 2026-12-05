# Makes the HUD Settings menu's textures in materials/vgui/logos/jh/settings/: the Dev Keys gradients and lamp borders
# from the jumphud-svelte mockup (src/lib/mockups/themes.css, [data-theme="dev-keys"]).
# Usage, from the HUD root: python tools/make_menu_textures.py
#
# Gradients are drawn by ImagePanels with scaleImage, so they stretch to any size. The lamp and frame textures are
# scalable_image borders (resource/scheme/borders_scheme.res): only their 32 px edge pieces are drawn, at the border's
# draw_corner size, so a band stays the same number of units thick at any panel size.
from vtf import hex_rgba, lerp, texture

LAMP = (143, 195, 31)        # --color-dev-accent
LAMP_DIM = (*LAMP, 153)      # rgb(143 195 31 / 0.6), the hover lamp


def vertical(top, bottom, width=4, height=64):
    return [[lerp(top, bottom, y / (height - 1))] * width for y in range(height)]


def horizontal(stops, width=128, height=4):
    row = []
    for x in range(width):
        t = x / (width - 1) * (len(stops) - 1)
        i = min(int(t), len(stops) - 2)
        row.append(lerp(stops[i], stops[i + 1], t - i))
    return [row] * height


def pieces(color, lit):
    """96 x 96 in 32 px pieces. lit(column, row) says which of the 3 x 3 pieces are filled."""
    clear = (0, 0, 0, 0)
    return [[color if lit(x // 32, y // 32) else clear for x in range(96)] for y in range(96)]


GRADIENTS = {
    # name: (top, bottom, what it's for)
    "key": ("#494b3f", "#383a30", "a key's face (--key)"),
    "key_hover": ("#505444", "#47572a", "a key's face while hovered (--key-hover), shown by the click button's image_armed"),
    "key_down": ("#161712", "#23241e", "a selected key's face, sunk in (--key-down)"),
    "lit": ("#a3cb4c", "#7fa82c", "a lit key: a ticked checkbox, Apply Changes with changes, a confirm button (--lit)"),
    "section": ("#35372d", "#2c2d26", "a section's header"),
    "section_hover": ("#3c4033", "#3a4726", "a section's header while hovered"),
    "header": ("#383a30", "#2b2c25", "the menu's header bar"),
    "key_danger": ("#5a4339", "#67332a", "a Reset or Close key's face while hovered (--danger)"),
}
DANGER = (224, 112, 95, 255)  # --danger-edge


def main():
    for name, (top, bottom, comment) in GRADIENTS.items():
        texture(name, 4, 64, vertical(hex_rgba(top), hex_rgba(bottom)), f"HUD Settings menu: {comment}. A vertical gradient, scaled.")

    # The current tab: darker at the top, lit green at the bottom, over the header
    texture("tab_on", 4, 64, vertical((0, 0, 0, 64), (*LAMP, 51)),
            "HUD Settings menu: the current tab's glow, shining up from its lamp. Scaled over the header.")
    texture("tab_hover", 4, 64, vertical((*LAMP, 0), (*LAMP, 36)),
            "HUD Settings menu: a tab's glow while hovered. Scaled over the header.")
    # A row's hover: see-through, brighter towards the checkbox on the right
    texture("row_hover", 64, 4, horizontal([(*LAMP, 0), (*LAMP, 41)], 64),
            "HUD Settings menu: a toggle row's hover, brighter on the right near its checkbox. A horizontal gradient, scaled.")
    texture("rainbow", 128, 4, horizontal([hex_rgba(c) for c in ("#ff0000", "#ffff00", "#00ff00", "#00ffff", "#0000ff", "#ff00ff")]),
            "HUD Settings menu: the Rainbow swatch. A horizontal gradient, scaled.")

    # Borders (scalable_image, 32 px pieces)
    texture("lamp_left", 96, 96, pieces(LAMP_DIM, lambda c, r: c == 0),
            "HUD Settings menu: a list item's hover lamp on the left (border Menu_Hover_Lamp_Left). Only the left pieces are filled.")
    texture("lamp_danger", 96, 96, pieces(DANGER, lambda c, r: r == 2),
            "HUD Settings menu: a Reset or Close key's red hover lamp along the bottom (border Menu_Danger_Lamp).")
    texture("frame_hover", 96, 96, pieces(LAMP_DIM, lambda c, r: c != 1 or r == 0),
            "HUD Settings menu: a radio tile's hover outline on the top and sides (border Menu_Tile_Hover).")
    texture("frame_on", 96, 96, pieces((*LAMP, 255), lambda c, r: c != 1 or r == 0),
            "HUD Settings menu: the selected radio tile's outline on the top and sides (border Menu_Tile_Selected).")


if __name__ == "__main__":
    main()
