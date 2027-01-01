# Makes the scoreboard's textures in materials/vgui/logos/jh/scoreboard/, from the jumphud-svelte mockup
# (src/lib/mockups/scoreboard/). Read by resource/ui/scoreboard_base.res and scoreboard_casual.res.
# Usage, from the HUD root: python tools/make_scoreboard_textures.py
import math

from PIL import Image, ImageDraw

from make_menu_textures import LINEAR_LIGHT
from vtf import texture

FOLDER = "logos/jh/scoreboard"
COMMENT = "made by tools/make_scoreboard_textures.py"

# (position, black's opacity), from the mockup's .fade-left and .fade-corner. LEFT is even up to 70%, which is the lists' right
# edge at ListsFade's widths
LEFT = [(0.70, 0.60), (0.763, 0.51), (0.85, 0.30), (0.937, 0.09), (1, 0)]
CORNER = [(0.40, 0.60), (0.52, 0.51), (0.70, 0.30), (0.88, 0.09), (1, 0)]

# The score band, in units. Its size is ScoreBand's in scoreboard_casual.res
BAND_W, BAND_H, MID, RADIUS = 308, 46, 153.5, 8
SEAM = (14, 14, 14)
BLUE = ((104, 138, 161), (74, 101, 119))
RED = ((201, 74, 75), (152, 45, 48))


def black(opacity):
    """TF2 blends in linear light, so black needs more alpha to look like the mockup's."""
    return (0, 0, 0, round(255 * (1 - (1 - opacity) ** LINEAR_LIGHT)))


def at(stops, t):
    if t <= stops[0][0]:
        return stops[0][1]
    for (t0, a), (t1, b) in zip(stops, stops[1:]):
        if t <= t1:
            return a + (b - a) * (t - t0) / (t1 - t0)
    return stops[-1][1]


def fade_left(width=512):
    return [[black(at(LEFT, (x + 0.5) / width)) for x in range(width)]] * 4


def fade_corner(bottom, size=256):
    """Darkest in the top right corner, or the bottom right."""
    rows = [[black(at(CORNER, math.hypot(1 - (x + 0.5) / size, (y + 0.5) / size))) for x in range(size)] for y in range(size)]
    return rows[::-1] if bottom else rows


def band(width=1024, height=128, scale=4):
    w, h = width * scale, height * scale
    sx, sy = w / BAND_W, h / BAND_H

    def gradient(top, bottom):
        im = Image.new("RGB", (1, h))
        im.putdata([tuple(round(a + (b - a) * y / (h - 1)) for a, b in zip(top, bottom)) for y in range(h)])
        return im.resize((w, h))

    def mask(*points):
        im = Image.new("L", (w, h), 0)
        ImageDraw.Draw(im).polygon([(x * sx, y * sy) for x, y in points], fill=255)
        return im

    im = Image.new("RGB", (w, h), SEAM)
    im.paste(gradient(*BLUE), mask=mask((0, 0), (MID + 15, 0), (MID - 17, BAND_H), (0, BAND_H)))
    im.paste(gradient(*RED), mask=mask((MID + 17, 0), (BAND_W, 0), (BAND_W, BAND_H), (MID - 15, BAND_H)))
    im = im.resize((width, height), Image.LANCZOS)
    rows = []
    for y in range(height):
        row = []
        for x in range(width):
            ux, uy = (x + 0.5) * BAND_W / width, (y + 0.5) * BAND_H / height
            dx, dy = ux - (BAND_W - RADIUS), max(RADIUS - uy, uy - (BAND_H - RADIUS))
            out = math.hypot(dx, dy) - RADIUS if dx > 0 and dy > 0 else -1
            alpha = max(0, min(1, 0.5 - out * width / BAND_W))
            row.append((*im.getpixel((x, y)), round(255 * alpha)))
        rows.append(row)
    return rows


if __name__ == "__main__":
    texture("fade_left", 512, 4, fade_left(), COMMENT, FOLDER)
    texture("fade_corner_top", 256, 256, fade_corner(False), COMMENT, FOLDER)
    texture("fade_corner_bottom", 256, 256, fade_corner(True), COMMENT, FOLDER)
    texture("band", 1024, 128, band(), COMMENT, FOLDER)
