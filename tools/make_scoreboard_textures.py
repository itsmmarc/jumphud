# Makes the scoreboard's textures in materials/vgui/logos/jh/scoreboard/, from the jumphud-svelte mockup
# (src/lib/mockups/scoreboard/). Read by resource/ui/scoreboard*.res and mvmscoreboard.res.
# The fades are opaque where they're darkest, and "$alpha" in their .vmt sets how dark that is. Running this keeps its value.
# Usage, from the HUD root: python tools/make_scoreboard_textures.py
import math
import re

from PIL import Image, ImageDraw

from make_menu_textures import LINEAR_LIGHT
from vtf import MATERIALS, texture, write_vtf

FOLDER = "logos/jh/scoreboard"
COMMENT = "made by tools/make_scoreboard_textures.py"
DARKEST = 0.60  # the fades' black in the mockup

# (position, black's opacity), from the mockup's .fade-left and .fade-corner. LEFT is even up to 70%, which is the lists' right
# edge at ListsFade's widths
LEFT = [(0.70, 0.60), (0.763, 0.51), (0.85, 0.30), (0.937, 0.09), (1, 0)]
CORNER = [(0.40, 0.60), (0.52, 0.51), (0.70, 0.30), (0.88, 0.09), (1, 0)]

# The MvM one, in units: ListsFade's height in mvmscoreboard.res. Full up to SOLID, which is behind the players, then
# MVM_SOFT as strong behind the credits, and fades out from SOFT_TOP to the top
MVM_H, SOLID, SOLID_END, MVM_SOFT, SOFT_TOP = 344, 140, 190, 0.65, 274

# The score bands, in units: ScoreBand's width in scoreboard_stacked_casual.res and scoreboard_casual_base.res, and where
# the slant is
BAND_H, RADIUS = 46, 8
BAND, BAND_SPLIT = (311, 153.5), (618, 309)
BLUE = ((104, 138, 161), (74, 101, 119))
RED = ((201, 74, 75), (152, 45, 48))


def tf2_alpha(opacity):
    """TF2 blends in linear light, so black needs more alpha to look like the mockup's."""
    return 1 - (1 - opacity) ** LINEAR_LIGHT


def black(opacity):
    """Opaque at DARKEST, as the .vmt makes it lighter."""
    return (0, 0, 0, round(255 * tf2_alpha(opacity) / tf2_alpha(DARKEST)))


def fade(name, width, height, pixels):
    vmt = MATERIALS / FOLDER / f"{name}.vmt"
    picked = re.search(r'"\$alpha"\s+"?([\d.]+)', vmt.read_text()) if vmt.exists() else None
    texture(name, width, height, pixels, COMMENT, FOLDER, alpha=picked[1] if picked else round(tf2_alpha(DARKEST), 2))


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


def fade_mvm(size=256):
    def strength(up):
        solid = at([(SOLID, 1), (SOLID_END, 0)], up)
        soft = at([(SOFT_TOP, MVM_SOFT), (MVM_H, 0)], up)
        return solid + soft * (1 - solid)

    return [[black(at(LEFT, (x + 0.5) / size) * strength(MVM_H * (1 - (y + 0.5) / size))) for x in range(size)]
            for y in range(size)]


def band(units, mid, round_left=False, width=1024, height=128, scale=4):
    w, h = width * scale, height * scale
    sx, sy = w / units, h / BAND_H

    def gradient(top, bottom):
        im = Image.new("RGB", (1, h))
        im.putdata([tuple(round(a + (b - a) * y / (h - 1)) for a, b in zip(top, bottom)) for y in range(h)])
        return im.resize((w, h))

    def mask(*points):
        im = Image.new("L", (w, h), 0)
        ImageDraw.Draw(im).polygon([(x * sx, y * sy) for x, y in points], fill=255)
        return im

    im = gradient(*RED)
    im.paste(gradient(*BLUE), mask=mask((0, 0), (mid + 16, 0), (mid - 16, BAND_H), (0, BAND_H)))
    im = im.resize((width, height), Image.LANCZOS)
    gap = mask((mid + 15, 0), (mid + 17, 0), (mid - 15, BAND_H), (mid - 17, BAND_H)).resize((width, height), Image.LANCZOS)
    rows = []
    for y in range(height):
        row = []
        for x in range(width):
            ux, uy = (x + 0.5) * units / width, (y + 0.5) * BAND_H / height
            dx, dy = ux - (units - RADIUS), max(RADIUS - uy, uy - (BAND_H - RADIUS))
            if round_left:
                dx = max(dx, RADIUS - ux)
            out = math.hypot(dx, dy) - RADIUS if dx > 0 and dy > 0 else -1
            alpha = max(0, min(1, 0.5 - out * width / units))
            row.append((*im.getpixel((x, y)), round((255 - gap.getpixel((x, y))) * alpha)))
        rows.append(row)
    return rows


def band_gap():
    """GapCover in scoreboard_stacked_casual.res: the game without the HUD, as dark as fade_left.vmt makes it there."""
    dark = float(re.search(r'"\$alpha"\s+"?([\d.]+)', (MATERIALS / FOLDER / "fade_left.vmt").read_text())[1])
    tint = " ".join([f"{(1 - dark) ** (1 / LINEAR_LIGHT):.3f}"] * 3)
    write_vtf(MATERIALS / FOLDER / "band_gap.vtf", 4, 4, [[(128, 128, 255, 255)] * 4] * 4)    # flat. Its alpha is the cover's opacity
    (MATERIALS / FOLDER / "band_gap.vmt").write_text(f"""// {COMMENT}
"Refract"
{{
	"$normalmap" "vgui/{FOLDER}/band_gap"
	"$refractamount" 0
	"$bluramount" 0
	"$fadeoutonsilhouette" 0
	"$refracttint" "[{tint}]"
	"$ignorez" 1
}}
""")


if __name__ == "__main__":
    fade("fade_left", 512, 4, fade_left())
    fade("fade_corner_top", 256, 256, fade_corner(False))
    fade("fade_corner_bottom", 256, 256, fade_corner(True))
    fade("fade_mvm", 256, 256, fade_mvm())
    texture("band", 1024, 128, band(*BAND), COMMENT, FOLDER)
    texture("band_split", 2048, 128, band(*BAND_SPLIT, round_left=True, width=2048), COMMENT, FOLDER)
    band_gap()    # after fade_left
