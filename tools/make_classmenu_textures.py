# Makes the class menu's lights in materials/vgui/logos/jh/classmenu/, from the jumphud-svelte mockup (src/lib/mockups/classmenu/).
# launcher_light is Jump's, row_light is Casual's, and the others are the team menu's. Read by the Class_ and Team_Light borders in resource/scheme/borders_scheme.res.
# Usage, from the HUD root: python tools/make_classmenu_textures.py
import math

from make_menu_textures import LINEAR_LIGHT
from vtf import texture

LIGHT = (233, 247, 196)
POOL, GLOW = 0.56, 0.42  # the brightest part of each, over black
# In parts of the image. The glow is the pool's shape below the pool's middle, so both end at the same edge
MIDDLE_Y, WIDE, POOL_TALL, GLOW_TALL = 0.86, 0.46, 0.11, 0.65
ROW = 0.5


def fade(distance):
    """1 to 0, level at the end. The light is added, so on a dark map a sharper end shows as an edge."""
    return max(0, 1 - distance ** 2) ** 3


def launcher_light(width=512, height=256):
    rows = []
    for j in range(height):
        y = (j + 0.5) / height - MIDDLE_Y
        row = []
        for i in range(width):
            x = ((i + 0.5) / width - 0.5) / WIDE
            pool = POOL * fade(math.hypot(x, y / POOL_TALL))
            glow = GLOW * fade(math.hypot(x, y / (GLOW_TALL if y < 0 else POOL_TALL)))
            both = (pool ** LINEAR_LIGHT + glow ** LINEAR_LIGHT) ** (1 / LINEAR_LIGHT)
            row.append((*(round(c * both) for c in LIGHT), 255))
        rows.append(row)
    return rows


def light(covers, width=512, height=64):
    """White, as the borders tint it. covers: how much of the button it covers, from the left, so it stays off the player count."""
    return [[(*[round(255 * ROW * fade(math.hypot((i + 0.5) / width / covers * 2 - 1, (j + 0.5) / height * 2 - 1)))] * 3, 255)
             for i in range(width)] for j in range(height)]


if __name__ == "__main__":
    texture("launcher_light", 512, 256, launcher_light(), "made by tools/make_classmenu_textures.py", "logos/jh/classmenu", additive=True)
    for name, covers in (("row_light", 0.8), ("logo_light", 0.6), ("text_light", 1)):
        texture(name, 512, 64, light(covers), "made by tools/make_classmenu_textures.py", "logos/jh/classmenu", additive=True)
