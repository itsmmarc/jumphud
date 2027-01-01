# Makes resource/scheme/fonts/jh_grade_good.ttf and jh_grade_bad.ttf, for the MvM grades (mvmcreditsubpanel.res and
# wavecompletesummarypanel.res): IBM Plex Sans Condensed Bold, where "good" only draws A and +, and "bad" everything else. The
# other characters are blank but just as wide, so two labels with the same text line up and show the grade in two colors.
# Usage, from the HUD root: python tools/make_grade_fonts.py
from pathlib import Path

from fontTools.subset import Options, Subsetter
from fontTools.ttLib import TTFont
from fontTools.ttLib.tables._g_l_y_f import Glyph

FONTS = Path(__file__).resolve().parent.parent / "resource/scheme/fonts"
SOURCE = FONTS / "ibmplexsanscondensed-bold.ttf"
GOOD = "A+"


def make(name, file, draws):
    font = TTFont(SOURCE)
    options = Options(layout_features=[], name_IDs=[], notdef_outline=False)
    options.drop_tables += ["GDEF", "GPOS", "GSUB", "meta"]
    subsetter = Subsetter(options)
    subsetter.populate(unicodes=range(32, 127))
    subsetter.subset(font)
    for code, glyph in font.getBestCmap().items():
        if not draws(chr(code)):
            font["glyf"][glyph] = Glyph()
            font["hmtx"][glyph] = (font["hmtx"][glyph][0], 0)
    # The font's license keeps the name "Plex" for the original
    ps = name.replace(" ", "")
    for i, text in {0: "Copyright 2017 IBM Corp., SIL Open Font License 1.1", 1: name, 2: "Regular", 3: ps, 4: name,
                    5: "Version 1.000", 6: ps}.items():
        font["name"].setName(text, i, 3, 1, 0x409)
        font["name"].setName(text, i, 1, 0, 0)
    font["OS/2"].usWeightClass, font["OS/2"].fsSelection, font["head"].macStyle = 400, 0x40, 0
    font.save(FONTS / file)
    print(f"wrote {file}")


if __name__ == "__main__":
    make("JH Grade Good", "jh_grade_good.ttf", lambda c: c in GOOD)
    make("JH Grade Bad", "jh_grade_bad.ttf", lambda c: c not in GOOD)
