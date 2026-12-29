"""Builds the demo playback windows (demoui, demoui2): resource/demouipanel*.res and their per-height offsets.

The engine lays these windows out in screen pixels, but draws their SourceScheme border lines height/480 px thick. So:
- The buttons turn their border off and get their 1 px look from plain panels behind them (Edge, Bevel, Shadow).
- jh_resolution_<height> logs a #base for the height's offsets (resource/ui/custom/demoui/), which move the content below
  FrameBorder's header lines. HeaderFill fills the strip above it with the rim's colour.
- The windows are taller, as the bottom border covered the bottom row of buttons.

The stock layouts are read from hl2/hl2_misc_dir.vpk.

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
    thick = math.ceil(HEIGHTS[name] / 480)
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
    # the header's strip under the caption fill, shown by the Display > Resolution offsets
    wide = int(get(frame, "wide"))
    out.insert(out.index(next(b for b in out if b[0] == frame_name)) + 1,
               ("HeaderFill", decor("HeaderFill", 5, CAPTION, wide - 10, 1, -3, "SS_Rim")[1]))
    put(out[1][1], "visible", 0)

    base = f"{out_name}_base.res"
    write(HUD / f"resource/{base}", [
        f"The stock layout with 1 px buttons and room for the bottom border. Made by tools/build_demo_ui.py.",
        f"#base'd by resource/{out_name}.res, after the Display > Resolution offsets."], f"Resource\\{stock_name}.res", out)
    (HUD / f"resource/{out_name}.res").write_text(
        f"// {stock_name}.res: the engine's demo playback window ({tag}). Made by tools/build_demo_ui.py.\n"
        f"// Display > Resolution: moves the content under the header lines (empty: the stock layout)\n"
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
