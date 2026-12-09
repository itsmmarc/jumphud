"""Keep the shadow fonts in sync with the fonts they copy, and write the Blur and Offset options' files.

Shadow labels (the ones coloured Main_Shadow / Main_Shadow_Transparent) use <Font>_Shadow instead of <Font>, so
the Shadow Style option can blur them without touching the text they sit under. Each <Font>_Shadow is a copy of
<Font>, placed right after it, in every scheme file that defines <Font>: fonts_scheme.res, font_showcase.res and
each font_prim_*.res, so a shadow always matches the picked main font.

Blur (the default): clientscheme.res #bases resource/ui/custom/shadow/blur.res right below
cfg/jumphud/jh_shadow_style.txt. #base merges key by key, so that file only adds "blur" "2" to each "1" block and works
on top of whichever font option is picked. Offset: jh_shadow_style_offset logs a #base of offset.res, the same blocks
with "blur" "0", into jh_shadow_style.txt, which comes first and so wins.

Run from the HUD root after changing one of the fonts below (in any of those files), or after adding a font to
FONTS:  python tools/shadow_fonts.py
It replaces every <Font>_Shadow block with a fresh copy of <Font>, so tune the source font, not the copy.
"""
import glob
import re
import sys

FONTS = """
ClassSymbols24 ClassSymbols120 HudFontMediumBigBold HudFontMediumSmallBold HudFontSmallestBold HypnotizeIcons80
Ingame_Large Ingame_Medium m0refont12 m0refont14 m0refont16 m0refont18 m0refont24 MatchSummaryStatsAndMedals
Score_ExtraLarge Score_Large Score_Medium Score_Small Showcase_Speedo_Large Showcase_Speedo_Medium
Showcase_Speedo_Small Symbols14 Symbols16 Symbols20 Symbols24 Symbols28 TargetID TargetID_Medium TargetID_Small
TeamName Uber_Spec_10
""".split()
SUFFIX = "_Shadow"
BLUR = "2"
BLUR_FILE = "resource/ui/custom/shadow/blur.res"
OFFSET_FILE = "resource/ui/custom/shadow/offset.res"
SCHEME_FILES = [
    "resource/scheme/fonts_scheme.res",
    "resource/ui/custom/#customization_menu/font_showcase.res",
    *sorted(glob.glob("resource/ui/custom/fonts/font_prim_*.res")),
]

LOWER = {f.lower(): f for f in FONTS}
NAME_LINE = re.compile(r'^(\s*)("?)([A-Za-z0-9_]+)("?)(\s*(//.*)?)$')


def block_end(lines, start):
    """Index of the line closing the block whose name is on lines[start], or None if no block follows."""
    j = start + 1
    while j < len(lines) and lines[j].strip() == "":
        j += 1
    if j >= len(lines) or not lines[j].strip().startswith("{"):
        return None
    depth = 0
    for k in range(j, len(lines)):
        code = re.sub(r'"[^"]*"', "", re.sub(r"//.*", "", lines[k]))
        depth += code.count("{") - code.count("}")
        if depth == 0:
            return k
    raise ValueError(f"unclosed block at line {start + 1}")


def sync(path):
    text = open(path, encoding="utf-8", newline="").read()
    nl = "\r\n" if "\r\n" in text else "\n"
    lines = text.split(nl)
    out, i, copied = [], 0, []
    while i < len(lines):
        m = NAME_LINE.match(lines[i])
        name = m.group(3) if m else ""
        is_copy = name.lower().endswith(SUFFIX.lower()) and name[: -len(SUFFIX)].lower() in LOWER
        end = block_end(lines, i) if name.lower() in LOWER or is_copy else None
        if end is None:  # not one of our fonts (or e.g. "Scheme"/"Fonts"): keep the line, look inside
            out.append(lines[i])
            i += 1
            continue
        block = lines[i:end + 1]
        if is_copy:
            i = end + 1  # an old copy: dropped, rewritten after its source
            continue
        out.extend(block)
        if True:
            indent, q1, q2 = m.group(1), m.group(2), m.group(4)
            out.append(f"{indent}{q1}{name}{SUFFIX}{q2}    // copy of {name} for shadow labels, made by tools/shadow_fonts.py")
            out.extend(block[1:])
            copied.append(name)
        i = end + 1
    new = nl.join(out)
    if new != text:
        open(path, "w", encoding="utf-8", newline="").write(new)
    return copied


def write_blur():
    write_blur_file(BLUR_FILE, BLUR, [
        "// Shadow Style: Blur, the default. clientscheme.res #bases this right below cfg/jumphud/jh_shadow_style.txt.",
        "// Adds blur to the shadow fonts on top of whichever main font is picked. Made by tools/shadow_fonts.py."])
    write_blur_file(OFFSET_FILE, "0", [
        "// Shadow Style: Offset. jh_shadow_style_offset #bases this into cfg/jumphud/jh_shadow_style.txt (clientscheme.res),",
        "// above the default blur.res, so the shadow fonts are sharp again. Made by tools/shadow_fonts.py."])


def write_blur_file(path, blur, comment):
    body = [
        *comment,
        '"Scheme"',
        "{",
        '    "Fonts"',
        "    {",
    ]
    for f in FONTS:
        body += [f'        "{f}{SUFFIX}"', "        {", '            "1"', "            {",
                 f'                "blur"              "{blur}"', "            }", "        }"]
    body += ["    }", "}", ""]
    open(path, "w", encoding="utf-8", newline="").write("\n".join(body))


def main():
    seen = {}
    for path in SCHEME_FILES:
        for name in sync(path):
            seen.setdefault(name.lower(), []).append(path)
    missing = [f for f in FONTS if f.lower() not in seen]
    write_blur()
    for path in SCHEME_FILES:
        n = sum(path in v for v in seen.values())
        print(f"{n:3} shadow fonts  {path}")
    if missing:
        sys.exit(f"not defined in any scheme file: {', '.join(missing)}")


if __name__ == "__main__":
    main()
