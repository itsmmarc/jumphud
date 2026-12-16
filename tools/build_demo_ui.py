"""Builds the demo playback windows (demoui, demoui2): resource/demouipanel*.res and their per-height offsets.

The engine makes these windows (engine.dll: CDemoUIPanel, CDemoUIPanel2) and lays them out from
resource/DemoUIPanel.res and DemoUIPanel2.res, in screen pixels that never scale. Their SourceScheme is a copy whose line
borders scale with the screen like clientscheme's (measured 2026-12-16 at 1440p): every line is height/480 px thick
(3 at 1440p) and each one paints over the one before, one row further in. The Options dialog's copy draws them 1 px. So in
these windows:

- Buttons showed a 3 px highlight and shadow. ButtonBorder can't be fixed for both copies (a later line only paints its
  own colour, never the button's, which turns green on hover), so the buttons here turn their border off (paintborder 0)
  and get the Options dialog's 1 px look from plain panels behind them: Edge (the outline), Bevel and Shadow (the rows
  inside it), with the button 1 px in and 2 px down, so its background fills only the middle.
- FrameBorder's lines are thicker too, and Frame draws the caption fill unscaled here (rows 5 to 27 at 1440p). The
  Display > Resolution header lines (resource/ui/custom/frameborder/) sit lower, under the scaled caption of other
  windows, so they cut through the content. jh_resolution_<height> logs a #base for the height's offsets
  (resource/ui/custom/demoui/<height>.res and demoui2_<height>.res), which move the content below them and make the
  window that much taller. HeaderFill (hidden in the stock layout) fills the strip between the caption fill and the header's
  rim lines with the rim's colour, so it reads as one header like in other windows: children paint before the frame's
  border, so the lines still draw over it. Empty (None) is the stock layout, under the plain top.
- The bottom border is 8 lines, 7 + height/480 px deep, which covered the bottom row of buttons: the windows are taller.

The stock layouts are read from hl2/hl2_misc_dir.vpk. Positions are the stock ones except for the above.

Usage, from the HUD root: python tools/build_demo_ui.py
"""
import math
import re
import struct
from pathlib import Path

HUD = Path(__file__).resolve().parent.parent
GAME = HUD.parent.parent.parent              # Team Fortress 2/
HEADERS = HUD / "resource/ui/custom/frameborder"
HEIGHTS = {1080: 1080, 1200: 1200, 1440: 1440, 2160: 2160}   # header file -> the tallest screen it's used at
CAPTION = 28            # the caption fill's end (Frame::PaintBackground, unscaled in these windows): where the stock layout starts
GAP = 4                 # stock: the first row is 4 px under the caption
BOTTOM_LINES = 8        # FrameBorder's Bottom lines (sourcescheme_base.res)
BUTTONS = ("Button", "ToggleButton")


# --------------------------------------------------------------------------- the stock files
def vpk_read(dir_vpk, want):
    """One file from a VPK (v1 or v2 directory)."""
    d = dir_vpk.read_bytes()
    _, ver, tree = struct.unpack_from("<III", d, 0)
    pos = 12 if ver == 1 else 28
    data_start = pos + tree

    def string():
        nonlocal pos
        end = d.index(b"\0", pos)
        s = d[pos:end].decode("latin1")
        pos = end + 1
        return s

    while ext := string():
        while path := string():
            while name := string():
                _, pre, arc, off, ln, _ = struct.unpack_from("<IHHIIH", d, pos)
                pos += 18
                preload = d[pos:pos + pre]
                pos += pre
                if f"{path}/{name}.{ext}".lower() == want.lower():
                    if arc == 0x7FFF:
                        return preload + d[data_start + off:data_start + off + ln]
                    with open(str(dir_vpk)[:-8] + f"_{arc:03d}.vpk", "rb") as f:
                        f.seek(off)
                        return preload + f.read(ln)
    raise FileNotFoundError(want)


def parse(text):
    """A flat .res: [(block name, [(key, value), ...]), ...], in order."""
    blocks = []
    body = text[text.index("{") + 1:text.rindex("}")]
    for name, inner in re.findall(r'"([^"]+)"\s*\{(.*?)\}', body, re.S):
        blocks.append((name, re.findall(r'"([^"]+)"\s*"([^"]*)"', inner)))
    return blocks


def get(kv, key, default=None):
    return next((v for k, v in kv if k.lower() == key.lower()), default)


def put(kv, key, value):
    """Sets key, keeping its place (or appending it)."""
    for i, (k, _) in enumerate(kv):
        if k.lower() == key.lower():
            kv[i] = (k, str(value))
            return
    kv.append((key, str(value)))


# --------------------------------------------------------------------------- the header lines
def header_bottom(name):
    """The first row under a header file's lines in these windows: the last line's row plus its thickness."""
    text = (HEADERS / f"{name}.res").read_text(encoding="utf-8")
    top = re.search(r'"Top"\s*\{(.*?)\n\s*\}', text, re.S).group(1)
    last = max(int(i) for i, c in re.findall(r'"(\d+)"\s*\{\s*"color"\s*"(\w+)"', top) if c != "Blank")
    thick = math.ceil(HEIGHTS[name] / 480)      # rounded up: 2160p's thickness wasn't measured
    return (last - 1) + thick


def rim_bottom_row(name):
    """The row of a header file's SS_Rim_Bottom line, the header's last row before the well's shadow."""
    text = (HEADERS / f"{name}.res").read_text(encoding="utf-8")
    top = re.search(r'"Top"\s*\{(.*?)\n\s*\}', text, re.S).group(1)
    return next(int(i) for i, c in re.findall(r'"(\d+)"\s*\{\s*"color"\s*"(\w+)"', top) if c == "SS_Rim_Bottom") - 1


