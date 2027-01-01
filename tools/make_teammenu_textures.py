# Makes the team menu's slanted slabs in materials/vgui/logos/jh/teammenu/, from the jumphud-svelte mockup
# (src/lib/mockups/teammenu/). Read by the Team_Slab_ borders in resource/scheme/borders_scheme.res, which cut them in 9.
# Usage, from the HUD root: python tools/make_teammenu_textures.py
import math

from make_menu_textures import LINEAR_LIGHT
from make_scoreboard_textures import BLUE, RED
from vtf import lerp, texture

FOLDER = "logos/jh/teammenu"
COMMENT = "made by tools/make_teammenu_textures.py"
WIDTH, HEIGHT = 512, 256

# In units: each button's height, the slant across it, half the gap at the seam, and the outer corners
JUMP_TALL, CASUAL_TALL = 88, 84
SLANT, GAP, RADIUS = 40, 1, 8

GREEN = (143, 195, 31)
PALE = (229, 228, 214)  # Button_Icon
# Their opacity in the mockup, top and bottom
HOVER, REST = (0.06, 0.3), (0.15, 0.08)
BEHIND = 12  # about how bright the map is through the menu's background


def tf2_color(color, opacity):
    """TF2 blends in linear light, so a light color has to be darker to look like the mockup's."""
    def linear(c):
        return (c / 255) ** LINEAR_LIGHT
    mixed = [linear(c * opacity + BEHIND * (1 - opacity)) for c in color]
    return [round(255 * max(0, (m - linear(BEHIND) * (1 - opacity)) / opacity) ** (1 / LINEAR_LIGHT)) for m in mixed]


def slab(tall, color, left, radius=0):
    """color: from 0 at the top to 1 at the bottom, to (r, g, b, a). left: the slab left of the seam."""
    scale = HEIGHT / tall
    wide = WIDTH / scale
    rows = []
    for j in range(HEIGHT):
        r, g, b, a = color((j + 0.5) / HEIGHT)
        row = []
        for i in range(WIDTH):
            y = (j + 0.5) / scale
            x = (i + 0.5) / scale
            edge = wide - GAP - SLANT * y / tall  # the left slab's
            if not left:
                x, edge = wide - x, wide - GAP - SLANT * (1 - y / tall)
            inside = (edge - x) * math.cos(math.atan(SLANT / tall))
            dx, dy = radius - x, max(radius - y, y - (tall - radius))
            if dx > 0 and dy > 0:
                inside = min(inside, radius - math.hypot(dx, dy))
            row.append((r, g, b, round(a * max(0, min(1, 0.5 + inside * scale)))))
        rows.append(row)
    return rows


def glass(color, top, bottom):
    def at(t):
        opacity = top + (bottom - top) * t
        return *tf2_color(color, opacity), 255 * opacity
    return at


def team(colors):
    return lambda t: (*lerp(*colors, t), 255)


if __name__ == "__main__":
    for name, tall, color, left, radius in (
        ("slab_left", JUMP_TALL, glass(PALE, *REST), True, 0),
        ("slab_right", JUMP_TALL, glass(PALE, *REST), False, 0),
        ("slab_left_hover", JUMP_TALL, glass(GREEN, *HOVER), True, 0),
        ("slab_right_hover", JUMP_TALL, glass(GREEN, *HOVER), False, 0),
        ("slab_blue", CASUAL_TALL, team(BLUE), True, RADIUS),
        ("slab_red", CASUAL_TALL, team(RED), False, RADIUS),
    ):
        texture(name, WIDTH, HEIGHT, slab(tall, color, left, radius), COMMENT, FOLDER)
