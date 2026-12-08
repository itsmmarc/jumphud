"""Make the blurred speedo digit textures the Blur shadow style draws under the speedos and the map time.

The digit textures (materials/vgui/logos/jh/s/fonts/<font>.vtf) come from the speedo digit generator, which has no blur.
This reads each one and writes a copy to logos/jh/s/fonts_blur/<font>.vtf: the glyphs moved by the shadow's 1-unit offset,
then their alpha blurred like a "blur" "2" font. It also writes materials/speedo/fonts_blur/<font>.vmt, which points at it
(a copy of fonts/<font>.vmt).

The copies keep the originals' layout (256 x 64, 111 frames, DXT5, the same header and flags), so the digit maths
($width, $translate, $frame) works on them unchanged.

Why the offset is in the texture: each shadow panel is clipped to its slot (slot_N_container, or Time for the map time),
which is exactly the size of the digit frame. Moved 1 unit like the offset shadow, the texture's own edge would cut the
blur inside the slot. With the offset in the texture, the Blur style puts Shadows_Container at 0 0
(resource/ui/custom/shadow/speedo_blur.res), so the texture's edges are the slot's and the blur is only cut where the slot
cuts it. The offset is 1 unit at Medium size (and the map time); it scales with Small and Large like the digits.

How strong: the label shadows' fonts get "blur" "2" (resource/ui/custom/shadow/blur.res). TF2 scales a proportional
font's blur with the screen like its tall, so that's 2 units, and the font blur (vgui_surfacelib, as reimplemented in
FWGS mainui_cpp CBaseFont::ApplyBlur) is a Gaussian of sigma blur / 2 = 1 unit, sampled from -blur to just under +blur,
with weights that add up to a little under 1. The digits draw 256 texels across 72 units, so in texels that's
resolution-independent: sigma 3.56, cut off at 7.

Run from anywhere after the digit generator replaces a font texture, or to retune:
    python tools/speedo_shadow_blur.py
Needs Pillow (DXT5 read and write) and numpy.
"""
import io
import struct
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "materials/vgui/logos/jh/s/fonts"
DST = ROOT / "materials/vgui/logos/jh/s/fonts_blur"
VMT_SRC = ROOT / "materials/speedo/fonts"
VMT_DST = ROOT / "materials/speedo/fonts_blur"

TEXELS_PER_UNIT = 256 / 72   # the digits draw a 256-texel frame 72 units wide (Medium speedos, the map time)
BLUR_UNITS = 2               # the label fonts' "blur"
OFFSET_UNITS = 1             # the offset shadow's xpos / ypos, now in the texture
SIGMA = BLUR_UNITS / 2 * TEXELS_PER_UNIT    # 3.56 texels
RADIUS = round(BLUR_UNITS * TEXELS_PER_UNIT)  # 7 texels each side


def font_blur_gain():
    """How much of the light vgui's blur keeps per axis: its 1-D weights (sampled per pixel, from -blur to blur - 1, with its
    2.7 and 3.14) don't add up to exactly 1. Worked out at 1440p, where blur 2 is 6 px."""
    blur_px = BLUR_UNITS * 3
    sigma2 = (blur_px / 2) ** 2
    return sum((1 / (2 * 3.14 * sigma2) ** 0.5) * 2.7 ** (-(v * v) / (2 * sigma2)) for v in range(-blur_px, blur_px))


DXT5 = 15


def dds_header(w, h):
    """A DDS header for one DXT5 image with no mips: Pillow reads the VTF's frame data through it."""
    pixel_format = struct.pack("<II4s5I", 32, 0x4, b"DXT5", 0, 0, 0, 0, 0)
    return (struct.pack("<4s7I44s", b"DDS ", 124, 0x81007, h, w, w * h, 0, 1, b"\0" * 44)
            + pixel_format + struct.pack("<5I", 0x1000, 0, 0, 0, 0))


def kernel():
    x = np.arange(-RADIUS, RADIUS + 1)
    k = np.exp(-(x * x) / (2 * SIGMA * SIGMA))
    return k / k.sum() * font_blur_gain()


def shift(alpha, d):
    """Move a 2-D alpha array d texels right and down (d may be fractional: linear between the two whole shifts), with
    transparent texels coming in from the top and left."""
    def whole(a, n):
        out = np.zeros_like(a)
        out[n:, n:] = a[:a.shape[0] - n, :a.shape[1] - n]
        return out
    n, f = int(d), d - int(d)
    a = alpha.astype(np.float64)
    return (1 - f) * whole(a, n) + f * whole(a, n + 1)


def blur(alpha):
    """Separable Gaussian blur of a 2-D alpha array, with zeros (transparent) outside it, like the clamped edges."""
    k = kernel()
    a = np.pad(alpha.astype(np.float64), RADIUS)
    a = sum(k[i] * a[:, i:i + a.shape[1] - 2 * RADIUS] for i in range(len(k)))
    a = sum(k[i] * a[i:i + a.shape[0] - 2 * RADIUS, :] for i in range(len(k)))
    return np.clip(np.rint(a), 0, 255).astype(np.uint8)


def convert(src, dst):
    data = bytearray(src.read_bytes())
    w, h = struct.unpack_from("<HH", data, 16)
    frames = struct.unpack_from("<H", data, 24)[0]
    fmt, mips = struct.unpack_from("<IB", data, 52)
    assert fmt == DXT5 and mips == 1, f"{src.name}: expected DXT5 with no mips, got format {fmt}, {mips} mips"
    size = w * h                       # DXT5: one byte per pixel
    start = len(data) - frames * size  # the frames are the last thing in the file (no mips, the low-res image comes first)
    for i in range(frames):
        at = start + i * size
        im = Image.open(io.BytesIO(dds_header(w, h) + bytes(data[at:at + size]))).convert("RGBA")
        alpha = blur(shift(np.array(im)[:, :, 3], OFFSET_UNITS * TEXELS_PER_UNIT))
        out = np.full((h, w, 4), 255, np.uint8)   # white, like the originals: drawcolor tints it
        out[:, :, 3] = alpha
        buf = io.BytesIO()
        Image.fromarray(out, "RGBA").save(buf, "DDS", pixel_format="DXT5")
        block = buf.getvalue()[128:]
        assert len(block) == size, (src.name, i, len(block))
        data[at:at + size] = block
    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_bytes(bytes(data))


def main():
    VMT_DST.mkdir(parents=True, exist_ok=True)
    for src in sorted(SRC.glob("*.vtf")):
        convert(src, DST / src.name)
        vmt = VMT_SRC / (src.stem + ".vmt")
        if vmt.exists():
            text = vmt.read_text(encoding="utf-8")
            assert "jh/s/fonts/" in text, vmt
            (VMT_DST / vmt.name).write_text(text.replace("jh/s/fonts/", "jh/s/fonts_blur/"), encoding="utf-8")
        print(src.name)
    print(f"offset {OFFSET_UNITS * TEXELS_PER_UNIT:.2f}, sigma {SIGMA:.2f}, radius {RADIUS} texels, gain {font_blur_gain():.3f} per axis")


if __name__ == "__main__":
    main()