def offsets():
    """Header file -> how far the content moves down."""
    return {name: max(0, header_bottom(name) + GAP - (CAPTION + GAP)) for name in HEIGHTS}


# --------------------------------------------------------------------------- writing
def block(name, kv, indent="\t"):
    w = max(len(k) for k, _ in kv) + 4
    lines = [f'{indent}"{name}"', f"{indent}{{"]
    lines += [f'{indent}\t{chr(34) + k + chr(34):<{w}}"{v}"' for k, v in kv]
    lines.append(f"{indent}}}")
    return "\n".join(lines)


def write(path, header, root, blocks):
    text = "\n".join(f"// {h}" if h else "//" for h in header) + f'\n"{root}"\n{{\n'
    text += "\n".join(block(n, kv) for n, kv in blocks) + "\n}\n"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")
    print("wrote", path.relative_to(HUD))


def decor(name, x, y, w, h, z, color):
    return (name, [("ControlName", "Panel"), ("fieldName", name), ("xpos", x), ("ypos", y), ("zpos", z), ("wide", w),
                   ("tall", h), ("visible", 1), ("enabled", 1), ("paintbackground", 1), ("bgcolor_override", color)])


def build(stock_name, out_name, frame_name, tag):
    blocks = parse(vpk_read(GAME / "hl2/hl2_misc_dir.vpk", f"resource/{stock_name}.res").decode("latin1"))
    out, moved = [], []          # moved: the blocks the header offsets move (their stock ypos)
    lowest = 0
    for name, kv in blocks:
        kv = list(kv)
        if name == frame_name:
            out.append((name, kv))
            continue
        x, y, w, h = (int(get(kv, k, 0)) for k in ("xpos", "ypos", "wide", "tall"))
        visible = get(kv, "visible", "1") != "0"
        if visible and w and h:
            lowest = max(lowest, y + h)
        if get(kv, "ControlName") in BUTTONS and visible and w > 2 and h > 4:
            # the Options dialog's ButtonBorder, 1 px: edge, bevel from 1 px in, the button, the shadow, edge
            put(kv, "paintborder", 0)
            put(kv, "xpos", x + 1), put(kv, "ypos", y + 2), put(kv, "wide", w - 2), put(kv, "tall", h - 4)
            parts = [decor(f"{name}_Edge", x, y, w, h, -2, "SS_Edge"),
                     decor(f"{name}_Bevel", x + 1, y + 1, w - 2, 1, -1, "SS_Bevel"),
                     decor(f"{name}_Shadow", x + 1, y + h - 2, w - 2, 1, -1, "SS_Key_Dark")]
            out.append((name, kv))
            out += parts
            if y >= CAPTION:
                moved += [(name, y + 2)] + [(n, int(get(p, "ypos"))) for n, p in parts]
        else:
            out.append((name, kv))
            if y >= CAPTION and w and h:
                moved.append((name, y))
    # the window: tall enough for the bottom border at 2160p (7 + 5 px) under the lowest row
    frame = next(kv for n, kv in out if n == frame_name)
    tall = lowest + GAP + (BOTTOM_LINES - 1) + math.ceil(max(HEIGHTS.values()) / 480)
    put(frame, "tall", tall)
    # the header's strip under the caption fill, shown by the Display > Resolution offsets; 5 px in, like the caption fill
    wide = int(get(frame, "wide"))
    out.insert(out.index(next(b for b in out if b[0] == frame_name)) + 1,
               ("HeaderFill", decor("HeaderFill", 5, CAPTION, wide - 10, 1, -3, "SS_Rim")[1]))
    put(out[1][1], "visible", 0)

    base = f"{out_name}_base.res"
    write(HUD / f"resource/{base}", [
        f"{stock_name}.res, the stock layout with 1 px buttons and room for the bottom border: made by tools/build_demo_ui.py.",
        f"#base'd by resource/{out_name}.res, after the Display > Resolution offsets."], f"Resource\\{stock_name}.res", out)
    (HUD / f"resource/{out_name}.res").write_text(
        f"// {stock_name}.res: the engine's demo playback window ({tag}). Made by tools/build_demo_ui.py.\n"
        f"// Display > Resolution: the content moved under the header lines (empty: None, the stock layout)\n"
        f'"#base"\t\t"../../../cfg/jumphud/jh_{tag}.txt"\n'
        f"// the layout\n"
        f'"#base"\t\t"{base}"\n', encoding="utf-8", newline="\n")
    print("wrote", f"resource/{out_name}.res")

    for height, dy in offsets().items():
        prefix = "" if tag == "demoui" else f"{tag}_"
        fill = rim_bottom_row(height) + 1 - CAPTION
        blocks_h = ([(frame_name, [("tall", tall + dy)]), ("HeaderFill", [("visible", 1), ("tall", fill)])]
                    + [(n, [("ypos", y + dy)]) for n, y in moved])
        write(HUD / f"resource/ui/custom/demoui/{prefix}{height}.res", [
            f"Display > Resolution {height}p: {tag}'s content {dy} px down, under the header lines. Made by tools/build_demo_ui.py.",
            f"#base'd by cfg/jumphud/jh_{tag}.txt, which resource/{out_name}.res #bases."], f"{prefix}{height}.res", blocks_h)


if __name__ == "__main__":
    print("offsets:", offsets())
    build("demouipanel", "demouipanel", "DemoUIPanel", "demoui")
    build("demouipanel2", "demouipanel2", "DemoUIPanel2", "demoui2")
