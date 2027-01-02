# Makes the HUD Settings menu's textures in materials/vgui/logos/jh/settings/.
# Usage, from the HUD root: python tools/make_menu_textures.py
# The hover images are made by tools/menu_kit.py (write_hover_textures), when the menus are built.
from vtf import hex_rgba, lerp, texture

MADE = "made by tools/make_menu_textures.py"
LAMP = (143, 195, 31)        # --color-dev-accent


def vertical(top, bottom, width=4, height=64):
    return [[lerp(top, bottom, y / (height - 1))] * width for y in range(height)]


def horizontal(stops, width=128, height=4):
    row = []
    for x in range(width):
        t = x / (width - 1) * (len(stops) - 1)
        i = min(int(t), len(stops) - 2)
        row.append(lerp(stops[i], stops[i + 1], t - i))
    return [row] * height


def cross_line(width, height, rgb, thickness=3):
    """A see-through image with an anti-aliased line from the bottom-left corner to the top-right."""
    from PIL import Image, ImageDraw
    scale = 4
    im = Image.new("L", (width * scale, height * scale), 0)
    ImageDraw.Draw(im).line([(0, height * scale), (width * scale, 0)], fill=255, width=thickness * scale)
    im = im.resize((width, height), Image.LANCZOS)
    return [[(*rgb, im.getpixel((x, y))) for x in range(width)] for y in range(height)]


def blurred_box(size, start, end, sigma, rgba):
    """A size x size image of a box from start to end (pixels, both axes) blurred by sigma pixels, in rgba."""
    import math

    def cover(a, b):  # how much of a blurred edge pair covers this position
        return lambda p: 0.5 * (math.erf((p - a) / (sigma * math.sqrt(2))) - math.erf((p - b) / (sigma * math.sqrt(2))))
    c = cover(start, end)
    profile = [c(p + 0.5) for p in range(size)]
    return [[(*rgba[:3], round(rgba[3] * profile[x] * profile[y])) for x in range(size)] for y in range(size)]


def round_corners(bg_top, bg_bottom, arc, radius, size=96, corner=32, units=2, line_px=1.0, arc_bottom=None):
    """A rounded-corner mask for a scalable_image border with corner-px corners drawn units big: outside the radius it's
    the background (bg_top, bg_bottom), then a curved edge about line_px screen pixels wide, and see-through inside.
    arc_bottom: a different edge colour for the bottom corners. line_px 0: no edge, only the background corners."""
    import math
    px_per_unit = corner / units
    r = radius * px_per_unit
    line = line_px * px_per_unit / 2.25
    rows = []
    for y in range(size):
        row = []
        for x in range(size):
            cx = x if x < corner else (size - 1 - x if x >= size - corner else None)
            cy = y if y < corner else (size - 1 - y if y >= size - corner else None)
            if cx is None or cy is None:
                row.append((0, 0, 0, 0))
                continue
            bg = bg_top if y < corner else bg_bottom
            edge_rgb = arc if y < corner or arc_bottom is None else arc_bottom
            # distance from the corner's centre of curvature, sampled 4 x 4 for smooth edges
            outside = edge = 0
            for sy in range(4):
                for sx in range(4):
                    px, py = cx + (sx + 0.5) / 4, cy + (sy + 0.5) / 4
                    if px >= r or py >= r:
                        continue
                    d = math.hypot(r - px, r - py)
                    if d > r:
                        outside += 1
                    elif d > r - line:
                        edge += 1
            outside, edge = outside / 16, edge / 16
            a = outside + edge
            if a == 0:
                row.append((*arc, 0))
                continue
            rgb = tuple(round((b * outside + e * edge) / a) for b, e in zip(bg, edge_rgb))
            row.append((*rgb, round(255 * a)))
        rows.append(row)
    return rows


GRADIENTS = {
    # name: (top, bottom)
    "key": ("#494b3f", "#383a30"),   # a key's face (--key)
    "key_down": ("#161712", "#23241e"),   # a selected key's face, sunk in (--key-down)
    "lit": ("#a3cb4c", "#7fa82c"),   # a lit key: a ticked checkbox, Apply Changes with changes, a confirm button (--lit)
    "section": ("#35372d", "#2c2d26"),   # a section's header
    "header": ("#383a30", "#2b2c25"),   # the menu's header bar
}


