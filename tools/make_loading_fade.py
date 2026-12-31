# Makes the loading screen's fade to black, materials/vgui/logos/jh/loading/fade. resource/ui/statsummary.res draws it.
# Usage, from the HUD root: python tools/make_loading_fade.py
from make_menu_textures import LINEAR_LIGHT
from vtf import texture

TALL = 104      # LoadingFade's height, in units
SOLID = 42      # solid black at the bottom: has to cover the loading window (loadingdialogvac.res) at 960p, where it's tallest in units
LAYERS = 2      # how many times statsummary.res draws it
HEIGHT = 256


def fade(up):
    """The black at this many units from the bottom of the screen."""
    t = max(0, min(1, (TALL - up) / (TALL - SOLID)))
    dark = t * t * (3 - 2 * t)
    return (0, 0, 0, round(255 * (1 - (1 - dark) ** (LINEAR_LIGHT / LAYERS))))


if __name__ == "__main__":
    rows = [[fade(TALL * (1 - (y + 0.5) / HEIGHT))] * 4 for y in range(HEIGHT)]
    texture("fade", 4, HEIGHT, rows, "made by tools/make_loading_fade.py", "logos/jh/loading")
