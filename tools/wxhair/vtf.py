"""Just enough VTF reading and writing for 64 x 64 DXT5 crosshair sheets."""
import struct

DXT1, DXT5 = 13, 15


def _rgb565(c):
    return ((c >> 11) & 31) * 255 // 31, ((c >> 5) & 63) * 255 // 63, (c & 31) * 255 // 31


def _decode_color(block, out, x0, y0, w, alphas=None):
    c0, c1, bits = struct.unpack("<HHI", block)
    p0, p1 = _rgb565(c0), _rgb565(c1)
    if c0 > c1 or alphas is not None:
        pal = [p0, p1, tuple((2 * a + b) // 3 for a, b in zip(p0, p1)), tuple((a + 2 * b) // 3 for a, b in zip(p0, p1))]
    else:
        pal = [p0, p1, tuple((a + b) // 2 for a, b in zip(p0, p1)), (0, 0, 0)]
    for i in range(16):
        idx = (bits >> (2 * i)) & 3
        a = alphas[i] if alphas is not None else (0 if (c0 <= c1 and idx == 3) else 255)
        out[(y0 + i // 4) * w + x0 + i % 4] = (*pal[idx], a)


def _decode_alpha(block):
    a0, a1 = block[0], block[1]
    bits = int.from_bytes(block[2:8], "little")
    if a0 > a1:
        pal = [a0, a1] + [((6 - i) * a0 + (i + 1) * a1) // 7 for i in range(6)]
    else:
        pal = [a0, a1] + [((4 - i) * a0 + (i + 1) * a1) // 5 for i in range(4)] + [0, 255]
    return [pal[(bits >> (3 * i)) & 7] for i in range(16)]


def read_first_frame(path):
    """Returns (width, height, RGBA pixels) of frame 0 at full size."""
    data = open(path, "rb").read()
    v_minor = struct.unpack_from("<I", data, 8)[0]
    header = struct.unpack_from("<I", data, 12)[0]
    w, h = struct.unpack_from("<HH", data, 16)
    frames = struct.unpack_from("<H", data, 24)[0]
    fmt = struct.unpack_from("<i", data, 52)[0]
    mips = data[56]
    low_fmt = struct.unpack_from("<i", data, 57)[0]
    low_w, low_h = data[61], data[62]
    if v_minor >= 3:
        count = struct.unpack_from("<I", data, 68)[0]
        start = None
        for i in range(count):
            tag = data[80 + i * 8:83 + i * 8]
            if tag == b"\x30\x00\x00":
                start = struct.unpack_from("<I", data, 84 + i * 8)[0]
    else:
        low = 0 if low_fmt == -1 else max(1, (low_w + 3) // 4) * max(1, (low_h + 3) // 4) * 8
        start = header + low
    block = 16 if fmt == DXT5 else 8

    def size(m):
        mw, mh = max(1, w >> m), max(1, h >> m)
        return max(1, (mw + 3) // 4) * max(1, (mh + 3) // 4) * block

    offset = start + sum(size(m) * frames for m in range(1, mips))
    raw = data[offset:offset + size(0)]
    px = [None] * (w * h)
    bw = (w + 3) // 4
    for b in range((len(raw)) // block):
        x0, y0 = (b % bw) * 4, (b // bw) * 4
        chunk = raw[b * block:(b + 1) * block]
        if fmt == DXT5:
            _decode_color(chunk[8:], px, x0, y0, w, _decode_alpha(chunk[:8]))
        else:
            _decode_color(chunk, px, x0, y0, w)
    return w, h, px


def _encode_alpha(alphas):
    a0, a1 = max(alphas), min(alphas)
    if a0 == a1:
        return bytes([a0, a1]) + bytes(6)
    pal = [a0, a1] + [((6 - i) * a0 + (i + 1) * a1) // 7 for i in range(6)]
    bits = 0
    for i, a in enumerate(alphas):
        idx = min(range(8), key=lambda j: abs(pal[j] - a))
        bits |= idx << (3 * i)
    return bytes([a0, a1]) + bits.to_bytes(6, "little")


def _to565(c):
    r, g, b = c
    return ((r * 31 + 127) // 255) << 11 | ((g * 63 + 127) // 255) << 5 | ((b * 31 + 127) // 255)


def _encode_color(colors):
    lo = tuple(min(c[i] for c in colors) for i in range(3))
    hi = tuple(max(c[i] for c in colors) for i in range(3))
    c0, c1 = _to565(hi), _to565(lo)
    if c0 < c1:
        c0, c1 = c1, c0
    p0, p1 = _rgb565(c0), _rgb565(c1)
    pal = [p0, p1, tuple((2 * a + b) // 3 for a, b in zip(p0, p1)), tuple((a + 2 * b) // 3 for a, b in zip(p0, p1))]
    bits = 0
    if c0 != c1:
        for i, c in enumerate(colors):
            idx = min(range(4), key=lambda j: sum((pal[j][k] - c[k]) ** 2 for k in range(3)))
            bits |= idx << (2 * i)
    return struct.pack("<HHI", c0, c1, bits)


def encode_dxt5(px, w, h):
    out = bytearray()
    for by in range(0, h, 4):
        for bx in range(0, w, 4):
            blk = [px[(by + i // 4) * w + bx + i % 4] for i in range(16)]
            out += _encode_alpha([p[3] for p in blk])
            out += _encode_color([p[:3] for p in blk])
    return bytes(out)


def write_sheet(path, frames, w=64, h=64, flags=0x230C):
    """Writes a one-mip DXT5 VTF 7.2 with several frames.

    0x230C = clamp S and T, no mipmaps, no LOD, eight-bit alpha.
    """
    header = bytearray(80)
    struct.pack_into("<4sIII", header, 0, b"VTF\0", 7, 2, 80)
    struct.pack_into("<HHIHH", header, 16, w, h, flags, len(frames), 0)
    struct.pack_into("<fff", header, 32, 1.0, 1.0, 1.0)
    struct.pack_into("<f", header, 48, 1.0)
    struct.pack_into("<i", header, 52, DXT5)
    header[56] = 1                                  # one mip level
    struct.pack_into("<i", header, 57, -1)          # no low-res thumbnail
    header[61] = header[62] = 0
    struct.pack_into("<H", header, 63, 1)           # depth
    with open(path, "wb") as f:
        f.write(header)
        for px in frames:
            f.write(encode_dxt5(px, w, h))