def main():
    for name, (top, bottom) in GRADIENTS.items():
        texture(name, 4, 64, vertical(hex_rgba(top), hex_rgba(bottom)), MADE)

    # The current tab (tab_on) is made by build_settings_menu.py
    # A toggle row's hover: opaque (worked out over Menu_Section_Background), because TF2 blends see-through colours in linear light
    section_bg = (40, 41, 34, 255)
    tint = tuple(round(b * 0.84 + l * 0.16) for b, l in zip(section_bg[:3], LAMP)) + (255,)
    texture("row_hover", 64, 4, horizontal([section_bg, tint], 64),
            MADE)
    texture("section_hover", 4, 64, vertical(hex_rgba("#3c4033"), hex_rgba("#3a4726")),
            MADE)
    # A selected key's lamp above a bottom edge (menu_kit.lamp_bar): LAMP + 1 units tall, lamp-coloured for its bottom
    # LAMP + LAMP_ON_HIDDEN, so LAMP units show above the edge
    from menu_kit import LAMP as LAMP_U, LAMP_ON_HIDDEN
    rows = 48
    lit = round((LAMP_U + LAMP_ON_HIDDEN) / (LAMP_U + 1) * rows)
    texture("lamp_on", 4, rows, [[(0, 0, 0, 0)] * 4] * (rows - lit) + [[(*LAMP, 255)] * 4] * lit,
            MADE)
    # The 1 px line between list items (menu_kit.list_dividers): coloured in the top half of a 1-unit (2 px at 1080p) panel
    texture("divider", 4, 4, [[(42, 43, 36, 255)] * 4] * 2 + [[(0, 0, 0, 0)] * 4] * 2,
            MADE)
    texture("disabled", 64, 32, cross_line(64, 32, (181, 183, 165)),
            MADE)
    texture("rainbow", 128, 4, horizontal([hex_rgba(c) for c in ("#ff0000", "#ffff00", "#00ff00", "#00ffff", "#0000ff", "#ff00ff")]),
            MADE)

    # The menu's background gets darker towards the bottom. 0.43 here is 0.35 in sRGB, because TF2 blends in linear light
    texture("frame_shade", 4, 64, [[(14, 15, 10, round(110 * max(0, (y / 63 - 0.7) / 0.3)))] * 4 for y in range(64)],
            MADE)
    # A ticked checkbox's glow (0 0 4 green 35%): a 14-unit box in a 22-unit image, blurred
    texture("check_glow", 88, 88, blurred_box(88, 16, 72, 8, (*LAMP, 70)),
            MADE)
    # Soft shadows, drawn as 9-slice borders (Menu_Popover_Shadow, Menu_Key_Shadow): the whole blur is in the corner pieces
    texture("shadow_popover", 192, 192, blurred_box(192, 64 * 8 // 12, 192 - 64 * 8 // 12, 64 * 4 // 12, (0, 0, 0, 90)),
            MADE)
    texture("shadow_key", 96, 96, blurred_box(96, 32 * 2 // 3, 96 - 32 * 2 // 3, 32 * 0.75 / 3, (0, 0, 0, 64)),
            MADE)
    # Rounded corners: the corners outside the radius in the background colour, and the curved edge
    backgrounds = {"section": ((40, 41, 34), (40, 41, 34)), "popover": ((42, 43, 36), (42, 43, 36)),
                   "header": ((54, 56, 46), (45, 46, 39)),   # the header's gradient where the Close key's corners are
                   "well": ((31, 32, 27), (31, 32, 27))}    # an Inset Well window's well (the first-run resolution prompt)
    arcs = {"edge": (17, 18, 14), "control": (140, 143, 125), "lamp": LAMP}
    for bg, arc, small in (("section", "edge", False), ("section", "control", False), ("section", "lamp", False),
                           ("popover", "edge", False), ("popover", "lamp", False), ("header", "edge", False),
                           ("section", "edge", True), ("section", "control", True), ("section", "lamp_edge", False),
                           ("popover", "lamp_edge", False), ("section", "none", True), ("popover", "none", False), ("well", "edge", False)):
        name = f"{bg}_{arc}" + ("_small" if small else "")
        if arc == "lamp_edge":  # a selected tile: lit frame on top, the edge below its lamp
            arc_rgb, extra = arcs["lamp"], {"arc_bottom": arcs["edge"]}
        else:
            arc_rgb, extra = arcs.get(arc, (0, 0, 0)), ({"line_px": 0} if arc == "none" else {})
        texture(name, 96, 96, round_corners(*backgrounds[bg], arc_rgb, 1.5 if small else 2, **extra),
                MADE, folder="logos/jh/settings/round")


# Soft shadows along an edge: an ImagePanel SINK units tall (SINK_LEFT units wide), scaled
SINK, SINK_LEFT = 6, 4
# TF2 blends in linear light, so black at a needs 1 - (1 - a) ** 2.2 to darken as much as the mockup's
LINEAR_LIGHT = 2.2


def edge_shadow(length_u, offset_u, sigma_u, alpha, px=64):
    """The alpha of a blurred shadow edge, from the box's edge inwards: the shadow's own edge is offset_u in, blurred by sigma_u."""
    import math
    out = []
    for i in range(px):
        u = (i + 0.5) / px * length_u
        a = alpha * 0.5 * (1 - math.erf((u - offset_u) / (sigma_u * math.sqrt(2))))
        out.append(round(255 * (1 - (1 - a) ** LINEAR_LIGHT)))
    return out


def sunken():
    """A sunk control's soft inner shadow, 9-slices drawn with 6-unit corners (Menu_Sunken, and Menu_Sunken_Key inside an edge)."""
    from menu_kit import sunken_alpha
    for name, inset in (("shadow_sunken", 0), ("shadow_sunken_key", 1)):
        texture(name, 64, 64, [[(0, 0, 0, round(255 * (1 - (1 - sunken_alpha((x + 0.5) / 4, (y + 0.5) / 4, inset, inset, 16, 16))
                                                       ** LINEAR_LIGHT))) for x in range(64)] for y in range(64)],
                MADE)


def soft_edges():
    sink = edge_shadow(SINK, 2 - 1, 4 / 2, 0.5)
    texture("shadow_sink", 4, 64, [[(0, 0, 0, a)] * 4 for a in sink],
            MADE)
    left = edge_shadow(SINK_LEFT, 1.5 - 1, 3 / 2, 0.45)
    texture("shadow_sink_left", 64, 4, [[(0, 0, 0, a) for a in left]] * 4,
            MADE)


EDGE = (17, 18, 14, 255)          # --edge
CLEAR = (0, 0, 0, 0)


def frames():
    """9-slices like the title bar's: 16 px, drawn with 6 px corners 2 units square, so their lines are a texel each."""
    shine = (73, 75, 66, 255)     # white 10% over the section header's gradient top (#35372d)

    def recess(x, y):            # an edge on the left, top and bottom, the highlight inside its top; the right is open
        return EDGE if x == 0 or y in (0, 15) else shine if y == 1 else CLEAR

    def edged(x, y):             # an edge all round
        return EDGE if x in (0, 15) or y in (0, 15) else CLEAR
    def left(x, y):              # an edge on the left only
        return EDGE if x == 0 else CLEAR
    for name, pixel in (("section_recess", recess), ("column_line", left), ("footer_frame", edged)):
        texture(name, 16, 16, [[pixel(x, y) for x in range(16)] for y in range(16)],
                MADE)

# The pause menu's tooltip (TooltipPanel in mainmenuoverride_base.res, border Menu_Tooltip). TF2 sizes TooltipPanel from TipLabel,
# so the shadow has to fit inside the panel: TipLabel's xpos and ypos leave TOOLTIP_SIDE and TOOLTIP_END units round the box,
# plus its 6-unit padding. The image is the whole panel's height, so only its middle columns stretch.
TOOLTIP_SIDE, TOOLTIP_END, TOOLTIP_BOX = 4, 6, 20
TOOLTIP_PX = 3                    # pixels a unit: 1:1 at 1440p, so the highlight is a texel, like the title bar's lines


def tooltip():
    import math
    corner_w, corner_h, mid = 12, TOOLTIP_END + TOOLTIP_BOX // 2, 4     # corners in units, the middle in pixels
    tall = 2 * TOOLTIP_END + TOOLTIP_BOX
    wide = 100                     # any panel wider than both corners: the middle columns are inside the box
    face_top, face_bottom, shine = (42, 43, 36), (31, 32, 27), (59, 60, 54)   # #2a2b24 to --color-dev-bg; white 8%

    def cover(p, a, b, sigma=2.0):  # a blurred box's cover along one axis (CSS blur 4 is sigma 2)
        k = sigma * math.sqrt(2)
        return 0.5 * (math.erf((p - a) / k) - math.erf((p - b) / k))

    def pixel(x, y):
        left, right, top, bottom = TOOLTIP_SIDE, wide - TOOLTIP_SIDE, TOOLTIP_END, TOOLTIP_END + TOOLTIP_BOX
        if left <= x < right and top <= y < bottom:
            if x < left + 1 or x >= right - 1 or y < top + 1 or y >= bottom - 1:
                return EDGE
            if y < top + 1 + 1 / TOOLTIP_PX:
                return (*shine, 255)
            return (*lerp(face_top, face_bottom, (y - top - 1) / (TOOLTIP_BOX - 2)), 255)
        a = 0.55 * cover(x, left, right) * cover(y, top + 2, bottom + 2)
        return (0, 0, 0, round(255 * (1 - (1 - a) ** LINEAR_LIGHT)))   # TF2 blends in linear light

    cw, ch = corner_w * TOOLTIP_PX, corner_h * TOOLTIP_PX
    width, height = 2 * cw + mid, 2 * ch + mid

    def unit(p, corner, size, panel):  # an image pixel's position in the panel, in units
        if p < corner:
            return (p + 0.5) / TOOLTIP_PX
        if p >= size - corner:
            return panel - (size - p - 0.5) / TOOLTIP_PX
        return panel / 2
    rows = [[pixel(unit(x, cw, width, wide), unit(y, ch, height, tall)) for x in range(width)] for y in range(height)]
    texture("tooltip", width, height, rows,
            MADE)
    return cw, ch, corner_w, corner_h


if __name__ == "__main__":
    main()
    sunken()
    soft_edges()
    frames()
    tooltip()
