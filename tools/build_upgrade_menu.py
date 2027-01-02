# Builds the MvM upgrade station (resource/ui/hudupgradepanel.res, upgradebuypanel.res) in the HUD Settings menu's style, and its
# buy, sell and step images (materials/vgui/pve/*.vmt over TF2's, with their textures in logos/jh/mvm/upgrades/).
# Usage, from the HUD root: python tools/build_upgrade_menu.py. The buttons' borders (Upgrade_*) are in borders_scheme.res.
#
# The code (c_tf_upgrades.cpp) finds SelectWeaponPanel's panels by name, as its direct children, and places these itself:
# - the item tabs and InactiveTabPanel2-6, in a row after the player's tab (itempanel_*)
# - ActiveTabPanel 2 units up and left of the open tab, MouseOverTabPanel 1 from the hovered one, MouseOverUpgradePanel 1 from
#   the hovered upgrade
# - the upgrades, 2 a row (upgradebuypanel_*), and each one's steps (upgradebutton_*)
# It shows and hides RespecButton, and disables CloseButton until something is bought. It hides DecrementButton after the first
# wave, until something is bought.
#
# The sizes match NewUpgrades.svelte in the jumphud-svelte mockup.
from pathlib import Path

from make_menu_textures import SINK, SINK_LEFT
from menu_kit import (B_COLUMN_LINE, B_FOOTER_FRAME, B_GRID, B_SECTION_RECESS, C_CHECK_OFF, C_EDGE, C_HOVER_TEXT, C_LABEL,
                      C_LIT_TEXT, C_MENU, C_SECTION, C_TEXT, DANGER_EDGE, DANGER_FACE, HOVER_EDGE, HOVER_FACE, HUD, IMG, KEY_DOWN,
                      LAMP, LAMP_DIM, LAMP_ON_RGB, Panel, _pixel_texture, _write_panel, bordered, box, fill, grid_lines, image,
                      label, rounded_sdf, text_width)
from vtf import MATERIALS, lerp, texture, write_vmt, write_vtf

MADE = "made by tools/build_upgrade_menu.py"

RIM, HEADER, FOOTER = 3, 36, 44
W = 584
WELL_X, WELL_Y, WELL_W = RIM, RIM + HEADER + RIM, W - 2 * RIM
TITLE = "Upgrades"
TITLE_W = text_width(TITLE, "Bold", 31) + 4
TAB_W, TAB_H = 52, HEADER            # 6 tabs at most, in the title bar
TABS_X, TABS_Y = RIM + 10 + TITLE_W + 14, RIM
BUY_W, BUY_H = 198, 54               # the upgrades: 2 columns, 4 rows
LIST_W = 2 * BUY_W
BODY_Y, BODY_H = WELL_Y, 4 * BUY_H
INFO_X, INFO_W = WELL_X + LIST_W, WELL_W - LIST_W
HEAD_H, DESC_H = 28, 60
WELL_H = BODY_H + FOOTER
H = WELL_Y + WELL_H + RIM
Y = (480 - H) // 2
KEY_W, KEY_H, STEP = 22, 20, 12      # + and -, and a step
HALO = 2                             # the room for a button's shadow in its image


def text_button(name, x, y, w, h, z, text, command, look="Key", hover="Key_Hover", down="Key_Down", **kw):
    """A key whose looks are whole images, as its borders. TF2 hides or disables the whole button, so nothing can be on other
    panels. Its panel is HALO bigger all round, for the shadow in the image."""
    size = "" if h == 36 else f"_{h}"
    keys = dict(Font="Menu_Option", LabelText=text, TextAlignment="center", Command=command, Sound_Depressed="UI/buttonclick.wav",
                Sound_Released="UI/buttonclickrelease.wav", PaintBackground=0, PaintBorder=1, FGColor=C_TEXT,
                DefaultFGColor_Override=C_TEXT, ArmedFGColor_Override=C_HOVER_TEXT, DepressedFGColor_Override=C_HOVER_TEXT,
                SelectedFGColor_Override=C_HOVER_TEXT, DisabledFGColor1_Override="Blank", DisabledFGColor2_Override="Menu_Control",
                border_default=f"Upgrade_{look}{size}", border_armed=f"Upgrade_{hover}{size}",
                border_selected=f"Upgrade_{down}{size}", border_disabled=f"Upgrade_Key{size}")
    keys.update(kw)
    return Panel(name, "CExButton", x - HALO, y - HALO, w + 2 * HALO, h + 2 * HALO, z, **keys)


