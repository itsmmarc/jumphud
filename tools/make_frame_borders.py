"""Writes FrameBorder's lines for each screen height (the Display > Resolution setting).

Sourcescheme windows are laid out in pixels: x1 up to 1080p, x(height / 1080) above it, truncated (Q below). Border lines are
1 px at every height and paint over the title, so the top of the border is drawn per height:

    row 0                 the edge
    row 1                 the rim's highlight
    rows 2 .. Q(5)-1      rim, down to the caption fill (FrameTitleBar.BgColor, the same colour)
    rows Q(5) .. Q(28)-1  blank: the caption fill shows, under the title
    rows Q(28) .. Q(33)-1 rim, under the caption
    row Q(33)             the rim's dark bottom line, then the well's shadow under it (inside the side rims)

The fill also starts Q(5) in from each side. Where that's past the 7 px side rims (2160p), they widen to meet it.

Each goes in resource/ui/custom/frameborder/<height>.res, which jh_resolution_<height> logs a #base line for
(cfg/jh/settings/tfsettings.cfg); heights up to 1080p share 1080.res. An empty log is resource/sourcescheme_base.res's plain top.

Usage, from the HUD root: python tools/make_frame_borders.py
"""
from pathlib import Path

HUD = Path(__file__).resolve().parent.parent
OUT = HUD / "resource/ui/custom/frameborder"
HEIGHTS = [1080, 1200, 1440, 2160]     # 1080 also stands for every height below it in the setting's list
RIM = 7                          # the side and bottom rims' width (edge included) in sourcescheme_base.res


def scale(height):
    return max(1.0, height / 1080)


def q(height, v):
    return int(v * scale(height))


def rim(height):
    """The side rims' width: at least as far in as the caption fill starts."""
    return max(RIM, q(height, 5))


def offset_scale(height):
    """Line offsets are scaled by a whole number, unlike the lines (1 px) and the caption. int(height / 1080) is a fit to what
    1440p and 2160p show, as the code isn't in the SDK."""
    return max(1, int(height / 1080))


def inner(height, px):
    """The offset for a line that should start px pixels in."""
    return px // offset_scale(height)


def line(i, color, a, b):
    return f'"{i}" {{ "color" "{color}" "offset" "{a} {b}" }}'


def top(height):
    r = rim(height)
    rows = [("SS_Edge", 0, 0), ("SS_Rim_Top", 1, 1)]
    rows += [("SS_Rim", 1, 1)] * (q(height, 5) - 2)
    rows += [("Blank", 0, 0)] * (q(height, 28) - q(height, 5))
    rows += [("SS_Rim", 1, 1)] * (q(height, 33) - q(height, 28))
    # one pixel past the side rims, or flush with them where offsets double (2160p)
    a = inner(height, r + 1)
    rows += [("SS_Rim_Bottom", a, a), ("SS_Well_Shadow", a, a)]
    return [line(i, *row) for i, row in enumerate(rows, 1)]


def sides(height):
    """Left, Right and Bottom as in sourcescheme_base.res, r lines wide."""
    r = rim(height)
    return {
        "Left": [line(1, "SS_Edge", 0, 0)] + [line(i, "SS_Rim", 1, 1) for i in range(2, r + 1)],
        "Right": [line(1, "SS_Edge", 0, 0)] + [line(i, "SS_Rim", 2, 1) for i in range(2, r + 1)],
        "Bottom": [line(1, "SS_Edge", 0, 0), line(2, "SS_Rim_Bottom", 1, 1)]
                  + [line(i, "SS_Rim", 1, 1) for i in range(3, r + 1)] + [line(r + 1, "SS_Rim_Top_Dim", inner(height, r), inner(height, r))],
    }


def block(height, indent):
    pad = " " * indent
    note = (f"// {height}p: caption fill on rows {q(height, 5)} to {q(height, 28) - 1}, "
            f"{q(height, 5)} px in from the sides")
    return [pad + note] + [pad + l for l in top(height)]


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for h in HEIGHTS:
        body = ['            "Top"', "            {", *block(h, 16), "            }"]
        if rim(h) != RIM:
            for side, rows in sides(h).items():
                body += [f'            "{side}"', "            {",
                         f"                // {rim(h)} px, to meet the caption fill"]
                body += ["                " + l for l in rows] + ["            }"]
        text = "\n".join([
            f"// Display > Resolution {h}p: FrameBorder's lines, made by tools/make_frame_borders.py.",
            "// #base'd by cfg/jumphud/jh_frameborder.txt, which resource/sourcescheme.res #bases.",
            f'"{h}.res"',
            "{",
            '    "Borders"',
            "    {",
            '        "FrameBorder"',
            "        {",
            *body,
            "        }",
            "    }",
            "}",
            "",
        ])
        (OUT / f"{h}.res").write_bytes(text.replace("\n", "\r\n").encode("utf-8"))
        print("wrote", (OUT / f"{h}.res").relative_to(HUD))


if __name__ == "__main__":
    main()
