# Draws a rough picture of a generated menu .res, to check layout before testing in-game. Fills, images (as their average
# colour), borders (as outlines) and label text with a stand-in font. Hidden panels aren't drawn, unless --show names them.
# Usage, from the HUD root: python tools/preview_res.py resource/ui/mainmenu_settings_test.res out.png [--show Pop_Color ...]
#   --scale 2 draws 2 pixels per unit.
import re, struct, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HUD = Path(__file__).resolve().parent.parent


def parse(text):
    tokens = re.findall(r'"[^"]*"|\{|\}|\[[^\]]*\]', re.sub(r"//[^\n]*", "", text))
    pos = 0

    def block():
        nonlocal pos
        keys, children = {}, []
        while tokens[pos] != "}":
            k = tokens[pos].strip('"'); pos += 1
            if tokens[pos] == "{":
                pos += 1; children.append((k,) + block()); pos += 1
            else:
                v = tokens[pos].strip('"'); pos += 1
                cond = None
                if pos < len(tokens) and tokens[pos].startswith("["):
                    cond = tokens[pos]; pos += 1
                if cond and "!" in cond: continue  # draw as on Windows: skip [!$X]... keep [$WINDOWS]-like
                if cond and "LINUX" in cond: continue
                keys.setdefault(k.lower(), v)
        return keys, children

    pos = 2  # after the root name and its brace
    return block()


def scheme_colors():
    colors = {}
    for f in ["colors_scheme.res"]:
        for k, v in re.findall(r'"([^"]+)"\s+"(\d+ \d+ \d+ \d+)"', (HUD / "resource/scheme" / f).read_text(errors="replace")):
            colors[k.lower()] = tuple(int(x) for x in v.split())
    colors["blank"] = (0, 0, 0, 0)
    return colors


def vtf_average(img):
    p = HUD / "materials/vgui" / (img + ".vtf")
    try:
        d = p.read_bytes(); w, h = struct.unpack("<HH", d[16:20]); fmt = struct.unpack("<I", d[52:56])[0]
        hs = struct.unpack("<I", d[12:16])[0]
        if fmt != 12: return (90, 90, 90, 255)
        im = Image.frombytes("RGBA", (w, h), d[hs:hs + w * h * 4], "raw", "BGRA")
        return im
    except Exception:
        return (90, 90, 90, 255)


def num(v, parent):
    v = str(v)
    if v.startswith("f"): return parent - int(v[1:] or 0)
    if v.startswith("c"): return parent // 2 + int(v[1:] or 0)
    try: return int(float(v))
    except ValueError: return 0


def main():
    src, out = sys.argv[1], sys.argv[2]
    show = set(sys.argv[sys.argv.index("--show") + 1:]) if "--show" in sys.argv else set()
    scale = 2
    keys, children = parse(Path(src).read_text())
    colors = scheme_colors()
    canvas = Image.new("RGBA", (854 * scale, 480 * scale), (60, 70, 80, 255))
    draw = ImageDraw.Draw(canvas)
    try: font = ImageFont.truetype(str(HUD / "resource/scheme/fonts/IBMPlexSansCondensed-Medium.ttf"), 10 * scale)
    except OSError: font = ImageFont.load_default()

    def col(name):
        return colors.get(str(name).lower(), (255, 0, 255, 255))

    def walk(name, k, kids, ox, oy, pw, ph):
        vis = k.get("visible", "1")
        if name not in show and vis == "0" and name != "MainMenuOverride": return
        w, h = num(k.get("wide", 0), pw), num(k.get("tall", 0), ph)
        x, y = ox + num(k.get("xpos", 0), pw), oy + num(k.get("ypos", 0), ph)
        if k.get("pin_to_sibling"): x, y = pins.get(k["pin_to_sibling"], (x, y))
        pins[name] = (x, y)
        box = [x * scale, y * scale, (x + w) * scale - 1, (y + h) * scale - 1]
        ctl = k.get("controlname", "")
        if k.get("paintbackground") == "1" and k.get("bgcolor_override"):
            c = col(k["bgcolor_override"]); 
            if c[3]: draw.rectangle(box, fill=c)
        if ctl == "ImagePanel" and k.get("image"):
            im = vtf_average(k["image"])
            if isinstance(im, Image.Image) and w > 0 and h > 0:
                canvas.alpha_composite(im.resize((w * scale, h * scale)), (x * scale, y * scale))
            elif w > 0 and h > 0: draw.rectangle(box, fill=im)
        if k.get("paintborder") == "1" and k.get("border") and ctl != "CExImageButton":
            b = k["border"]
            c = {"toggle_button_edge": col("toggle_button_edge"), "toggle_button_bevel": None, "button_press": None,
                 "menu_tile_selected": (143, 195, 31, 255), "menu_tag": col("menu_control"), "menu_tag_solid": col("button_icon")}.get(b.lower(), None)
            if b.lower() == "toggle_button_bevel": draw.line([box[0], box[1] + 1, box[2], box[1] + 1], fill=col("toggle_button_bevel"))
            elif b.lower() == "button_press": draw.line([box[0], box[1], box[2], box[1]], fill=(0, 0, 0, 200), width=3)
            elif c: draw.rectangle(box, outline=c, width=(2 * scale if "selected" in b.lower() else 1))
        if ctl in ("CExLabel",) and k.get("labeltext"):
            text = k["labeltext"]
            fnt = k.get("font", "")
            if fnt in ("Marlett", "Menu_Arrow", "Menu_Check"): text = {"r": "x", "6": "v", "a": "v"}.get(text, text)
            fc = col(k.get("fgcolor", "white"))
            tw = draw.textlength(text, font=font)
            align = k.get("textalignment", "west")
            inset = int(k.get("textinsetx", 0))
            tx = x * scale + inset * scale if "west" in align else (x + w) * scale - tw if "east" in align else (x + w / 2) * scale - tw / 2
            ty = (y + h / 2) * scale - 6 * scale
            draw.text((tx, ty), text, fill=fc, font=font)
        for cname, ck, ckids in sorted(kids, key=lambda c: int(float(c[1].get("zpos", 0) or 0))):
            walk(cname, ck, ckids, x, y, w, h)

    pins = {}
    for name, k, kids in children:
        walk(name, k, kids, 0, 0, 854, 480)
    canvas.save(out)


if __name__ == "__main__":
    main()