def tab(name, off, z, look=None, visible=True):
    """A tab's look, off units in from the panel, which is that much bigger all round."""
    p = box(name, TABS_X - off, TABS_Y - off, TAB_W + 2 * off, TAB_H + 2 * off, z, visible=visible, MouseInputEnabled=0)
    return p.add(image("Face", off, off, TAB_W, TAB_H, 1, IMG + look)) if look else p


def row_lines():
    """The gaps between the upgrades, like a section's (grid_lines, but not square)."""
    h_border, v_border = B_GRID["section"]
    area = box("Backdrop", WELL_X, BODY_Y, LIST_W, BODY_H, 11, MouseInputEnabled=0)
    return area.add(*(bordered(f"V{i}", i * BUY_W, 0, 2, BODY_H, 1, v_border) for i in range(2)),
                    *(bordered(f"H{i}", 0, i * BUY_H, LIST_W, 2, 1, h_border) for i in range(4)))


def station():
    s = Panel("SelectWeaponPanel", "EditablePanel", f"c-{W // 2}", Y, W, H, PaintBackground=0)
    # the window, all under the item tabs, which TF2 makes at -2
    s.add(fill("Base", 0, 0, W, H, -30, "Button_Panel_Rim"),
          image("Shade", 0, 0, W, H, -29, "logos/jh/hotbar/panel_shade"),
          bordered("Rim", 0, 0, W, H, -28, "Button_Panel_Rim_Frame"),
          bordered("Well", WELL_X, WELL_Y, WELL_W, WELL_H, -27, "Button_Panel_Well_Frame"),
          image("HeaderFace", RIM, RIM, WELL_W, HEADER, -21, IMG + "header"),
          # over the tabs' looks, so its edge isn't broken, and under their items
          bordered("HeaderPlate", RIM, RIM, WELL_W, HEADER, -3, "Menu_Plate_Frame"))

    credits_w, credits_h = 84, 22
    credits_x, credits_y = WELL_X + WELL_W - 7 - credits_w, RIM + (HEADER - credits_h) // 2
    assert TABS_X + 6 * TAB_W < credits_x, "the tabs reach the credits"
    s.add(label("Title", RIM + 10, RIM, TITLE_W, HEADER, 3, TITLE, "Menu_Title", C_TEXT),
          bordered("CreditsField", credits_x, credits_y, credits_w, credits_h, 4, "Upgrade_Field"),
          label("CreditsIcon", credits_x + 6, credits_y, 12, credits_h, 5, "$", "Menu_Section", C_LABEL),
          label("CreditsLabel", credits_x + 18, credits_y, credits_w - 24, credits_h, 5, "%credits%", "Menu_Section",
                "Toggle_Button_Icon_On", "east"))

    # The tabs. A tab at rest has no look, but TF2 finds them by InactiveTabPanel1-6, and blinks the hover over them until the
    # player has clicked one
    player, sentry = 30, 28
    s.add(*(tab(f"InactiveTabPanel{i}", 0, -6) for i in range(1, 7)),
          tab("MouseOverTabPanel", 1, -5, "tab_hover", visible=False),
          tab("ActiveTabPanel", 2, -4, "tab_on"),
          Panel("PlayerUpgradeButton", "CExButton", TABS_X, TABS_Y, TAB_W, TAB_H, -2, Font="Menu_Option", LabelText="",
                Command="PlayerUpgrade", Sound_Depressed="UI/buttonclick.wav", Sound_Released="UI/buttonclickrelease.wav", alpha=0),
          Panel("ClassImage", "CTFClassImage", TABS_X + (TAB_W - player) // 2, TABS_Y + 3, player, player, -2,
                Image="../hud/class_scoutred", ScaleImage=1),
          # the Engineer's, over his 5th tab, whose model TF2 hides
          image("SentryIcon", TABS_X + 4 * TAB_W + (TAB_W - sentry) // 2, TABS_Y + 4, sentry, sentry, -1, "../hud/eng_build_sentry"))

    # the upgrades at the left. MouseOverUpgradePanel is under them (30), and the lines and shadow are over it
    hover = box("MouseOverUpgradePanel", 0, 0, BUY_W + 2, BUY_H + 2, 10, visible=False, MouseInputEnabled=0)
    hover.add(image("Face", 1, 1, BUY_W, BUY_H, 1, IMG + "row_hover"))
    s.add(fill("BodyFace", WELL_X, BODY_Y, LIST_W, BODY_H, -26, C_SECTION), hover, row_lines(),
          image("BodySink", WELL_X, BODY_Y, LIST_W, SINK, 12, IMG + "shadow_sink"))

    # the open tab's item at the right: its name, its stats, and the hovered upgrade's description
    stats_y, desc_y = BODY_Y + HEAD_H, BODY_Y + BODY_H - DESC_H
    s.add(fill("InfoFace", INFO_X, BODY_Y, INFO_W, BODY_H, -26, C_MENU),
          # one of its lines is under DescriptionLine
          grid_lines("InfoBackdrop", INFO_X, BODY_Y, INFO_W, BODY_H, -25, "frame", 36, right=4, top=(BODY_H - DESC_H) % 36),
          image("InfoSinkLeft", INFO_X, BODY_Y, SINK_LEFT, BODY_H, -24, IMG + "shadow_sink_left"),
          image("InfoSink", INFO_X, stats_y, INFO_W, SINK, -24, IMG + "shadow_sink"),
          bordered("InfoLine", INFO_X, BODY_Y, INFO_W, BODY_H, -23, B_COLUMN_LINE),
          fill("DescriptionLine", INFO_X, desc_y, INFO_W, 1, -23, C_EDGE),
          image("UpgradeItemsHeaderBG", INFO_X, BODY_Y, INFO_W, HEAD_H, 1, IMG + "section"),
          bordered("UpgradeItemsHeaderEdge", INFO_X, BODY_Y, INFO_W, HEAD_H, 2, B_SECTION_RECESS),
          label("UpgradeItemsLabel", INFO_X + 6, BODY_Y, INFO_W - 10, HEAD_H, 3, "%upgrade_label%", "Menu_Section", C_TEXT),
          label("UpgradeItemStatsLabel", INFO_X + 6, stats_y + 6, INFO_W - 10, desc_y - stats_y - 8, 2, "", "Menu_Note",
                C_TEXT, "north-west", Wrap=1),
          label("UpgradeItemsDescriptionLabel", INFO_X + 6, desc_y + 5, INFO_W - 10, DESC_H - 6, 2, "%upgrade_description%",
                "Menu_Item", C_LABEL, "north-west", Wrap=1))

    # only for the canteen tab without a canteen
    hint_w, equip_w = 264, 150
    equip_x = WELL_X + (LIST_W - equip_w) // 2
    s.add(label("GreyedOutLabel", WELL_X + (LIST_W - hint_w) // 2, BODY_Y + 24, hint_w, 90, 13, "%powerup_hint%", "Menu_Item",
                C_LABEL, "center", Wrap=1, CenterWrap=1),
          text_button("QuickEquipButton", equip_x, BODY_Y + 120, equip_w, 24, 14, "#TF_PVE_Quick_Equip_Bottle",
                      "quick_equip_bottle", visible=False),
          text_button("LoadoutButton", equip_x, BODY_Y + 150, equip_w, 24, 14, "#OpenGeneralLoadout",
                      "open_charinfo_direct", visible=False))

    foot_y, key_h = BODY_Y + BODY_H, 36
    ky = foot_y + (FOOTER - key_h) // 2
    respec_w, cancel_w, done_w = 140, 110, INFO_W - 8
    cancel_x, done_x = INFO_X - 4 - cancel_w, INFO_X + 4
    danger = dict(hover="Danger_Hover", down="Danger_Down")
    s.add(fill("FooterFace", WELL_X, foot_y, WELL_W, FOOTER, -26, C_SECTION),
          bordered("FooterFrame", WELL_X, foot_y, LIST_W, FOOTER, -24, B_FOOTER_FRAME),
          bordered("FooterFrameRight", INFO_X, foot_y, INFO_W, FOOTER, -24, B_FOOTER_FRAME),
          text_button("RespecButton", WELL_X + 4, ky, respec_w, key_h, 10, "#TF_PVE_UpgradeRespec", "respec", visible=False,
                      **danger),
          text_button("CancelButton", cancel_x, ky, cancel_w, key_h, 10, "#TF_PVE_UpgradeCancel", "cancel", **danger),
          # lit once something is bought
          text_button("CloseButton", done_x, ky, done_w, key_h, 10, "#TF_PVE_UpgradeDone", "close", "Lit", "Lit_Hover", "Lit_Down",
                      Font="Menu_Section", Enabled=0, FGColor=C_LIT_TEXT, **{f"{k}FGColor_Override": C_LIT_TEXT for k in
                                                                            ("Default", "Armed", "Depressed", "Selected")}))
    return s


def upgrade():
    """One upgrade (upgradebuypanel.res): a flat row, so MouseOverUpgradePanel shows under it. Panels with the mouse off keep the
    hover on the upgrade."""
    root = Panel("Root", "EditablePanel")
    pad, icon = 6, 30
    name_x, keys_x, keys_y = 2 * pad + icon, BUY_W - pad - 2 * KEY_W, 17
    root.add(fill("IconBorder", pad, pad, icon, icon, 0, C_CHECK_OFF),
             Panel("Icon", "ImagePanel", pad + 1, pad + 1, icon - 2, icon - 2, 20, Enabled=0, ScaleImage=1, Image="pve/buy_disabled"),
             bordered("IconEdge", pad, pad, icon, icon, 21, B_FOOTER_FRAME),
             label("PriceLabel", 2, pad + icon, icon + 8, 14, 25, "", "Menu_Option", "Toggle_Button_Icon_On", "center",
                   FGColor_Override="Toggle_Button_Icon_On"),     # TF2 makes these two labels itself, and they ignore FGColor
             label("ShortDescriptionLabel", name_x, pad, keys_x - name_x - 5, 28, 25, "", "Menu_Label", C_LABEL, "west", Wrap=1,
                   FGColor_Override=C_LABEL),
             # behind the -, for when TF2 hides it
             image("NoSell", keys_x, keys_y, KEY_W, KEY_H, 1, "pve/sell_disabled"))
    for name, x, img in (("DecrementButton", keys_x, "sell"), ("IncrementButton", keys_x + KEY_W, "buy")):
        root.add(Panel(name, "CImageButton", x, keys_y, KEY_W, KEY_H, 20, Enabled=0, LabelText="", ScaleImage=1,
                       activeimage=f"pve/{img}_disabled", inactiveimage=f"pve/{img}_disabled",
                       Sound_Depressed="UI/buttonclick.wav", Sound_Released="UI/buttonclickrelease.wav",
                       PaintBackground=0))
    return root


def block(name, keys, lines, nested=None):
    lines += [f'\t"{name}"', "\t{"] + [f'\t\t"{k}"\t"{v}"' for k, v in keys.items()]
    if nested:
        lines += [f'\t\t"{nested[0]}"', "\t\t{"] + [f'\t\t\t"{k}"\t"{v}"' for k, v in nested[1].items() if not isinstance(v, dict)]
        for k, v in nested[1].items():
            if isinstance(v, dict):
                lines += [f'\t\t\t"{k}"', "\t\t\t{"] + [f'\t\t\t\t"{a}"\t"{b}"' for a, b in v.items()] + ["\t\t\t}"]
        lines.append("\t\t}")
    lines.append("\t}")


def write(name, what, blocks):
    lines = [f"// {what}, built by tools/build_upgrade_menu.py.", "// Tune values there, or note hand edits before regenerating.",
             f'"Resource/UI/{name}"', "{"] + blocks + ["}"]
    Path(HUD / f"resource/ui/{name.lower()}").write_bytes(("\r\n".join(lines) + "\r\n").encode("utf-8"))


# ---------------------------------------------------------------------------------------------------------------------
# The buy, sell and step images: TF2 sets them by name (pve/...), so the .vmt files replace its own
# ---------------------------------------------------------------------------------------------------------------------
EDGE = (17, 18, 14, 255)
KEY_FACE = ((73, 75, 63, 255), (56, 58, 48, 255))                 # --key
DIM_FACE = ((43, 44, 37, 255), (43, 44, 37, 255))
INK, INK_HOVER, INK_DIM = (230, 229, 215, 255), (233, 247, 196, 255), (92, 94, 82, 255)
SCALE, LINE = 3, 2                                                # pixels a unit, and a thin line's pixels, at 1440p


def rounded_mask(w, h, box_, radius, corners=(True,) * 4):
    """A w x h anti-aliased mask of a rounded rectangle, in pixels."""
    from PIL import Image, ImageDraw
    n = 8
    im = Image.new("L", (w * n, h * n), 0)
    x0, y0, x1, y1 = (round(v * n) for v in box_)
    ImageDraw.Draw(im).rounded_rectangle((x0, y0, x1 - 1, y1 - 1), radius * n, fill=255, corners=corners)
    return im.resize((w, h), Image.BOX)


def save(name, design, w, h):
    """design: an RGB image and its alpha mask, w x h pixels at 1440p."""
    rgb, mask = design
    rows = [[(*rgb.getpixel((x, y))[:3], mask.getpixel((x, y))) for x in range(w)] for y in range(h)]
    tw, th, rows = _pixel_texture(rows, w, h)
    write_vtf(MATERIALS / f"logos/jh/mvm/upgrades/{name}.vtf", tw, th, rows)
    write_vmt(MATERIALS / f"pve/{name}.vmt", f"vgui/logos/jh/mvm/upgrades/{name}", MADE)


def shaded(w, h, color):
    """A w x h image that's color(y) on each row."""
    from PIL import Image
    im = Image.new("RGB", (w, h))
    im.putdata([color(y)[:3] for y in range(h) for _ in range(w)])
    return im


def key(name, sign, face, ink, lamp=None, raised=True):
    """Half of a joined - and + pair, which share the line between them. sign: "-" is the left half, "+" the right one."""
    from PIL import Image, ImageDraw
    w, h, left = int(KEY_W * SCALE), int(KEY_H * SCALE), sign == "-"
    lamp_px = round(LAMP * SCALE) if lamp else 0
    top, bottom = LINE, h - LINE

    def color(y):
        if lamp and y >= bottom - lamp_px:
            return lamp
        c = lerp(face[0], face[1], y / h)
        if raised and top <= y < top + LINE:
            return tuple(round(v + (255 - v) * 0.16) for v in c[:3])
        return tuple(round(v * 0.7) for v in c[:3]) if raised and not lamp and y >= bottom - LINE else c
    corners = (left, not left, not left, left)
    im = Image.new("RGB", (w, h), EDGE[:3])
    im.paste(shaded(w, h, color), mask=rounded_mask(w, h, (LINE if left else 0, top, w - LINE, bottom), 2 * SCALE - LINE, corners))
    cx, cy, arm, half = (w + (0 if left else -LINE)) // 2, h // 2, 4 * SCALE, SCALE
    d = ImageDraw.Draw(im)
    d.rectangle((cx - arm, cy - half, cx + arm - 1, cy + half - 1), fill=ink[:3])
    if sign == "+":
        d.rectangle((cx - half, cy - arm, cx + half - 1, cy + arm - 1), fill=ink[:3])
    save(name, (im, rounded_mask(w, h, (0, 0, w, h), 2 * SCALE, corners)), w, h)


def step_box(name, edge, top, bottom):
    """A step, like a checkbox: a 10-unit box in the middle of a STEP-unit image."""
    from PIL import Image
    n = int(STEP * SCALE)
    a, b = SCALE, n - SCALE
    im = Image.new("RGB", (n, n), edge[:3])
    im.paste(shaded(n, n, lambda y: lerp(top, bottom, min(max((y - a) / (b - a), 0), 1))),
             mask=rounded_mask(n, n, (a + LINE, a + LINE, b - LINE, b - LINE), 1.5 * SCALE - LINE))
    save(name, (im, rounded_mask(n, n, (a, a, b, b), 1.5 * SCALE)), n, n)


# A text button's looks: its edge, its face's top and bottom, and its lamp. "sunk": an inner shadow instead of a raised key's lines
BUTTONS = {
    "key": (EDGE, KEY_FACE, None, 0.16),
    "key_hover": (HOVER_EDGE, HOVER_FACE, HOVER_EDGE, 0.16),
    "key_down": (HOVER_EDGE, KEY_DOWN, None, "sunk"),
    "danger_hover": (DANGER_EDGE, DANGER_FACE, DANGER_EDGE, 0.16),
    "danger_down": (DANGER_EDGE, ((34, 18, 15, 255), (58, 29, 23, 255)), None, "sunk"),
    "lit": (EDGE, ((163, 203, 76, 255), (127, 168, 44, 255)), None, 0.4),
    "lit_hover": (EDGE, ((178, 216, 95, 255), (141, 184, 58, 255)), None, 0.4),
    "lit_down": (EDGE, ((123, 162, 43, 255), (123, 162, 43, 255)), None, "sunk"),
}
CORNER, SIZE = 12, 128    # the corners in units (Upgrade_*'s draw_corner), and the texture's side


def button(name, tall, edge, face, lamp, shine):
    """A button's image for a 9-slice border: its corners are 1:1 at 1440p, and only its middle stretches."""
    import math
    h, c, pad, radius, n = (tall + 2 * HALO) * SCALE, CORNER * SCALE, HALO * SCALE, 2 * SCALE, 4

    def blur(p, a, b, sigma=0.75 * SCALE):
        return 0.5 * (math.erf((p - a) / (sigma * math.sqrt(2))) - math.erf((p - b) / (sigma * math.sqrt(2))))

    def at(x, y):    # the button's colour at a pixel, in a panel too wide to have a right side
        d = min(x, 10 * c) - pad, y - pad
        sdf = rounded_sdf(x, y, pad, pad, 20 * c, h - pad, radius)
        if sdf > 0:
            return None
        if sdf > -LINE:
            return edge
        if lamp and y >= h - pad - LAMP * SCALE:
            return lamp
        color = lerp(face[0], face[1], (y - pad) / (h - 2 * pad))[:3]
        if shine == "sunk":    # inset 0 1 3 black 60%
            dark = 0.6 * (1 - blur(d[1], SCALE, 10 * h, 1.5 * SCALE) * blur(d[0], 0, 20 * c, 1.5 * SCALE))
            return tuple(round(v * (1 - dark)) for v in color)
        if y < pad + 2 * LINE:
            return tuple(round(v + (255 - v) * shine) for v in color)
        return tuple(round(v * 0.7) for v in color) if y >= h - pad - 2 * LINE and not lamp else color

    half = []
    for ty in range(SIZE):
        y0, step = (ty, 1) if ty < c else (h - SIZE + ty, 1) if ty >= SIZE - c else \
            (c + (ty - c) * (h - 2 * c) / (SIZE - 2 * c), (h - 2 * c) / (SIZE - 2 * c))
        row = []
        for x0 in range(c + 1):
            hits = [q for i in range(n) for j in range(n) if (q := at(x0 + (i + .5) / n, y0 + (j + .5) / n * step))]
            cover = len(hits) / n / n
            # Menu_Key_Shadow's strength, 1 lower than the button. A sunk button has none.
            shadow = 0 if shine == "sunk" else 64 / 255 * blur(x0 + .5, pad, 20 * c) * blur(y0 + .5 * step, pad + SCALE, h - pad + SCALE)
            alpha = cover + shadow * (1 - cover)
            rgb = [sum(q[k] for q in hits) / n / n / alpha if alpha else 0 for k in range(3)]
            row.append((*(round(v) for v in rgb), round(255 * alpha)))
        half.append(row[:c] + [row[c]] * (SIZE - 2 * c) + row[:c][::-1])
    texture(name, SIZE, SIZE, half, MADE, folder="logos/jh/mvm/upgrades")


def field():
    """The credits' box: sunk into the title bar."""
    side, rows = 64, []
    for y in range(side):
        row = []
        for x in range(side):
            out = min(x, y, side - 1 - x, side - 1 - y)
            shade = 0.6 * max(0, 1 - (y - LINE) / (3 * SCALE)) ** 2
            row.append(EDGE if out < LINE else (*(round(v * (1 - shade)) for v in (22, 23, 18)), 255))
        rows.append(row)
    texture("field", side, side, rows, MADE, folder="logos/jh/mvm/upgrades")


def icons():
    for look, style in BUTTONS.items():
        button(look, 36, *style)
        if look.startswith("key"):
            button(f"{look}_24", 24, *style)
    field()
    for name, sign in (("buy", "+"), ("sell", "-")):
        key(f"{name}_enabled", sign, KEY_FACE, INK)
        key(f"{name}_selected", sign, HOVER_FACE, INK_HOVER, lamp=LAMP_DIM)
        key(f"{name}_disabled", sign, DIM_FACE, INK_DIM, raised=False)
    step_box("upgrade_unowned", (140, 143, 125, 255), (14, 15, 11, 255), (22, 23, 18, 255))
    step_box("upgrade_purchased", LAMP_ON_RGB, (75, 100, 32, 255), (75, 100, 32, 255))    # bought now, not accepted yet
    step_box("upgrade_owned", EDGE, (163, 203, 76, 255), (127, 168, 44, 255))


if __name__ == "__main__":
    lines = []
    block("HudUpgradePanel", {
        "ControlName": "EditablePanel", "XPos": 0, "YPos": 0, "ZPos": 1000, "Wide": "f0", "Tall": 480, "Visible": 0, "Enabled": 1,
        "settitlebarvisible": 0,
        # the first item tab is a tab's width after itempanel_xpos
        "itempanel_xpos": TABS_X, "itempanel_ypos": TABS_Y, "itempanel_xdelta": 0, "itempanel_ydelta": 0,
        "upgradebuypanel_xpos": WELL_X, "upgradebuypanel_ypos": BODY_Y, "upgradebuypanel_delta": 0}, lines,
        ("modelpanels_kv", {
            "ZPos": -2, "Wide": TAB_W, "Tall": TAB_H, "BGColor_Override": "Blank", "noitem_textcolor": "White",
            "PaintBackgroundType": 0, "PaintBorder": 0, "model_ypos": 4, "model_tall": 28, "model_wide": 44, "model_center_x": 1,
            "text_ypos": 60, "text_center": 1, "name_only": 1, "text_forcesize": 3,    # the name is below the panel, so it's hidden
            "itemmodelpanel": {"use_item_rendertarget": 0, "inventory_image_type": 1, "allow_rot": 0}}))
    block("BGGrayoutPanel", {"ControlName": "EditablePanel", "XPos": 0, "YPos": 0, "ZPos": -1, "Wide": "f0", "Tall": "f0", "Visible": 1,
                             "Enabled": 1, "ProportionalToParent": 1, "PaintBackground": 1, "PaintBackgroundType": 0,
                             "BGColor_Override": "TransparentLightBlack"}, lines)
    _write_panel(station(), 1, lines)
    block("TipPanel", {"ControlName": "EditablePanel", "XPos": 9999, "YPos": 9999, "Wide": 0, "Tall": 0, "Visible": 0, "Enabled": 0}, lines)
    write("HudUpgradePanel.res", "MVM UPGRADE STATION in the HUD Settings menu's style", lines)

    lines = []
    block("UpgradeBuyPanel", {"ControlName": "EditablePanel", "XPos": 0, "YPos": 0, "Wide": BUY_W, "Tall": BUY_H, "Visible": 1, "Enabled": 1,
                              "PaintBackground": 0, "upgradebutton_xpos": 41, "upgradebutton_ypos": 35}, lines,
          ("skilltreebuttons_kv", {"Wide": STEP, "Tall": STEP, "Image": "pve/upgrade_unowned", "ScaleImage": 1, "MouseInputEnabled": 0}))
    for c in upgrade().children:
        _write_panel(c, 1, lines)
    write("UpgradeBuyPanel.res", "AN UPGRADE in the MvM upgrade station (hudupgradepanel.res)", lines)
    icons()
