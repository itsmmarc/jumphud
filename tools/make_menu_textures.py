# Makes the HUD Settings menu's textures in materials/vgui/logos/jh/settings/: the Dev Keys gradients and lamp borders
# from the jumphud-svelte mockup (src/lib/mockups/themes.css, [data-theme="dev-keys"]).
# Usage, from the HUD root: python tools/make_menu_textures.py
#
# Hover looks are flat scheme colours (Menu_*_Hover), not images: a click button draws its hover image over its own text
# and lamp. Gradients are drawn by ImagePanels with scaleImage, so they stretch to any size. The lamp and frame textures are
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


def cross_line(width, height, rgb, thickness=3):
    """A see-through image with an anti-aliased line from the bottom-left corner to the top-right."""
    from PIL import Image, ImageDraw
    scale = 4
    im = Image.new("L", (width * scale, height * scale), 0)
    ImageDraw.Draw(im).line([(0, height * scale), (width * scale, 0)], fill=255, width=thickness * scale)
    im = im.resize((width, height), Image.LANCZOS)
    return [[(*rgb, im.getpixel((x, y))) for x in range(width)] for y in range(height)]


def pieces(color, lit):
    """96 x 96 in 32 px pieces. lit(column, row) says which of the 3 x 3 pieces are filled."""
    clear = (0, 0, 0, 0)
    return [[color if lit(x // 32, y // 32) else clear for x in range(96)] for y in range(96)]


GRADIENTS = {
    # name: (top, bottom, what it's for)
    "key": ("#494b3f", "#383a30", "a key's face (--key)"),
    "key_down": ("#161712", "#23241e", "a selected key's face, sunk in (--key-down)"),
    "lit": ("#a3cb4c", "#7fa82c", "a lit key: a ticked checkbox, Apply Changes with changes, a confirm button (--lit)"),
    "section": ("#35372d", "#2c2d26", "a section's header"),
    "header": ("#383a30", "#2b2c25", "the menu's header bar"),
}


def main():
    for name, (top, bottom, comment) in GRADIENTS.items():
        texture(name, 4, 64, vertical(hex_rgba(top), hex_rgba(bottom)), f"HUD Settings menu: {comment}. A vertical gradient, scaled.")

    # The current tab: darker at the top, lit green at the bottom, over the header
    texture("tab_on", 4, 64, vertical((0, 0, 0, 64), (*LAMP, 51)),
            "HUD Settings menu: the current tab's glow, shining up from its lamp. Scaled over the header.")
    # A toggle row's hover: the open section's colour, brightening to the mockup's green tint on the right, near the
    # checkbox. Opaque (worked out over Menu_Section_Background), because TF2 blends see-through colours in linear light,
    # which made a see-through tint much stronger than the mockup's. The row's label and checkbox draw above it.
    section_bg = (40, 41, 34, 255)
    tint = tuple(round(b * 0.84 + l * 0.16) for b, l in zip(section_bg[:3], LAMP)) + (255,)
    texture("row_hover", 64, 4, horizontal([section_bg, tint], 64),
            "HUD Settings menu: a toggle row's hover, brighter on the right near its checkbox. A horizontal gradient, scaled.")
    texture("section_hover", 4, 64, vertical(hex_rgba("#3c4033"), hex_rgba("#3a4726")),
            "HUD Settings menu: a section header's hover. A vertical gradient, scaled; the title draws above it.")
    # A selected key's lamp, 1.5 units: drawn in a 2-unit ImagePanel, with its top quarter clear
    texture("lamp_on", 4, 8, [[(0, 0, 0, 0)] * 4] * 2 + [[(*LAMP, 255)] * 4] * 6,
            "HUD Settings menu: a selected key's lamp. In a 2-unit-tall ImagePanel it's 1.5 units, like the mockup's.")
    texture("disabled", 64, 32, cross_line(64, 32, (181, 183, 165)),
            "HUD Settings menu: Disabled's swatch is crossed out, bottom left to top right, like the mockup's.")
    texture("rainbow", 128, 4, horizontal([hex_rgba(c) for c in ("#ff0000", "#ffff00", "#00ff00", "#00ffff", "#0000ff", "#ff00ff")]),
            "HUD Settings menu: the Rainbow swatch. A horizontal gradient, scaled.")

    # Borders (scalable_image, 32 px pieces)
    texture("frame_hover", 96, 96, pieces(LAMP_DIM, lambda c, r: c != 1 or r == 0),
            "HUD Settings menu: a radio tile's hover outline on the top and sides (border Menu_Tile_Hover).")
    texture("frame_on", 96, 96, pieces((*LAMP, 255), lambda c, r: c != 1 or r == 0),
            "HUD Settings menu: the selected radio tile's outline on the top and sides (border Menu_Tile_Selected).")


if __name__ == "__main__":
    main()
