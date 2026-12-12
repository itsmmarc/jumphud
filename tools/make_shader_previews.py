"""Make the HUD Settings shader tiles from the mockup's shader-none.webp, so every tile shows the same frame.

Each function is a numpy port of a shader's source (the hud-screenspace-shaders pack the HUD's .vcs files come from,
plus tools/shadersrc/exposure/), run with the constants from materials/vgui/logos/jh/shaders/<name>.vmt.
shader-none.webp is upscaled to a 1080p screen, shaded there and scaled back down, so pixel-sized effects
(edges, dither, grain) have the weight they have in-game rather than at tile size.

    python tools/make_shader_previews.py [mockup repo]    (default D:/Files/_DEV/jumphud-svelte)

Writes src/lib/assets/previews/shader-<option>.webp in the mockup; then re-export and rebuild the menu.
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image

REPO = Path(sys.argv[1] if len(sys.argv) > 1 else "D:/Files/_DEV/jumphud-svelte")
PREV = REPO / "src/lib/assets/previews"
LUM = np.array([0.299, 0.587, 0.114], np.float32)     # common.hlsl LUM_WEIGHTS
F = np.float32

SCREEN = (1920, 1080)
none = Image.open(PREV / "shader-none.webp").convert("RGB")
SIZE = none.size
src = np.asarray(none.resize(SCREEN, Image.BICUBIC)).astype(F) / 255
H, W = src.shape[:2]
px, py = np.meshgrid(np.arange(W, dtype=F) + 0.5, np.arange(H, dtype=F) + 0.5)   # pixel centres
U, V = px / W, py / H                                                              # i.uv


def tex(x, y, img=src):
    """Bilinear tex2D at pixel coordinates (centres at +0.5), clamped at the edges."""
    x = np.clip(x - 0.5, 0, W - 1)
    y = np.clip(y - 0.5, 0, H - 1)
    x0, y0 = np.floor(x).astype(int), np.floor(y).astype(int)
    x1, y1 = np.minimum(x0 + 1, W - 1), np.minimum(y0 + 1, H - 1)
    fx, fy = (x - x0)[..., None], (y - y0)[..., None]
    top = img[y0, x0] * (1 - fx) + img[y0, x1] * fx
    bot = img[y1, x0] * (1 - fx) + img[y1, x1] * fx
    return top * (1 - fy) + bot * fy


def off(dx, dy, s=1.0):
    return tex(px + dx * s, py + dy * s)


def grid(s=1.0):
    return {(dx, dy): off(dx, dy, s) for dy in (-1, 0, 1) for dx in (-1, 0, 1)}


def sobel(g, f):
    tl, t, tr, l, r, bl, b, br = (f(g[k]) for k in
                                  ((-1, -1), (0, -1), (1, -1), (-1, 0), (1, 0), (-1, 1), (0, 1), (1, 1)))
    gx = -tl - 2 * l - bl + tr + 2 * r + br
    gy = -tl - 2 * t - tr + bl + 2 * b + br
    return gx, gy


def lum(c):
    return c @ LUM


def smoothstep(a, b, x):
    t = np.clip((x - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


def hash1(n):
    n = np.modf(n * F(0.1031))[0]
    n = n * (n + F(33.33))
    n = n * (n + n)
    return np.modf(n)[0]


def noise2d(x, y):
    p, q = np.floor(x), np.floor(y)
    fx, fy = x - p, y - q
    fx, fy = fx * fx * (3 - 2 * fx), fy * fy * (3 - 2 * fy)
    n = p + q * 157
    a = hash1(n) * (1 - fx) + hash1(n + 1) * fx
    b = hash1(n + 157) * (1 - fx) + hash1(n + 158) * fx
    return a * (1 - fy) + b * fy


# ---------------------------------------------------------------- shaders
def celshade(c0=(0.15, 128.0, 0.0)):
    g = grid()
    gx, gy = sobel(g, lum)
    edge = (gx * gx + gy * gy >= c0[0] ** 2)[..., None]
    q = np.floor(src * c0[1]) / c0[1]
    return q * np.where(edge, c0[2], 1.0)


def kitsune(c0=(0.2, 0.4, 0.31, 0.4), c1=(1.0,)):
    g = grid()
    gx, gy = sobel(g, lambda c: np.power(c, c0[2]))
    raw = np.sqrt(gx * gx + gy * gy).max(-1)
    conf = smoothstep(c0[0], c0[1], raw) ** c1[0]
    mask = (conf >= c0[3])[..., None]
    best, bestsat = src.copy(), np.zeros((H, W), F)
    for ox in (-1, 0, 1):          # same loop order as the shader: ox outer, oy inner
        for oy in (-1, 0, 1):
            c = g[(ox, oy)]
            mx, mn = c.max(-1), c.min(-1)
            sat = (mx - mn) / (mx + 0.001)
            better = sat > bestsat
            best = np.where(better[..., None], c, best)
            bestsat = np.where(better, sat, bestsat)
    out = best / (best.max(-1, keepdims=True) + 0.001)
    out = np.where((lum(out) < 0.01)[..., None], 1.0, out)
    return out * mask


def nightmode(c0=(0.18, 0.12, 0.28, 0.5), c1=(0.60, 0.40, 0.85, 0.8)):
    luma = src @ np.array([0.2126, 0.7152, 0.0722], F)
    mask = (1 - smoothstep(max(0.0, c0[3] - c1[3]), c0[3], luma))[..., None]
    graded = src * np.array(c0[:3], F)
    shadow = graded * np.array(c1[:3], F)
    return graded + (shadow - graded) * mask


def notebook(c0=(0.6, 0.04, 0.0, 0.35)):
    g = grid()
    gx, gy = sobel(g, lum)
    edge = np.clip((gx * gx + gy * gy) * 50, 0, 1)[..., None]
    paper = np.full((H, W, 1), 1 - c0[3], F)
    if c0[1] > 0:
        paper = paper + (noise2d(U * 2000, V * 2000) * c0[1])[..., None]
    col = paper * (1 - edge * c0[0])
    if c0[2] > 0:
        line = (np.modf(V * c0[2])[0] >= 0.97)[..., None]
        col = col + (col * np.array([0.6, 0.7, 0.9], F) - col) * line * 0.4
    return np.broadcast_to(col, (H, W, 3)) * np.array([1.0, 0.98, 0.95], F)


def oilpaint(c0=(3.3, 128.0, 1.3, 0.04)):
    g = grid(c0[0])
    quads = [((-1, -1), (0, -1), (-1, 0), (0, 0)), ((0, -1), (1, -1), (0, 0), (1, 0)),
             ((-1, 0), (0, 0), (-1, 1), (0, 1)), ((0, 0), (1, 0), (0, 1), (1, 1))]
    best, minvar = None, None
    for qd in quads:
        cs = [g[k] for k in qd]
        mean = sum(cs) * 0.25
        ls = [lum(c) for c in cs]
        ml = sum(ls) * 0.25
        var = sum(np.abs(l - ml) for l in ls)
        if best is None:
            best, minvar = mean, var
        else:
            better = var < minvar
            best = np.where(better[..., None], mean, best)
            minvar = np.where(better, var, minvar)
    col = best
    if c0[1] > 0:
        col = np.floor(col * c0[1]) / c0[1]
        col = c0[3] + col * (1 - c0[3])
    if c0[2] > 0:
        l = lum(col)[..., None]
        col = l + (col - l) * c0[2]
        col = col * col * (3 - 2 * col)
    return col


def psx(c0=(32.0, 1.0, 1920.0, 270.0), c1=(1.05, 0.0, 0.0, 0.0)):
    # the VMT snaps to a 1920x270 grid in screen UV; scale it to this image
    x, y = px, py
    if c0[2] > 0 and c0[3] > 0:
        x = (np.floor(U * c0[2]) / c0[2]) * W
        y = (np.floor(V * c0[3]) / c0[3]) * H
    col = tex(np.floor(x) + 0.5, np.floor(y) + 0.5)        # sharp sampling
    if c1[0] != 1.0:
        l = lum(col)[..., None]
        col = l + (col - l) * c1[0]
    pattern = np.array([0.00, 0.50, 0.10, 0.65, 0.75, 0.25, 0.90, 0.35,
                        0.20, 0.70, 0.05, 0.50, 0.95, 0.40, 0.80, 0.30], F)
    d = pattern[(np.floor(py) % 4).astype(int) * 4 + (np.floor(px) % 4).astype(int)]
    depth = c0[0] - 1
    if c0[1] > 0:
        thr = ((d - 0.5) * d + 0.5)[..., None]
        s = col * depth
        lo = np.floor(s)
        col = np.where(s - lo <= thr * 0.999, lo, lo + 1) / depth
    else:
        col = np.floor(col * c0[0]) / c0[0]
    return np.clip(col, 0, 1)


def rain(t=37.0):
    p_x, p_y = -1 + 2 * U, -1 + 2 * V
    p_x = p_x * (W / H)     # 1 / (TexBaseSize.x / TexBaseSize.y)
    ox, oy = (U - 0.5) * 2, (V - 0.5) * 2
    ab = np.power(np.sqrt(ox * ox + oy * oy), 0.7) * 0.0022
    r = tex(px - ox * ab * W, py - oy * ab * H)[..., 0]
    g = src[..., 1]
    b = tex(px + ox * ab * W, py + oy * ab * H)[..., 2]
    base = np.stack([r, g, b], -1)
    sx = 256 * (p_x * 0.5 + (-t * 0.091 - V * 0.6))
    sy = 256 * (p_y * 0.01 + (-t * 0.091))
    f = noise2d(sx, sy) * noise2d(sx * 0.773, sy * 0.773) * 1.55
    f += 0.5 * noise2d(sx * 1.2 + 100, sy * 1.2 + 100) * noise2d(sx * 0.9, sy * 0.9)
    f = 0.25 + np.clip(np.power(np.abs(f), 13) * 13, 0, V * 0.14)
    light = (f * lum(base) * 3)[..., None]
    bg = np.array([0.2, 0.4, 0.6], F) * 0.09
    rc = 0.25 * f[..., None] * (0.2 + bg) + light * np.array([1.0, 0.9, 0.7], F)
    col = (base + rc) * 0.3 * 1.2 * np.array([1.0, 0.97, 0.88], F)
    l = lum(col)[..., None]
    col = col + (l - col) * 0.2
    col = np.clip(1.03 * col - 0.01, 0, 1)
    col = col * (1 - col * 0.5)
    inv = np.clip(1 - lum(col), 0, 1)
    seed = (U + 4) * (V + 4) * (np.fmod(t, 10.0) + 12342.876)
    grain = np.modf((np.fmod(seed, 13.0) + 1) * (np.fmod(seed, 127.0) + 1))[0] - 0.5
    col = col + (0.01 * grain * smoothstep(0.1, 0.7, inv * inv))[..., None]
    vig = 0.05 + 0.95 * np.sqrt(np.abs(16 * U * V * (1 - U) * (1 - V)))
    return col * vig[..., None]


def redtint(c0=(4.0, 0.5, 0.1)):
    l = np.floor(lum(src) * c0[0]) / c0[0]
    out = np.zeros_like(src)
    out[l > c0[2]] = (1, 0, 0)
    out[l > c0[1]] = (1, 1, 1)
    return out


def fullbright(c0=(0.2, 0.4, 15.0, 0.3), c1=(1.0,)):
    b = src.max(-1)
    scale = np.minimum((c0[0] + b * (c0[1] - c0[0])) / np.maximum(b, 0.001), c0[2])[..., None]
    res = src * scale
    res = res + (src - res) * c0[3]
    return res * c1[0]


def exposure(c0=(5.0, 1.15, 1.1, 1.0), c1=(1.0,)):
    lin = np.power(src, 2.2)
    Y = lin @ np.array([0.2126, 0.7152, 0.0722], F)
    gain = max(c0[0], 1.0)
    x, w = Y * gain, gain * c1[0]
    Yt = x * (1 + x / (w * w)) / (1 + x)
    Yt = np.clip(0.18 * np.power(np.maximum(Yt, 1e-6) / 0.18, c0[2]), 0, 1)
    col = lin * (Yt / np.maximum(Y, 1e-5))[..., None]
    col = Yt[..., None] + (col - Yt[..., None]) * c0[1]
    col = np.maximum(col, 0)
    col /= np.maximum(col.max(-1, keepdims=True), 1)
    out = np.power(col, 1 / 2.2)
    return src + (out - src) * c0[3]


SHADERS = {"exposure": exposure, "fullbright": fullbright, "celshade": celshade, "oilpaint": oilpaint, "psx": psx,
           "nightmode": nightmode, "rain": rain, "kitsune": kitsune, "red-tint": redtint, "notebook": notebook}

# Mirror World flips the screen: the None image, mirrored, without a trip through the resize
none.transpose(Image.FLIP_LEFT_RIGHT).save(PREV / "shader-mirror-world.webp", quality=90)
print("shader-mirror-world.webp")

for name, fn in SHADERS.items():
    out = np.clip(fn(), 0, 1)
    Image.fromarray((out * 255 + 0.5).astype(np.uint8)).resize(SIZE, Image.LANCZOS).save(PREV / f"shader-{name}.webp", quality=90)
    print(f"shader-{name}.webp")
