# Writes VTF textures (version 7.2, one mip level) and their VMTs.
# Used by the other tools in this folder; it has no command line of its own.
#
# Formats (checked by encoding every menu texture as DXT and comparing, 2026-12-06): the menu's dark gradients band and
# shift hue in DXT1's 5-6-5 colours, and its rounded-corner masks and thin lines go blocky, so they're uncompressed:
# BGR888 when opaque (exact, a quarter smaller), BGRA8888 with alpha. Photos (the tiles' previews) look the same in
# DXT1, at an eighth of the size, so texture(compress=True) uses it for them.
import io
import struct
from pathlib import Path

HUD = Path(__file__).resolve().parent.parent
MATERIALS = HUD / "materials" / "vgui"

# VTF flags (public/vtf/vtf.h)
CLAMPS, CLAMPT, NOMIP, NOLOD, EIGHTBITALPHA = 0x4, 0x8, 0x100, 0x200, 0x2000
BGR888, BGRA8888, DXT1 = 3, 12, 13
NO_FORMAT = 0xFFFFFFFF  # no low-res thumbnail


def write_vtf(path, width, height, pixels, tile=False, compress=False):
    """pixels: a list of rows, top to bottom, each a list of (r, g, b, a) tuples. compress: DXT1 (only for opaque photos)."""
    # a header size that doesn't match the pixels draws as a garbled image, with no error
    assert len(pixels) == height and all(len(row) == width for row in pixels), f"{path}: pixels aren't {width} x {height}"
    opaque = all(px[3] == 255 for row in pixels for px in row)
    assert opaque or not compress, f"{path}: DXT1 is only used for opaque images"
    fmt = DXT1 if compress else BGR888 if opaque else BGRA8888
    flags = NOMIP | NOLOD | (0 if opaque else EIGHTBITALPHA) | (0 if tile else CLAMPS | CLAMPT)
    header = struct.pack(
        "<4s2IIHHIHH4x3f4xfIBIBBH",
        b"VTF\0", 7, 2, 80, width, height, flags, 1, 0,
        0.5, 0.5, 0.5,  # reflectivity
        1.0,            # bump scale
        fmt, 1, NO_FORMAT, 0, 0, 1,
    )
    header = header.ljust(80, b"\0")
    data = bytearray()
    if fmt == DXT1:
        from PIL import Image
        im = Image.new("RGBA", (width, height))
        im.putdata([px for row in pixels for px in row])
        buf = io.BytesIO()
        im.save(buf, "DDS", pixel_format="DXT1")
        data = buf.getvalue()[128:]          # after the DDS header: the same 4 x 4 blocks, in the same order, as a VTF
        assert len(data) == width * height // 2, (path, len(data))
    elif fmt == BGR888:
        for row in pixels:
            for r, g, b, a in row:
                data += bytes((b, g, r))
    else:
        for row in pixels:
            for r, g, b, a in row:
                data += bytes((b, g, r, a))
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    Path(path).write_bytes(header + bytes(data))


def write_vmt(path, texture, comment):
    """texture: the path under materials/, without the extension."""
    Path(path).write_text(
        f"// {comment}\n"
        '"UnlitGeneric"\n'
        "{\n"
        f'\t"$basetexture" "{texture}"\n'
        '\t"$vertexcolor" 1\n'
        '\t"$vertexalpha" 1\n'
        '\t"$no_fullbright" 1\n'
        '\t"$ignorez" 1\n'
        '\t"$translucent" 1\n'
        "}\n",
        encoding="utf-8",
    )


def texture(name, width, height, pixels, comment, folder="logos/jh/settings", tile=False, compress=False):
    """Writes materials/vgui/<folder>/<name>.vtf and .vmt. compress: DXT1, for opaque photos."""
    base = MATERIALS / folder / name
    write_vtf(base.with_suffix(".vtf"), width, height, pixels, tile, compress)
    write_vmt(base.with_suffix(".vmt"), f"vgui/{folder}/{name}", comment)


def hex_rgba(color, alpha=255):
    color = color.lstrip("#")
    return (int(color[0:2], 16), int(color[2:4], 16), int(color[4:6], 16), alpha)


def lerp(a, b, t):
    return tuple(round(x + (y - x) * t) for x, y in zip(a, b))
