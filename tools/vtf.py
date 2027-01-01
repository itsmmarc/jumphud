# Writes VTF textures (version 7.2, one mip level) and their VMTs.
# Used by the other tools in this folder; it has no command line of its own.
#
# The menu's gradients, corner masks and thin lines go blocky in DXT1, so they're uncompressed. Photos use texture(compress=True).
# DXT1 is encoded by ImageMagick, as Pillow's encoder is blocky in gradients.
import io
import struct
import subprocess
from pathlib import Path

HUD = Path(__file__).resolve().parent.parent
MATERIALS = HUD / "materials" / "vgui"

# VTF flags (public/vtf/vtf.h)
CLAMPS, CLAMPT, NOMIP, NOLOD, EIGHTBITALPHA = 0x4, 0x8, 0x100, 0x200, 0x2000
BGR888, BGRA8888, DXT1 = 3, 12, 13
NO_FORMAT = 0xFFFFFFFF  # no low-res thumbnail


def dxt1(im):
    """A PIL image as DXT1 blocks, one mip level, in VTF order (the same 4 x 4 blocks, in the same order, as a DDS)."""
    w, h = im.size
    assert w % 4 == 0 and h % 4 == 0, f"{w} x {h} isn't whole 4 x 4 blocks"
    png = io.BytesIO()
    im.convert("RGB").save(png, "PNG", compress_level=1)
    dds = subprocess.run(["magick", "png:-", "-define", "dds:compression=dxt1", "-define", "dds:cluster-fit=true",
                          "-define", "dds:mipmaps=0", "dds:-"], input=png.getvalue(), capture_output=True, check=True).stdout
    data = dds[128:]   # after the DDS header
    assert len(data) == w * h // 2, f"magick wrote {len(data)} bytes of DXT1 for {w} x {h}"
    return data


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
        data = dxt1(im)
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


def write_vtf_photo(path, im, compress=False):
    """A PIL image (or a list of them, the frames of an animated VTF, $frame picks one) as an opaque VTF, one mip
    level: write_vtf for big photos, without a pixel list. Uncompressed unless compress, then DXT1."""
    frames = [f.convert("RGB") for f in (im if isinstance(im, list) else [im])]
    w, h = frames[0].size
    assert all(f.size == (w, h) for f in frames), f"{path}: frames differ in size"
    fmt = DXT1 if compress else BGR888
    header = struct.pack(
        "<4s2IIHHIHH4x3f4xfIBIBBH",
        b"VTF\0", 7, 2, 80, w, h, NOMIP | NOLOD | CLAMPS | CLAMPT, len(frames), 0,
        0.5, 0.5, 0.5, 1.0, fmt, 1, NO_FORMAT, 0, 0, 1,
    ).ljust(80, b"\0")
    data = b""
    for im in frames:   # one mip level, so the frames simply follow each other
        if compress:
            data += dxt1(im)
        else:
            data += im.tobytes("raw", "BGR")
    assert len(data) == len(frames) * w * h * (3 if not compress else 1) // (1 if not compress else 2), (path, len(data))
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    Path(path).write_bytes(header + data)


def write_vmt(path, texture, comment, flip=False, additive=False, alpha=None):
    """texture: the path under materials/, without the extension. flip: mirrored left to right. additive: black is see-through.
    alpha: how strong the whole image is, 0 to 1."""
    Path(path).write_text(
        f"// {comment}\n"
        '"UnlitGeneric"\n'
        "{\n"
        f'\t"$basetexture" "{texture}"\n'
        '\t"$vertexcolor" 1\n'
        '\t"$vertexalpha" 1\n'
        + (f'\t"$alpha" {alpha}\n' if alpha is not None else "") +
        '\t"$no_fullbright" 1\n'
        '\t"$ignorez" 1\n'
        + ('\t"$additive" 1\n' if additive else '\t"$translucent" 1\n')
        + ('\t"$basetexturetransform" "center .5 .5 scale -1 1 rotate 0 translate 0 0"\n' if flip else "") +
        "}\n",
        encoding="utf-8",
    )


def texture(name, width, height, pixels, comment, folder="logos/jh/settings", tile=False, compress=False,
            additive=False, alpha=None):
    """Writes materials/vgui/<folder>/<name>.vtf and .vmt. compress: DXT1, for opaque photos."""
    base = MATERIALS / folder / name
    write_vtf(base.with_suffix(".vtf"), width, height, pixels, tile, compress)
    write_vmt(base.with_suffix(".vmt"), f"vgui/{folder}/{name}", comment, additive=additive, alpha=alpha)


def flipped(name, source, comment, folder):
    """A material that shows another one's texture mirrored, so it needs no .vtf of its own."""
    write_vmt(MATERIALS / folder / f"{name}.vmt", f"vgui/{folder}/{source}", comment, flip=True)


def hex_rgba(color, alpha=255):
    color = color.lstrip("#")
    return (int(color[0:2], 16), int(color[2:4], 16), int(color[4:6], 16), alpha)


def lerp(a, b, t):
    return tuple(round(x + (y - x) * t) for x, y in zip(a, b))
