# The HUD Settings menu's preview (the mockup's Preview.svelte, HudScene.svelte and their parts). Used by
# build_settings_menu.py, which puts it in the preview column and logs its changes; it has no command line of its own.
#
# How it works in TF2 (tools/settings_menu.md has more):
# - The HUD pages show a HUD scene in a "Screen" box that stands for a 640 x 480 screen. Every part is placed in
#   fractions of its parent ("p" positions and sizes, ProportionalToParent), so zooming in on a section only moves and
#   resizes the Screen. jh_m_view does that, and shows and hides what only some sections show.
# - Text can't scale, so jh_m_view also sets each label's font: Preview_* fonts at each zoom's size. The Main and Mono
#   ones are in every font file (preview_fonts.py), so they follow the font settings after a restart, like the HUD.
# - Each setting's logged file (jh_m_<id>) also changes the preview: a setting's state is a function of its value, the
#   default's is written into the file, and every other option logs what differs from it. Where a section and a setting
#   both decide whether something shows, they're nested boxes (each log owns one), since two logs can't share a key.
#   The "nothing selected" notes are a box per setting, nested, so a note only shows when all of them agree.
# - Speedos and speedo bars use the old menu's preview materials (materials/vgui/logos/jh/custom/), which cycle sample
#   speeds through the colour ranges with proxies. They #base the same files as the HUD's speedo materials (static
#   colours, dynamic colours, rounding, Rainbow, which is a random walk that doesn't need real speeds), so they change
#   when Apply Changes reloads the materials, not on every click.
import math
import re
from pathlib import Path

import build_tempus_speedo as TS
import menu_controls
from menu_kit import C_MENU, C_TEXT, COLORS, HUD, IMG, Panel, box, image, label, text_width
from vtf import flipped as flipped_vmt, texture

SW, SH = 640, 480                # the HUD screen the scene stands for (HudScene.svelte)
PW, PH = 280, 210                # the preview, 4:3
FOLDER = "logos/jh/settings/preview"
PIMG = FOLDER + "/"
SPEEDO_IMG = "logos/jh/custom/speedos/"
BAR_IMG = "logos/jh/custom/barspeedos/"

# Preview.svelte's views: a HUD page's section -> (class, zoom, the screen height centred). Others show the overview.
HUD_PAGES = ("hud", "speedos", "crosshair")
VIEWS = {None: ("soldier", 1, 240), "fonts": ("soldier", 1.6, 330), "general": ("demoman", 1, 240),
         "casual": ("soldier", 1, 240), "jump": ("demoman", 1, 240), "jumpSoldier": ("soldier", 1, 240),
         "jumpDemoman": ("demoman", 1, 240), "soldier": ("soldier", 2, 300), "demoman": ("demoman", 2, 300),
         "bars": ("demoman", 2, 270), "tempusSpeedo": ("soldier", 1, 240), "xhair": ("soldier", 5, 240),
         "other": ("soldier", 1, 240)}    # a section with no view of its own: the overview, without the Tempus speedo
# TF2 Crosshair shows the overview (the user's choice: the menu can't read TF2's crosshair cvars, so there's nothing to
# zoom in on)
CROSSHAIR_VIEWS = ("xhair",)
# the speedo sections animate their speedos; everywhere else they're still (HudScene.svelte's isMoving)
MOVING_VIEWS = ("soldier", "demoman", "bars")
# Font heights. The HUD's own where it has one (ammo Ingame_Large 32, reserve and stickies Ingame_Medium 20, the
# Tempus panels' Default and HudHintText 10), else the mockup's CSS size x 1.14 (how the mockup's sizes relate to
# the HUD's), and Verdana's cell height (1.215 em) for the chat.
T_AMMO, T_RESERVE, T_CLOCK, T_SPEEDOBG, T_KEY, T_MONO, T_CHAT = 32, 20, 20, 18, 8, 10, 6 * 1.215
TEAM_H = {"Large": 26, "Small": 15}
MONO_ADVANCE = 4.8               # a mono character at the mockup's text-u-8 (0.6 em)
LINE = 9.4                       # the Tempus panels' and chat's line height (mono-lines, .chat)
BLACK_25, BLACK_40, BLACK_50 = "0 0 0 64", "0 0 0 102", "0 0 0 128"
WHITE = "255 255 255 255"


def view_key(pid, sid):
    """The view a page and open section show: ("hud", section, None with none open, or "other"), or (page, section) on the
    world pages."""
    if pid in HUD_PAGES:
        return "hud", sid if sid in VIEWS else "other"
    return pid, sid


def scale(vk):
    """Preview units per HUD unit in a view (a world page counts as the overview)."""
    return PW / SW * VIEWS[vk[1] if vk[0] == "hud" else None][1]


def cls_of(vk):
    return VIEWS[vk[1] if vk[0] == "hud" else None][0]


# ---------------------------------------------------------------------------------------------------------------------
# Panels in fractions of their parent
# ---------------------------------------------------------------------------------------------------------------------
def pf(f):
    """A fraction of the parent ("p" position or size). 5 places: under half a pixel on a 1400-unit screen at 1440p."""
    if abs(f) < 1e-9:
        return 0
    assert f > 0, f
    return "p" + f"{f:.5f}".rstrip("0").rstrip(".")


def frac(name, control, x, y, w, h, z, par=(SW, SH), **kw):
    pw, ph = par
    return Panel(name, control, pf(x / pw), pf(y / ph), pf(w / pw), pf(h / ph), z, MouseInputEnabled=0,
                 ProportionalToParent=1, **kw)


def pbox(name, x, y, w, h, z=1, par=(SW, SH), **kw):
    return frac(name, "EditablePanel", x, y, w, h, z, par, **kw)


def pfill(name, x, y, w, h, z, color, par=(SW, SH), **kw):
    return frac(name, "EditablePanel", x, y, w, h, z, par, PaintBackground=1, BGColor_Override=color, **kw)


def pimage(name, x, y, w, h, z, img, par=(SW, SH), **kw):
    return frac(name, "ImagePanel", x, y, w, h, z, par, Image=img, ScaleImage=1, **kw)


def plabel(name, x, y, w, h, z, text, color, align="west", par=(SW, SH), **kw):
    return frac(name, "CExLabel", x, y, w, h, z, par, LabelText=text, TextAlignment=align, FGColor=color, **kw)


def pline(name, x, y, length, z, across, par, color=WHITE):
    """A thin line (the mockup's 0.67 units, at least a pixel): one unit thick, which stays whole at every zoom, since a
    fraction of a small bar truncates to 0 pixels at 720p."""
    p = pfill(name, x, y, length if across else 1, 1 if across else length, z, color, par)
    p.keys["Tall" if across else "Wide"] = 1
    return p


def full(name, z=1, **kw):
    """A box filling its parent."""
    return Panel(name, "EditablePanel", 0, 0, "f0", "f0", z, MouseInputEnabled=0, **kw)


# ---------------------------------------------------------------------------------------------------------------------
# States: what a setting's value or the view changes
# ---------------------------------------------------------------------------------------------------------------------
_settings = {}      # setting id -> [fn(value) -> [(panel, key, value)]]
_views = []         # [fn(view key) -> [(panel, key, value)]]
_texts = []         # (label, font family, tall at zoom 1 in HUD units)
FONTS = set()       # (family, tall) used: Main, Mono, Chat and Glyph fonts, written by preview_fonts.py


def on(sid, fn):
    _settings.setdefault(sid, []).append(fn)


def on_view(fn):
    _views.append(fn)


def font(family, tall, s):
    t = max(1, round(tall * s))
    FONTS.add((family, t))
    return f"Preview_{family}_{t}"


def text(lbl, family, tall):
    _texts.append((lbl, family, tall))
    return lbl


def look(value, default):
    """A colour setting's value as a scheme colour: Default shows its default look."""
    return "m0re" + (default if value in ("Default", "Rainbow", "Disabled") else value)


def colour_name(value):
    return value.replace("bg-m0re-", "").capitalize() if value.startswith("bg-m0re-") else value


def option_values(s):
    if s["type"] == "toggle":
        return [True, False]
    if s["type"] == "color":
        return [*(s.get("extras") or []), *COLORS]
    if s.get("isStepped"):       # the Tempus speedo's position
        return [TS.value(v) for v in (TS.XS if s["id"] == "tempusSpeedoXoff" else range(101))]
    if s["type"] == "speedoToggles":
        return list(TS.SPAWN)
    return list(s["options"])


def default_value(s):
    if s.get("isStepped"):
        return "" if s["id"] == "tempusSpeedoXoff" else TS.value(TS.DEFAULT)      # x's default isn't one of its values
    return colour_name(s["default"]) if s["type"] == "color" else s["default"]


def _state(fns, value):
    st = {}
    for fn in fns:
        for p, k, v in fn(value):
            st[(id(p), k)] = (p, k, v)
    return st


def _resolve(fns, values, default):
    """Writes the default's state into the panels; returns value -> what differs from it."""
    base = _state(fns, default)
    for p, k, v in base.values():
        p.keys[k] = v
    out = {}
    for value in values:
        st = _state(fns, value)
        assert st.keys() == base.keys(), f"{value}: a state has to set the same keys for every value"
        out[value] = [c for key, c in st.items() if str(c[2]) != str(base[key][2])]
    return out


# ---------------------------------------------------------------------------------------------------------------------
# The HUD scene
# ---------------------------------------------------------------------------------------------------------------------
def _hud(screen, notes):
    """HudScene.svelte's parts, in the screen's 640 x 480 units."""
    def jump_only(p):
        """Hides a part in the Casual section, which shows the HUD in Casual Mode (_casual)."""
        on_view(lambda vk: [(p, "Visible", int(vk != ("hud", "casual")))])
    screen.add(pimage("Background", 0, 0, SW, SH, 0, PIMG + "background"))
    hud_view = lambda vk, *sids: vk[0] == "hud" and vk[1] in sids   # noqa: E731
    demo_view = lambda vk: vk[0] == "hud" and cls_of(vk) == "demoman"   # noqa: E731

    # Team Status, in the General section: the image's top 26 (Large) or 15 (Small) of 320 x 53.3 (it has a grey
    # background below). The textures are cropped to that, so each fills its panel.
    ts = pbox("TeamStatus", 160, 0, 320, TEAM_H["Large"], 2, visible=False)
    team = {style: pimage(style, 0, 0, 320, TEAM_H["Large"], 1, PIMG + f"team_{style.lower()}", par=(320, TEAM_H["Large"]))
            for style in TEAM_H}
    for img in team.values():
        img.keys["Tall"] = "f0"
    ts.add(*team.values())
    screen.add(ts)
    on_view(lambda vk: [(ts, "Visible", int(hud_view(vk, "general", "casual")))])
    on("teamStyle", lambda v: [(ts, "Tall", pf(TEAM_H[v] / SH))] +
                              [(img, "Visible", int(style == v)) for style, img in team.items()])

    # chat, 9 from the left, its bottom 361 (Top) or 91 (Bottom) above the screen's bottom
    grey, green, cyan = "209 213 219 255", "74 222 128 255", "0 255 255 255"   # gray-300, green-400, m0re-cyan
    lines = [[("Tempus | ", grey), ("jump_example", cyan), (" by ", WHITE), ("Mapper", green)],
             [("Tempus | ", grey), ("Solly", green), (" ", WHITE), ("T4", cyan), (" | Demo ", WHITE), ("T2", cyan)],
             [("Tempus | ", grey), ("HUD is now ", WHITE), ("shown", cyan)]]
    chat_w, chat_h = 200, 3 * LINE
    chat = pbox("Chat", 9, 480 - 361 - chat_h, chat_w, chat_h, 3)
    for i, spans in enumerate(lines):
        x = 0
        for j, (t, color) in enumerate(spans):
            w = verdana_width(t, 6)
            chat.add(text(plabel(f"L{i}_{j}", x, i * LINE, w + 4, LINE, 1, t, color, par=(chat_w, chat_h)), "Chat",
                          T_CHAT))
            x += w
    screen.add(chat)
    on("chatPosition", lambda v: [(chat, "YPos", pf((480 - (361 if v == "Top" else 91) - chat_h) / SH))])
    jump_only(chat)

    # the Tempus side panel: Middle Right is 140 from the bottom, the others 5 from the edges
    side_lines = ["9 min remaining", "", "::Soldier::", "", "Personal Record:", "01:30.00 (+00:30.00)", "",
                  "World Record:", "01:00.00 (Player)", "", "Spectator List:"]
    sw_, sh_ = max(map(len, side_lines)) * MONO_ADVANCE + 16, len(side_lines) * LINE + 16
    side = pbox("TempusSide", 0, 0, sw_, sh_, 3)
    side_bg = pfill("Bg", 0, 0, sw_, sh_, 0, BLACK_40, par=(sw_, sh_), PaintBackgroundType=2)
    side.add(side_bg)
    for i, t in enumerate(side_lines):
        if t == "::Soldier::":
            # a label per class, which the view shows: the console mangles the colons, so a log can't write the text
            for cls in ("soldier", "demoman"):
                lbl = text(plabel(f"Line{i}_{cls}", 8, 8 + i * LINE, sw_ - 16, LINE, 1, f"::{cls.capitalize()}::",
                                  WHITE, par=(sw_, sh_)), "Mono", T_MONO)
                side.add(lbl)
                on_view(lambda vk, lbl=lbl, cls=cls: [(lbl, "Visible", int(cls_of(vk) == cls))])
        elif t:
            side.add(text(plabel(f"Line{i}", 8, 8 + i * LINE, sw_ - 16, LINE, 1, t, WHITE, par=(sw_, sh_)), "Mono",
                          T_MONO))
    screen.add(side)
    jump_only(side)

    def side_state(v):
        row, col = v.split(" ")
        x = 5 if col == "Left" else SW - 5 - sw_
        y = {"Top": 5, "Middle": SH - 140 - sh_, "Bottom": SH - 5 - sh_}[row]
        return [(side, "XPos", pf(x / SW)), (side, "YPos", pf(y / SH))]
    on("tempusPosition", side_state)

    # the Tempus centre panel, 12 from the bottom
    centre_lines = ["00:37.76", "", "[Map]", "", "Linear Mode"]
    cw, chh = max(map(len, centre_lines)) * MONO_ADVANCE + 14, len(centre_lines) * LINE + 14
    centre = pbox("TempusCentre", 320 - cw / 2, SH - 12 - chh, cw, chh, 3)
    centre_bg = pfill("Bg", 0, 0, cw, chh, 0, BLACK_40, par=(cw, chh), PaintBackgroundType=2)
    centre.add(centre_bg)
    for i, t in enumerate(centre_lines):
        if t:
            centre.add(text(plabel(f"Line{i}", 7, 7 + i * LINE, cw - 14, LINE, 1, t, WHITE, "center", par=(cw, chh)),
                            "Mono", T_MONO))
    screen.add(centre)
    jump_only(centre)
    on("tempusBackground", lambda v: [(side_bg, "Visible", int(v)), (centre_bg, "Visible", int(v))])

    # the Tempus plugin's speedo, in its own section and the overview, in CenterPrintText like the real one (it's in the font
    # files, so it follows Main Font), 3 below the top of the background (tempusspeedobg_base.res). With Auto enable
    # speedos on spawn it shows the picked ones. Without it, its own section shows as many as the Height fits and the
    # overview shows none, as in the game. The speeds are one label, so each font's own line height spaces them. Its
    # text is a JH_Speedo_* token in resource/chat_english.txt, which has the line breaks: a log can't write those or
    # spaces, but it can write the token's name, so Speedo Suffix swaps it for the one with u/s.
    ts_view = full("TempusSpeedo", 3)
    screen.add(ts_view)
    on_view(lambda vk: [(ts_view, "Visible", int(hud_view(vk, None, "tempusSpeedo")))])
    # the background: a group per height, as each stops at the bottom of the screen at its own position
    ts_bg = full("Bg", 1)
    ts_view.add(ts_bg)
    on("tempusSpeedoBg", lambda v: [(ts_bg, "Visible", int(v))])
    ts_bgs = {}
    for n, tall in TS.BG_TALL.items():
        ts_bgs[n] = pfill(f"Fill{n}", 280, 319, 80, tall, 1, "TransparentBlack", PaintBackgroundType=2)
        ts_bg.add(ts_bgs[n])
        on("tempusSpeedoLines", lambda v, n=n: [(ts_bgs[n], "Visible", int(v.startswith(str(n))))])
    # the text: a box per number of speeds, at its position, so moving it logs one key each
    ts_text, ts_texts = {}, []
    for n in TS.BG_TALL:
        ts_text[n] = pbox(f"Text{n}", 280 + TS.BG_PAD, 322, 120, 24 * n, 2)
        ts_view.add(ts_text[n])

    def ts_label(parent, letters):
        """The speeds for letters, twice: Additive Color needs its own font, and jh_m_view already sets each label's."""
        pair = [text(Panel(name, "CExLabel", 0, 0, "f0", "f0", 1, MouseInputEnabled=0,
                           FGColor=TS.DEFAULT_COLOR), family, T_SPEEDOBG)
                for name, family in (("Speeds", "Center"), ("SpeedsAdd", "CenterAdd"))]
        parent.add(*pair)
        ts_texts.append(pair)
        # Center centers each line. Elsewhere they're left aligned, and H on its own, which has no "H:", starts 9 further in
        # (measured in-game). That's in the preview's units, as both views that show it are at zoom 1.
        indent = round(9 * PW / SW) if letters == "H" else 0
        on("tempusSpeedoXoff", lambda v: [(t, k, x) for t in pair for k, x in zip(
            ("TextAlignment", "Wrap", "CenterWrap", "XPos"),
            ("north", 0, 1, 0) if v == "Center" else ("north-west", 1, 0, indent))])
        on("tempusSpeedoSuffix", lambda v: [(t, "LabelText", f"#JH_Speedo_{letters}{'_Suffix' if v else ''}") for t in pair])

    for n in TS.BG_TALL:
        auto_on, auto_off, section = full("AutoOn", 1), full("AutoOff", 1), full("Section", 1)
        on("tempusSpeedoAuto", lambda v, a=auto_on, b=auto_off: [(a, "Visible", int(v)), (b, "Visible", int(not v))])
        for letters in (s for s in TS.SPAWN if len(s) == n):
            shown = full(f"Set{letters}", 1)
            ts_label(shown, letters)
            auto_on.add(shown)
            on("tempusSpeedoSpawn", lambda v, shown=shown, letters=letters: [(shown, "Visible", int(v == letters))])
        by_height = full("Height", 1)
        ts_label(by_height, "HVA"[:n])
        on("tempusSpeedoLines", lambda v, by_height=by_height, n=n: [(by_height, "Visible", int(v.startswith(str(n))))])
        on_view(lambda vk, section=section: [(section, "Visible", int(hud_view(vk, "tempusSpeedo")))])
        ts_text[n].add(auto_on, auto_off.add(section.add(by_height)))

    def ts_position(v):
        at = {n: TS.bg_top(round(float(v) * 100), n) for n in TS.BG_TALL}
        return [c for n, y in at.items() for c in (
            (ts_bgs[n], "YPos", pf(y / SH)), (ts_text[n], "YPos", pf((y + 3) / SH)))]
    on("tempusSpeedoYoff", ts_position)

    def ts_across(v):
        left = 280 if v in ("", "Center") else min(max(280 + (float(v) - TS.DEFAULT_X) * SW, 0), SW - 80)
        text_left = left - 20 if v == "Center" else left + TS.BG_PAD     # its box is 120 wide, the background 80
        return [c for n in TS.BG_TALL for c in ((ts_bgs[n], "XPos", pf(left / SW)), (ts_text[n], "XPos", pf(text_left / SW)))]
    on("tempusSpeedoXoff", ts_across)
    on("tempusSpeedoAdditive", lambda v: [c for t in ts_texts for c in ((t[0], "Visible", int(not v)), (t[1], "Visible", int(v)))])
    on("tempusSpeedoColor", lambda v: [
        (t, "FGColor", TS.DEFAULT_COLOR if v == "Default" else look(v, "White"))      # Rainbow shows white
        for pair in ts_texts for t in pair])
    on("tempusSpeedoRounded", lambda v: [(b, "PaintBackgroundType", 2 if v else 0) for b in ts_bgs.values()])
    on("tempusSpeedoOpacity", lambda v: [(b, "BGColor_Override", v) for b in ts_bgs.values()])

    # TF2's crosshair, while the HUD's is off (not in the crosshair sections). Always the default style and size: the
    # menu can't read TF2's crosshair cvars.
    tfx = pbox("TfCrosshair", 304, 224, 32, 32, 6)
    tfx_img = pimage("Image", 0, 0, 32, 32, 1, PIMG + "tf_crosshair", par=(32, 32))
    tfx.add(tfx_img)
    screen.add(tfx)
    on_view(lambda vk: [(tfx, "Visible", int(not hud_view(vk, *CROSSHAIR_VIEWS)))])
    on("xhairVisible", lambda v: [(tfx_img, "Visible", int(not v))])

    _crosshair(screen, notes)
    _damage(screen)
    for cls in ("soldier", "demoman"):
        _speedos(screen, notes, cls)

    # ammo, centred 346 from the top: the clip, then the reserve 5 after it (its margin stays with Clip Only)
    wa, wr = text_width("8", "Bold", T_AMMO), text_width("24", "Bold", T_RESERVE)
    ammo = text(plabel("Ammo", 0, 346 - 20, 40, 40, 4, "4", WHITE, "east"), "Main", T_AMMO)
    reserve = text(plabel("Reserve", 0, 346 - 13, 40, 26, 4, "20", WHITE), "Main", T_RESERVE)
    ammo_view = pbox("JumpAmmo", 0, 0, SW, SH, 4)
    ammo_view.add(ammo, reserve)
    screen.add(ammo_view)
    jump_only(ammo_view)
    on_view(lambda vk: [(ammo, "LabelText", 4 if cls_of(vk) == "soldier" else 8),
                        (reserve, "LabelText", 20 if cls_of(vk) == "soldier" else 24)])

    def ammo_state(v):
        left = 320 - (wa + 5 + (wr if v == "Clip & Reserve" else 0)) / 2
        return [(ammo, "XPos", pf((left + wa - 40) / SW)), (reserve, "XPos", pf((left + wa + 5) / SW)),
                (reserve, "Visible", int(v == "Clip & Reserve"))]
    on("ammoStyle", ammo_state)

    # stickies out, in the Jump Demoman section, centred 372 from the top (its mr-5 moves it 2.5 left)
    sticky_view = pbox("Stickies", 0, 0, SW, SH, 4)
    sticky = text(plabel("Count", 317.5 - 20, 372 - 13, 40, 26, 1, "3", WHITE, "center"), "Main", T_RESERVE)
    sticky_view.add(sticky)
    screen.add(sticky_view)
    on_view(lambda vk: [(sticky_view, "Visible", int(hud_view(vk, "jumpDemoman")))])
    on("stickyCount", lambda v: [(sticky, "Visible", int(v))])
    # shown as while a sticky arms, like the sticky timer below
    on("stickyArmColor", lambda v: [(sticky, "FGColor", look(v, "Grey"))])

    # Demoman's charge meter: 140 x 4 at 250, 359, a third full in General and the Jump sections, with the markers
    # (siblings, not children of a painted panel: children of the painted background came out thinner in-game)
    charge_view = pbox("Charge", 0, 0, SW, SH, 3)
    charge_show = full("Show", 1)
    charge = pbox("Bar", 250, 359, 140, 4, 1)
    charge_fill = pfill("Fill", 0, 0, 140 / 3, 4, 1, WHITE, par=(140, 4))
    # the markers are siblings too (in a box of their own they came out misplaced), 1 unit wide like the HUD's
    markers = [pline(f"M{i}", mx, 0, 4, 2, False, (140, 4), BLACK_25 if i % 2 else "174 178 178 255")
               for i, mx in enumerate([0, 18, 35, 52, 70, 87, 105, 122, 139])]
    charge.add(pfill("Bg", 0, 0, 140, 4, 0, BLACK_25, par=(140, 4)), charge_fill, *markers)
    charge_show.add(charge)
    charge_view.add(charge_show)
    screen.add(charge_view)
    on_view(lambda vk: [(charge_view, "Visible", int(demo_view(vk))),
                        (charge_fill, "Visible", int(hud_view(vk, "general", "jump", "jumpDemoman")))])
    on("stickyChargeBar", lambda v: [(charge_show, "Visible", int(v))])
    on("chargeMarkers", lambda v: [(m, "Visible", int(v)) for m in markers])

    # the rocket and sticky timers (rockettimer_base.res, stickytimer_base.res), only in Jump Soldier and Jump Demoman, 60% and
    # 30% full: 22 x 2 at 309, 253, or Vertical's 2 x 22 at 333, 229 (custom/<timer>/vertical.res), which fills upwards
    for panel, sid, section, full_part in (("RocketTimer", "rocketTimer", "jumpSoldier", 0.6),
                                           ("StickyTimer", "stickyTimer", "jumpDemoman", 0.3)):
        timer_view = pbox(panel, 0, 0, SW, SH, 3)
        timer_show = full("Show", 1)
        timer_fills, timer_lines = [], []
        for name, style, x, y, w, h in (("Bar", "Horizontal", 309, 253, 22, 2),
                                        ("BarV", "Vertical", 333, 229, 2, 22)):
            bar, par, across = pbox(name, x, y, w, h, 1), (w, h), style == "Vertical"
            fill_box = (0, h * (1 - full_part), w, h * full_part) if across else (0, 0, w * full_part, h)
            fill_ = pfill("Fill", *fill_box, 1, "m0reBlue", par=par)
            ends = [pline("Start", 0, 0, 2, 2, across, par, "m0reWhite"),
                    pline("End", 0 if across else w - 1, h - 1 if across else 0, 2, 2, across, par, "m0reWhite")]
            bar.add(pfill("Bg", 0, 0, w, h, 0, BLACK_40, par=par), fill_, *ends)
            timer_show.add(bar)
            timer_fills.append(fill_)
            timer_lines += ends
            on(f"{sid}Style", lambda v, bar=bar, style=style: [(bar, "Visible", int(v == style))])
        timer_view.add(timer_show)
        screen.add(timer_view)
        on_view(lambda vk, view=timer_view, section=section: [(view, "Visible", int(hud_view(vk, section)))])
        on(sid, lambda v, show=timer_show: [(show, "Visible", int(v))])
        on(f"{sid}Color", lambda v, fills=timer_fills: [(p, "BGColor_Override", look(v, "Blue")) for p in fills])
        on(f"{sid}Outline", lambda v, lines=timer_lines: [(p, "BGColor_Override", look(v, "White")) for p in lines])

    # the pipe timer, 86% full in the Jump Demoman section. Separate Bar: 91 x 4 at 275, 303. Crosshair Bar: 22 x 2 at
    # 309, 257, 4 below the sticky timer. Charge Bar isn't shown
    pipe_view = pbox("Pipe", 0, 0, SW, SH, 3)
    pipe_show = full("Show", 1)
    pipe = pbox("Bar", 275, 303, 91, 4, 1)
    pipe_jump = pbox("Jump", 0, 0, 91, 4, 1, par=(91, 4))
    pipe_fill = pfill("Fill", 0, 0, 91 * 0.86, 4, 1, "m0reBlue", par=(91, 4))
    pipe_jump.add(pipe_fill)
    pipe.add(pfill("Bg", 0, 0, 91, 4, 0, BLACK_25, par=(91, 4)), pipe_jump)
    pipe_xhair_view = full("CrosshairView", 1)
    pipe_xhair = pbox("CrosshairBar", 309, 257, 22, 2, 1)
    pipe_xhair_fill = pfill("Fill", 0, 0, 22 * 0.86, 2, 1, "m0reBlue", par=(22, 2))
    pipe_lines = [pline("Start", 0, 0, 2, 2, False, (22, 2), "m0reWhite"),
                  pline("End", 21, 0, 2, 2, False, (22, 2), "m0reWhite")]
    pipe_xhair.add(pfill("Bg", 0, 0, 22, 2, 0, BLACK_40, par=(22, 2)), pipe_xhair_fill, *pipe_lines)
    pipe_xhair_view.add(pipe_xhair)
    pipe_show.add(pipe, pipe_xhair_view)
    pipe_view.add(pipe_show)
    screen.add(pipe_view)
    on_view(lambda vk: [(pipe_view, "Visible", int(demo_view(vk))), (pipe_jump, "Visible", int(hud_view(vk, "jumpDemoman"))),
                        (pipe_xhair_view, "Visible", int(hud_view(vk, "jumpDemoman")))])
    on("pipeTimer", lambda v: [(pipe_show, "Visible", int(v))])
    on("pipeStyle", lambda v: [(pipe, "Visible", int(v == "Separate Bar")),
                               (pipe_xhair, "Visible", int(v == "Crosshair Bar"))])
    on("pipeColor", lambda v: [(p, "BGColor_Override", look(v, "Blue")) for p in (pipe_fill, pipe_xhair_fill)])
    on("pipeOutline", lambda v: [(p, "BGColor_Override", look(v, "White")) for p in pipe_lines])

    jump_only(_input_display(screen, hud_view))
    _bars(screen, notes)
    _casual(screen)


def _casual(screen):
    """CasualHud.svelte: what the Casual section shows instead of the jump parts. The "current" layout in the mockup's
    hudLayouts.ts, on a 640-wide screen: health, and always the reserve ammo. The crosshair and Team Status are _hud's."""
    view = pbox("Casual", 0, 0, SW, SH, 4)
    screen.add(view)
    on_view(lambda vk: [(view, "Visible", int(vk == ("hud", "casual")))])

    names = [("Soldier", "HUDRedTeamSolid"), ("Demoman", "HUDBlueTeamSolid")]
    chat_w, chat_h = 200, 2 * LINE
    chat = pbox("CasualChat", 9, 480 - 361 - chat_h, chat_w, chat_h, 1)
    for i, (name, color) in enumerate(names):
        w = verdana_width(name, 6)
        chat.add(text(plabel(f"Name{i}", 0, i * LINE, w + 4, LINE, 1, name, color, par=(chat_w, chat_h)), "Chat", T_CHAT),
                 text(plabel(f"Text{i}", w, i * LINE, chat_w - w, LINE, 1, " : chat message", WHITE, par=(chat_w, chat_h)),
                      "Chat", T_CHAT))
    view.add(chat)
    on("chatPosition", lambda v: [(chat, "YPos", pf((480 - (361 if v == "Top" else 91) - chat_h) / SH))])

    # the kill feed: 12 from the right, 24 from the top, 12-tall lines
    for i, (killer, victim) in enumerate((("Soldier", "Scout"), ("Demoman", "Medic"))):
        wk, wa, wv = (text_width(t, "Bold", 10) + 2 for t in (killer, ">", victim))
        w = 4 + wk + 6 + wa + 6 + wv + 4
        line = pbox(f"Kill{i}", SW - 12 - w, 24 + 12 * i, w, 12, 1)
        line.add(pfill("Bg", 0, 0, w, 12, 0, BLACK_40, par=(w, 12)))
        for name, x, t, tw, color in (("Killer", 4, killer, wk, "HUDBlueTeamSolid"), ("Arrow", 10 + wk, ">", wa, WHITE),
                                      ("Victim", 16 + wk + wa, victim, wv, "HUDRedTeamSolid")):
            line.add(text(plabel(name, x, 0, tw + 4, 12, 1, t, color, par=(w, 12)), "Main", 10))
        view.add(line)

    # damage and healing numbers, which float above whoever was hit or healed. A label per edge, since Size sets the font.
    # Always shown: the menu can't read their cvars.
    s = PW / SW * VIEWS["casual"][1]
    numbers = {}     # edge -> its labels
    for name, x, t in (("Damage", 345, "-85"), ("Healing", 255, "+25")):
        b = pbox(f"{name}Number", x, 190 - 25, 90, 50, 2)
        for edge in ("None", "Outline", "Shadow"):
            lbl = plabel(edge, 0, 0, 90, 50, 1, t, WHITE, par=(90, 50))
            b.add(lbl)
            numbers.setdefault(edge, {})[name] = lbl
        view.add(b)
    on("damageEdge", lambda v: [(l, "Visible", int(edge == v)) for edge, ls in numbers.items() for l in ls.values()])
    on("damageSize", lambda v: [(l, "Font", font(f"Damage{edge}", int(v), s)) for edge, ls in numbers.items() for l in ls.values()])
    on("damageNumberColor", lambda v: [(ls["Damage"], "FGColor", look(v, "Red")) for ls in numbers.values()])
    on("healingColor", lambda v: [(ls["Healing"], "FGColor", "Heal_Numbers" if v == "Default" else look(v, "Green"))
                                  for ls in numbers.values()])

    # health's and the reserve's left edges, and the clip's right edge
    for name, x, t, align, tall in (("Health", 248.5, "200", "west", T_AMMO), ("Clip", 361 - 80, "4", "east", T_AMMO),
                                    ("Reserve", 371, "20", "west", T_RESERVE)):
        view.add(text(plabel(name, x, 346 - 20, 80, 40, 1, t, WHITE, align), "Main", tall))

    # the control points
    for i, color in enumerate(("90 122 143 255",) * 2 + ("174 178 178 255",) + ("189 59 61 255",) * 2):
        view.add(pfill(f"Point{i}", 250 + i * 29, 451, 24, 24, 1, color))


def _crosshair(screen, notes):
    """The HUD's crosshair (Crosshair.svelte). Its font sets its size, so each zoom has its own copy (Glyph fonts at that
    zoom's sizes), shown by the view. The Crosshair section shows one crosshair with the flash and hitmarker blinking
    over it (scripts/animations/hudanimations_settings.txt)."""
    groups = {"a": [None, "other", "tempusSpeedo", "general", "casual", "jump", "jumpSoldier", "jumpDemoman"], "b": ["fonts"], "c": ["soldier", "demoman", "bars"], "x": ["xhair"]}
    glyphs = []     # (label, role, scale)
    for g, views in groups.items():
        gb = pbox(f"Crosshair_{g}", 0, 0, SW, SH, 7)
        on_view(lambda vk, gb=gb, views=views: [(gb, "Visible", int(vk[0] == "hud" and vk[1] in views))])
        s = PW / SW * VIEWS[views[0]][1]
        if g != "x":
            lbl = plabel("Glyph", 0, 0, SW, SH, 1, "I", "m0reWhite", "center")
            gb.add(lbl)
            glyphs.append((lbl, "xhair", s))
        else:
            # Two crosshairs, stacked 22 units above and below the centre (two size-32 glyphs don't touch, and both
            # stay inside the 96 units the 5x zoom shows): the static crosshair on top, and below it the one the flash
            # and hitmarker blink over (scripts/animations/hudanimations_settings.txt). With Flash and Hitmarker both
            # off, the lower one hides and the static one moves to the centre.
            # A box shows by one setting, so "flash or hit on" is two branches: flash on, or flash off and hit on;
            # each holds its own copy of the static and resting crosshairs. The flash and hitmarker stay single panels
            # (animations find them by name in MainMenuOverride) and hide by their own settings.
            def xlabel(name, y, z, role, parent):
                lbl = plabel(name, 280, y, 80, 80, z, "I", "m0reWhite", "center")
                lbl.keys["XPos"] = "cs-0.5"     # centred exactly (a p position truncates)
                parent.add(lbl)
                glyphs.append((lbl, role, s))

            up, down, centre = 200 - 22, 200 + 22, 200      # label tops (80 tall, centred on 218 / 262 / 240)
            flash_on, flash_off = full("If_flashOn", 1), full("If_flashOff", 1)
            hit_on, hit_off = full("If_hitOn", 1), full("If_hitOff", 1)
            on("flashVisible", lambda v: [(flash_on, "Visible", int(bool(v))), (flash_off, "Visible", int(not v))])
            on("hitVisible", lambda v: [(hit_on, "Visible", int(bool(v))), (hit_off, "Visible", int(not v))])
            for box_, tag in ((flash_on, "A"), (hit_on, "B")):
                xlabel(f"Static{tag}", up, 1, "xhair", box_)
                xlabel(f"Rest{tag}", down, 1, "xhair", box_)
            xlabel("StaticC", centre, 1, "xhair", hit_off)
            flash_off.add(hit_on), flash_off.add(hit_off)
            gb.add(flash_on), gb.add(flash_off)
            xlabel("PreviewXhairFlash", down, 2, "flash", gb)
            xlabel("PreviewXhairHit", down, 3, "hit", gb)
        screen.add(gb)
    by_role = lambda *roles: [(l, s) for l, r, s in glyphs if r in roles]   # noqa: E731
    on("xhairVisible", lambda v: [(l, "Visible", int(v)) for l, s in by_role("xhair")])
    on("flashVisible", lambda v: [(l, "Visible", int(v)) for l, s in by_role("flash")])
    on("hitVisible", lambda v: [(l, "Visible", int(v)) for l, s in by_role("hit")])
    on("xhairStyle", lambda v: [(l, "LabelText", v) for l, s in by_role("xhair", "flash")])
    on("hitStyle", lambda v: [(l, "LabelText", v) for l, s in by_role("hit")])
    on("xhairSize", lambda v: [(l, "Font", font("Glyph", int(v), s)) for l, s in by_role("xhair", "flash")])
    on("hitSize", lambda v: [(l, "Font", font("Glyph", int(v), s)) for l, s in by_role("hit")])
    on("xhairColor", lambda v: [(l, "FGColor", look(v, "White")) for l, s in by_role("xhair")])
    on("flashColor", lambda v: [(l, "FGColor", look(v, "Red")) for l, s in by_role("flash")])
    on("hitColor", lambda v: [(l, "FGColor", look(v, "White")) for l, s in by_role("hit")])

    # "The HUD crosshair is disabled": one box per setting, nested, each shown while its setting is off
    nest = _note_nest(notes, "XhairOff", "The HUD crosshair is disabled", ("hud", "xhair"),
                      [("xhairVisible", lambda v: not v), ("flashVisible", lambda v: not v),
                       ("hitVisible", lambda v: not v)])
    return nest


# the damage indicator's shape (HudScene.svelte's .damage): 13 wide at its far end, 70% of that near the crosshair, from
# 53 to 104 above the middle, turned 40 degrees clockwise. Fades out towards the far end, at 75%.
DAMAGE_ANGLE = 40


def _damage_corners():
    pts = [(-6.5, -104), (6.5, -104), (6.5 * 0.7, -53), (-6.5 * 0.7, -53)]
    a = math.radians(DAMAGE_ANGLE)
    return [(x * math.cos(a) - y * math.sin(a), x * math.sin(a) + y * math.cos(a)) for x, y in pts]


def _damage_box():
    pts = _damage_corners()
    x0, x1 = min(p[0] for p in pts), max(p[0] for p in pts)
    y0, y1 = min(p[1] for p in pts), max(p[1] for p in pts)
    side = max(x1 - x0, y1 - y0)
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    return cx - side / 2, cy - side / 2, side


def _damage(screen):
    bx, by, side = _damage_box()
    view = pbox("Damage", 320 + bx, 240 + by, side, side, 4)
    img = pimage("Image", 0, 0, side, side, 1, PIMG + "damage", par=(side, side), drawcolor="m0reRed")
    rainbow = pimage("Rainbow", 0, 0, side, side, 1, PIMG + "damage_rainbow", par=(side, side))
    view.add(img, rainbow)
    screen.add(view)
    on_view(lambda vk: [(view, "Visible", int(vk == ("hud", "jump")))])
    on("damageColor", lambda v: [(img, "drawcolor", look(v, "Red")),
                                 (img, "Visible", int(v not in ("Rainbow", "Disabled"))),
                                 (rainbow, "Visible", int(v == "Rainbow"))])


SPEEDO_TYPES = {"Horizontal Speedo": "hspeedo", "Vertical Speedo": "vspeedo", "Absolute Speedo": "aspeedo",
                "Heighto": "heighto"}
SPEEDO_SIZES = {"Small": 52, "Medium": 72, "Large": 84}


def _speedo_material(cls, kind):
    t = SPEEDO_TYPES[kind]
    return SPEEDO_IMG + (t if t == "heighto" else f"{t}_{'sol' if cls == 'soldier' else 'demo'}")


def _speedos(screen, notes, cls):
    """SpeedoStack.svelte: the class's slots, 18 tall and 72 wide at Medium, centred 54 below the middle (the HUD's
    speedos panel). Each slot holds every speedo it can show, the picked one shown, as CTFImagePanels like the HUD's.
    Hidden in the Tempus Speedo section, so only the plugin's speedo shows there.
    Two copies: still (the 4th sample speed, d_l_still) and moving, which only the speedo sections show. The shadows
    are s_l / s_r, which #base the HUD's shadow style files (Blur's blurred digits, offset 0; Offset's sharp ones, 1 down
    and right), in Main_Shadow like the HUD's."""
    rows = 4 if cls == "soldier" else 3
    kinds = [k for k in SPEEDO_TYPES if cls == "soldier" or k != "Heighto"]
    stacks, shadow_boxes, slot_kinds = [], [], {n: [] for n in range(1, rows + 1)}
    for moving in (False, True):
        view = pbox(f"Speedos_{cls}" + ("_moving" if moving else ""), 0, 0, SW, SH, 5)
        stack = pbox("Stack", 0, 0, 72, rows * 18, 1)
        still = "" if moving else "_still"
        for n in range(1, rows + 1):
            # like the HUD's slots (slot_1_base.res): the row is f0 wide and everything in it f0, so only the stack's
            # own size is a fraction of the screen. Nested p boxes truncated differently at each resolution, moving
            # the digits off the crosshair.
            slot = Panel(f"Slot{n}", "EditablePanel", 0, pf((n - 1) / rows), "f0", pf(1 / rows), 1, MouseInputEnabled=0,
                         ProportionalToParent=1)
            digits = full("Digits", 2, ProportionalToParent=1)
            shadows = full("Shadows", 1, ProportionalToParent=1)
            shown = {}
            for kind in kinds:
                mat = _speedo_material(cls, kind)
                name = SPEEDO_TYPES[kind]
                d = full(name, 1, ProportionalToParent=1)
                s = full(name, 1, ProportionalToParent=1)
                for side in ("l", "r"):
                    d.add(Panel(f"d_{side}", "CTFImagePanel", 0, 0, "f0", "f0", 1, MouseInputEnabled=0,
                                ProportionalToParent=1, image=f"{mat}/d_{side}{still}"))
                    # image panels apply Alpha twice: 226 x 226 / 255 = 200, Main_Shadow_Transparent (slot_1_base.res)
                    s.add(Panel(f"d_{side}", "CTFImagePanel", 0, 0, "f0", "f0", 1, MouseInputEnabled=0,
                                ProportionalToParent=1, image=f"{mat}/s_{side}{still}", drawcolor="Main_Shadow",
                                Alpha=226))
                digits.add(d)
                shadows.add(s)
                shown[kind] = (d, s)
            slot.add(digits, shadows)
            stack.add(slot)
            shadow_boxes.append(shadows)
            slot_kinds[n].append(shown)
        view.add(stack)
        screen.add(view)
        stacks.append(stack)
        on_view(lambda vk, view=view, moving=moving: [(view, "Visible", int(
            vk[0] == "hud" and cls_of(vk) == cls and vk[1] not in ("bars", "tempusSpeedo", "casual", *CROSSHAIR_VIEWS)
            and (vk[1] in MOVING_VIEWS) == moving))])
    for n, copies in slot_kinds.items():
        on(f"{cls}{n}", lambda v, copies=copies: [(p, "Visible", int(k == v)) for shown in copies
                                                  for k, ds in shown.items() for p in ds])

    def size_state(v):
        w = SPEEDO_SIZES[v]
        h = rows * 18 * w / 72
        # centred with cs-0.5 like the HUD's speedos: a p position truncates, which left them a few pixels left
        return [c for st in stacks for c in ((st, "XPos", "cs-0.5"), (st, "YPos", pf((294 - h / 2) / SH)),
                                             (st, "Wide", pf(w / SW)), (st, "Tall", pf(h / SH)))]
    on(f"{cls}Size", size_state)
    on(f"{cls}Shadows", lambda v: [(s, "Visible", int(v)) for s in shadow_boxes])
    # Blur's digits have their offset built in (speedo_blur.res puts the shadows at 0 0); Offset moves them 1 unit.
    # Disabled clears Main_Shadow in the scheme, so it shows after a restart, like the HUD's.
    on("shadowStyle", lambda v: [c for s in shadow_boxes for c in (
        (s, "XPos", 0 if v == "Blur" else pf(1 / 72)), (s, "YPos", 0 if v == "Blur" else pf(1 / 18)))])
    _note_nest(notes, f"{cls.capitalize()}None", f"No {cls.capitalize()} speedos selected", ("hud", cls),
               [(f"{cls}{n}", lambda v: v == "None") for n in range(1, rows + 1)])


def _skeys_keys():
    """The HUD's input display keys, read from resource/ui/skeys_base.res so the preview can't drift from it: per key its
    position and size in the pad, rounded corner mask, label (shown or not) and arrow image."""
    src = (HUD / "resource/ui/skeys_base.res").read_text(encoding="utf-8")
    keys = []
    for m in re.finditer(r'"KeyPress_(\w+)_Container"\s*\{(.*?)\n\s{8}\}', src, re.S):
        body = m.group(2)
        top = body.split("{", 1)[0]     # the container's own keys, before its children

        def get(key, text=top):
            v = re.search(r'"%s"\s+"([^"]*)"' % key, text, re.I)
            return v.group(1) if v else None
        label = re.search(r'"Name\w*"\s*\{(.*?)\}', body, re.S).group(1)
        keys.append({"name": m.group(1), "x": get("xpos"), "y": get("ypos"), "w": get("wide"), "h": get("tall"),
                     "corners": get("roundedcorners"), "text": get("LabelText", label),
                     "text_shown": get("Visible", label) == "1", "image": get("Image", body)})
    assert len(keys) == 8, keys
    return keys


def _input_display(screen, hud_view):
    """The HUD's input display (resource/ui/skeys_base.res, read at build time): 90 square at Medium (70, 110), 5 from
    its corner, keys placed in it like the HUD's (p sizes, cs-0.5 / rs1 positions, f0 children, rounded outer corners
    by corner mask). Forward and right light up in the Jump section. The pad is pinned to its corner of a box 5 in from
    the screen's edges (rs1: flush right or bottom, whatever its size)."""
    area = pbox("Input", 5, 5, SW - 10, SH - 10, 4)
    pad = Panel("Pad", "EditablePanel", "rs1", "rs1", pf(90 / (SW - 10)), pf(90 / (SH - 10)), 1, MouseInputEnabled=0,
                ProportionalToParent=1)
    lit = []
    for k in _skeys_keys():
        rounded = {"PaintBackgroundType": 2, "roundedcorners": k["corners"]} if k["corners"] else {}
        key = Panel(k["name"], "EditablePanel", k["x"], k["y"], k["w"], k["h"], 1, MouseInputEnabled=0,
                    ProportionalToParent=1, PaintBackground=1, BGColor_Override="TransparentLightBlack", **rounded)
        if k["name"] in ("Forward", "Right"):
            # view: Visible, setting: colour (one panel: they set different keys)
            press = Panel("Press", "EditablePanel", 0, 0, "f0", "f0", 0, visible=False, MouseInputEnabled=0,
                          ProportionalToParent=1, PaintBackground=1, BGColor_Override="m0reWhite", **rounded)
            key.add(press)
            lit.append(press)
        if k["image"]:
            key.add(Panel("Icon", "ImagePanel", "cs-0.5", "cs-0.5", "p0.5", "p0.5", 1, MouseInputEnabled=0,
                          ProportionalToParent=1, Image=k["image"], ScaleImage=1, DrawColor="Black"))
        pad.add(key)
        if k["text_shown"]:
            # Ingame_Small: the main font at 8, whatever the pad's size (the view sets the zoom's copy). A sibling with
            # the key's own position and size: an f0 label inside the p-sized key wasn't drawn in-game
            pad.add(text(Panel(f"{k['name']}_Text", "CExLabel", k["x"], k["y"], k["w"], k["h"], 2,
                               MouseInputEnabled=0, ProportionalToParent=1, LabelText=k["text"],
                               TextAlignment="center", FGColor="TransparentBlack"), "Main", T_KEY))
    area.add(pad)
    screen.add(area)
    on_view(lambda vk: [(p, "Visible", int(hud_view(vk, "jump"))) for p in lit])
    on("inputColor", lambda v: [(p, "BGColor_Override", look(v, "White")) for p in lit])
    on("inputPosition", lambda v: [(pad, "XPos", 0 if v.endswith("Left") else "rs1"),
                                   (pad, "YPos", 0 if v.startswith("Top") else "rs1")])
    on("inputSize", lambda v: [(pad, "Wide", pf({"Small": 70, "Medium": 90, "Large": 110}[v] / (SW - 10))),
                               (pad, "Tall", pf({"Small": 70, "Medium": 90, "Large": 110}[v] / (SH - 10)))])
    return area


def _kv_parse(path):
    """A .res file's root block as nested dicts (keys lower case, in file order). Enough for speedo_b/: quoted or bare
    tokens, braces, // comments."""
    text = Path(path).read_text(encoding="utf-8")
    toks = []
    for m in re.finditer(r'"([^"]*)"|//[^\n]*|[{}]|[^\s{}"]+', text):
        t = m.group(0)
        if not t.startswith("//"):
            toks.append(m.group(1) if t.startswith('"') else t)

    def block(i):
        out = {}
        while i < len(toks):
            t = toks[i]
            if t == "}":
                return out, i + 1
            if t == "#base":
                i += 2
                continue
            nxt = toks[i + 1]
            if nxt == "{":
                sub, i = block(i + 2)
                out.setdefault(t.lower(), sub)
            else:
                out.setdefault(t.lower(), nxt)
                i += 2
        return out, i

    root, _ = block(0)
    return next(iter(root.values()))


BARS_DIR = HUD / "speedo_b"
# The bar settings that change speedo_b/'s files, their values and default (cfg/jh/settings/barspeedos.cfg)
# In the order that shares the most condition boxes (_bars: 131 panels, against 141 in the menu's order)
BAR_SETTINGS = [("barMarkers", (True, False), True), ("barVertical", (True, False), True),
                ("barClass", ("Demoman", "Soldier"), "Demoman"), ("barCompact", (False, True), False),
                ("barHorizontal", (True, False), True), ("barBorders", ("Disabled", "Minimal", "Outlined"), "Minimal")]
OTYPE = {"Disabled": "otype_none", "Minimal": "otype_min", "Outlined": "otype_ol"}
# the fills read the player's speed: the preview's copies of their materials cycle through sample speeds instead
FILLS = {"hspeedo_bar": "hspeedo_bar_preview", "hspeedo_bar_sol": "hspeedo_bar_sol_preview",
         "vspeedo_bar": "vspeedo_bar_preview", "vspeedo_bar_h": "vspeedo_bar_h_preview"}


def _bar_chain(c):
    """speedo_b/speedo_bars.res's #base order for one combination of the settings (first found wins)."""
    names = (["soldier"] if c["barClass"] == "Soldier" else []) + ([] if c["barMarkers"] else ["sweetspots_off"]) + \
            [OTYPE[c["barBorders"]]] + ([] if c["barHorizontal"] else ["h_off"]) + \
            ([] if c["barVertical"] else ["v_off"]) + (["compact"] if c["barCompact"] else []) + ["base"]
    return [_kv_parse(BARS_DIR / f"speedo_bars_{n}.res") for n in names]


def _coord(v, parent, size):
    """A position in the parent: a number, rs1[-n] (from the right or bottom edge) or p<fraction>."""
    v = str(v)
    m = re.fullmatch(r"rs1([+-]\d+)?", v)
    if m:
        return parent - size + int(m.group(1) or 0)
    return float(v[1:]) * parent if v.startswith("p") else float(v)


def _size(v, parent):
    v = str(v)
    return parent if v == "f0" else float(v[1:]) * parent if v.startswith("p") else float(v)


def _bar_leaves(c):
    """What the game draws for combination c: (path, x, y, w, h, order, image or colour) for each shown image or painted
    panel, in the 180 x 180 barspeedos box. order: the draw order (each level's zpos, then file order)."""
    chain = [f["barspeedos"] for f in _bar_chain(c)]
    base = chain[-1]
    out = []

    def walk(node_path, block, x0, y0, pw, ph, order):
        for i, (name, sub) in enumerate((k, v) for k, v in block.items() if isinstance(v, dict)):
            path = node_path + (name,)

            def key(k, default=None):
                for f in chain:
                    b = f
                    for p in path:
                        b = b.get(p) if isinstance(b, dict) else None
                    if isinstance(b, dict) and k in b:
                        return b[k]
                return default

            if str(key("visible", "1")) == "0":
                continue
            w, h = _size(key("wide", 0), pw), _size(key("tall", 0), ph)
            x, y = x0 + _coord(key("xpos", 0), pw, w), y0 + _coord(key("ypos", 0), ph, h)
            o = order + ((int(key("zpos", 0)), i),)
            ctl = key("controlname")
            if ctl == "CTFImagePanel":
                img = key("image").split("/")[-1]
                if img in FILLS:
                    # Class: Soldier's vertical bar has no range (jh_bspeedo_class_v.txt in the real material)
                    sol = c["barClass"] == "Soldier" and img.startswith("vspeedo")
                    look = BAR_IMG + FILLS[img].replace("_preview", "_sol_preview" if sol else "_preview")
                else:
                    look = key("image")
                out.append((path, x, y, w, h, o, ("img", look)))
            elif str(key("paintbackground", "0")) == "1":
                out.append((path, x, y, w, h, o, ("fill", key("bgcolor_override"))))
            walk(path, sub, x, y, w, h, o)

    walk((), base, 0, 0, 180, 180, ())
    return out


def _bars(screen, notes):
    """The speedo bars, built from the HUD's own files: speedo_b/speedo_bars_base.res and the files the bar settings
    #base over it, merged in speedo_bars.res's order for every combination of the settings (_bar_chain). Each image
    and painted panel goes where the game puts it in the 180 x 180 barspeedos box, with the same materials (the
    overlays, and the markers, whose Precise range they read themselves), except the fills, which read the player's
    speed: theirs are the preview's copies with the same scale (logos/jh/custom/barspeedos). The box sits where the
    game puts it on a 640 x 480 screen (cs-0.5+45, cs-0.5-34), a few units taller at the top for vspeedo_overlay_right's
    ypos -5. A part that a setting changes is copied once per combination of the settings it depends on, inside a box
    per value (f0, so no p size is a fraction of another p-sized box); runs of parts with the same settings share
    boxes, in draw order."""
    import itertools
    names = [s for s, _, _ in BAR_SETTINGS]
    combos = [dict(zip(names, vals)) for vals in itertools.product(*(v for _, v, _ in BAR_SETTINGS))]
    default = {s: d for s, _, d in BAR_SETTINGS}
    states = {}     # leaf path -> {combo index: state}
    orders = {}
    for ci, c in enumerate(combos):
        for path, x, y, w, h, o, look in _bar_leaves(c):
            states.setdefault(path, {})[ci] = (round(x, 3), round(y, 3), round(w, 3), round(h, 3), look)
            orders[path] = o
    top = max(0.0, -min(st[1] for d in states.values() for st in d.values()))
    bw, bh = 180, 180 + top
    par = (bw, bh)
    view = pbox("Bars", 275, 116 - top, bw, bh, 5)

    def index(c):
        return combos.index(c)

    def place(name, st, z):
        x, y, w, h, (kind, look) = st
        y += top
        if kind == "img":
            return frac(name, "CTFImagePanel", x, y, w, h, z, par, image=look)
        return pfill(name, x, y, w, h, z, look, par)

    values_of = {s: v for s, v, _ in BAR_SETTINGS}

    def cover(cis):
        """Splits a set of combinations into boxes that don't overlap (each a set of values per setting, all their
        combinations in the set), greedily, so each box can be shown by one chain of single-setting conditions. They
        mustn't overlap, or a see-through part would draw twice."""
        left, boxes = set(cis), []
        while left:
            c = combos[min(left)]
            box_ = {s: [c[s]] for s in names}
            for s in names:
                for v in values_of[s]:
                    if v in box_[s]:
                        continue
                    trial = {**box_, s: box_[s] + [v]}
                    if all(index(dict(zip(names, vals))) in left for vals in itertools.product(*(trial[n] for n in names))):
                        box_ = trial
            for vals in itertools.product(*(box_[n] for n in names)):
                left.discard(index(dict(zip(names, vals))))
            boxes.append(tuple((s, tuple(v for v in values_of[s] if v in box_[s])) for s in names
                               if len(box_[s]) < len(values_of[s])))
        return boxes

    # Each panel's siblings (one container's images) are a layer, in the game's draw order; inside one, the order
    # doesn't matter (they're lines and markers at different places), so their condition boxes are shared as a tree
    layers = {}
    for path in sorted(states, key=lambda p: orders[p]):
        layers.setdefault(orders[path][:-1], []).append(path)
    for r, (_, paths) in enumerate(sorted(layers.items())):
        root = full(f"L{r}", r + 1, ProportionalToParent=1)
        view.add(root)
        nodes = {(): root}
        for z, path in enumerate(paths):
            by_state = {}
            for ci, st in states[path].items():
                by_state.setdefault(st, []).append(ci)
            for st, cis in by_state.items():
                for conds in cover(cis):
                    for k in range(len(conds)):
                        key_ = conds[:k + 1]
                        if key_ not in nodes:
                            s_, vals = conds[k]
                            # shown while the setting has one of vals
                            # numbered below the first level, as animations find it by name (menu_anims.py)
                            g = full(f"If_{s_}_{'_'.join(str(v).lower() for v in vals)}" + (f"_{k + 1}" if k else ""),
                                     ProportionalToParent=1)
                            on(s_, lambda v, g=g, vals=vals: [(g, "Visible", int(v in vals))])
                            nodes[conds[:k]].add(g)
                            nodes[key_] = g
                    nodes[conds].add(place("_".join(path), st, z + 1))
    screen.add(view)
    on_view(lambda vk: [(view, "Visible", int(vk == ("hud", "bars")))])
    _note_nest(notes, "BarsOff", "Both speedo bars are off", ("hud", "bars"),
               [("barHorizontal", lambda v: not v), ("barVertical", lambda v: not v)])


# ---------------------------------------------------------------------------------------------------------------------
# Notes over the preview (Preview.svelte's Note), in the preview's own units
# ---------------------------------------------------------------------------------------------------------------------
def note_label(name, text_, y=None):
    w, h = text_width(text_, "Regular", 13) + 12, 13 + 8
    return label(name, (PW - w) // 2, PH - 4 - h if y is None else y, w, h, 1, text_, "Menu_Item", C_TEXT, "center",
                 PaintBackground=1, BGColor_Override=C_MENU)


def _note_nest(notes, name, text_, vk_shown, conditions):
    """A note shown in view vk_shown while every (setting, condition) holds: a box per setting, nested."""
    outer = full(name, 1)
    on_view(lambda vk: [(outer, "Visible", int(vk == vk_shown))])
    parent = outer
    for sid, cond in conditions:
        b = full(f"If_{sid}", 1)
        on(sid, lambda v, b=b, cond=cond: [(b, "Visible", int(bool(cond(v))))])
        parent.add(b)
        parent = b
    parent.add(note_label("Note", text_))
    notes.add(outer)
    return outer


# ---------------------------------------------------------------------------------------------------------------------
# The world pages: World and Sprays, on the world background
# ---------------------------------------------------------------------------------------------------------------------
def _slug(option):
    return str(option).lower().replace(" ", "_")


def _world(world, notes, data, spray_image):
    shown_in = lambda *vks: (lambda vk: int(vk in vks))   # noqa: E731
    bg = image("Background", 0, 0, "f0", "f0", 0, PIMG + "background")
    flipped = image("Flipped", 0, 0, "f0", "f0", 0, PIMG + "background_flipped")
    world.add(bg, flipped)
    mirrored = lambda v: v == "Mirror World"   # noqa: E731
    on("shader", lambda v: [(bg, "Visible", int(not mirrored(v))), (flipped, "Visible", int(mirrored(v)))])

    # Shaders: the picked shader's image. Mirror World's is the unshaded one, flipped, like every other world view.
    shaders = full("Shaders", 1)
    imgs = {}
    for o in data["shaderOptions"]:
        name = "none_flipped" if o == "Mirror World" else _slug(o)
        imgs[o] = image(_slug(o), 0, 0, "f0", "f0", 1, PIMG + f"shader_{name}")
        shaders.add(imgs[o])
    world.add(shaders)
    on_view(lambda vk: [(shaders, "Visible", shown_in(("world", "shaders"))(vk))])
    on("shader", lambda v: [(img, "Visible", int(o == v)) for o, img in imgs.items()])

    # World Textures: a row each for luxels, triggers and tools
    rows = full("Textures", 1)
    for i, sid in enumerate(("luxels", "triggers", "tools")):
        row = {o: image(f"{sid}_{_slug(o)}", 0, i * PH // 3, PW, PH // 3, 1, PIMG + f"{sid}_{_slug(o)}")
               for o in data["options"][sid]}
        rows.add(*row.values())
        on(sid, lambda v, row=row: [(img, "Visible", int(o == v)) for o, img in row.items()])
    world.add(rows)
    on_view(lambda vk: [(rows, "Visible", shown_in(("world", "textures"))(vk))])

    # Viewmodels: right-handed on the right, see-through when Transparent, 3/5 of the height. They stay right-handed under
    # Mirror World too (the mockup mirrors them; the user asked for right-handed). The menu can't read Show Viewmodels or
    # Flip Viewmodels (cvars), so it always shows them, unflipped.
    vms = full("Viewmodels", 1)
    vh = PH * 3 // 5
    op = image("Opaque", PW - vh, PH - vh, vh, vh, 1, PIMG + "viewmodel")
    tr = image("Transparent", PW - vh, PH - vh, vh, vh, 1, PIMG + "viewmodel", drawcolor="255 255 255 128")
    vms.add(op, tr)
    world.add(vms)
    on_view(lambda vk: [(vms, "Visible", shown_in(("world", "viewmodels"))(vk))])
    on("viewmodels", lambda v: [(p, "Visible", int(kind == v)) for kind, p in (("Opaque", op), ("Transparent", tr))])

    # Projectiles and Visibility: no preview, as in the mockup (68a0a2f)

    _sprays(world, data, spray_image)


SPRAY_STROKE = {"Small": 4, "Medium": 8, "Large": 12}


def _sprays(world, data, spray_image):
    """The Sprays page: Spraypaint's strokes at its size in some of the binds' colours, the Weapon Sprays side by side,
    and in Spray Binds every spray the binds place. The overview shows the first two. The strokes sit in a band as tall
    as the Large ones, so the size doesn't move the sprays under them."""
    band_w, band_h = round((PW - 16) * 0.8), 3 * 12 + 2 * 6
    strokes = box("Strokes", (PW - band_w) // 2, 0, band_w, band_h, 2, MouseInputEnabled=0)
    # each stroke is a circle at each end and a bar between them, sized from the stroke's height: TF2's rounded
    # background (PaintBackgroundType 2) has a fixed corner radius, which broke the ends of the thin sizes
    colours = ("m0reRed", "m0reGreen", "m0reBlue")
    bars, parts = [], []
    for i, c in enumerate(colours):
        b = box(f"Stroke{i}", 0, 0, band_w, 8, 1, MouseInputEnabled=0)
        cap_l = image("CapL", 0, 0, 8, 8, 1, PIMG + "circle", drawcolor=c)
        cap_r = image("CapR", band_w - 8, 0, 8, 8, 1, PIMG + "circle", drawcolor=c)
        mid = Panel("Mid", "EditablePanel", 4, 0, band_w - 8, 8, 1, MouseInputEnabled=0, PaintBackground=1,
                    BGColor_Override=c)
        b.add(cap_l, cap_r, mid)
        bars.append(b)
        parts.append((cap_l, cap_r, mid))
    strokes.add(*bars)

    def stroke_state(v):
        h = SPRAY_STROKE[v]
        top = (band_h - (3 * h + 12)) // 2
        out = []
        for i, (b, (cap_l, cap_r, mid)) in enumerate(zip(bars, parts)):
            out += [(b, "YPos", top + i * (h + 6)), (b, "Tall", h), (cap_l, "Wide", h), (cap_l, "Tall", h),
                    (cap_r, "XPos", band_w - h), (cap_r, "Wide", h), (cap_r, "Tall", h),
                    (mid, "XPos", h // 2), (mid, "Wide", band_w - 2 * (h // 2)), (mid, "Tall", h)]
        return out
    on("spraySize", stroke_state)

    thumbs = box("Thumbs", (PW - (3 * 60 + 2 * 8)) // 2, 0, 3 * 60 + 2 * 8, 60, 2, MouseInputEnabled=0)
    for i, sid in enumerate(("tempusSpray1", "tempusSpray2", "tempusSpray3")):
        t = box(f"Spray{i + 1}", i * 68, 0, 60, 60, 1, MouseInputEnabled=0)
        img = image("Image", 0, 0, 60, 60, 1, spray_image(f"default_{i + 1}"))
        badges = menu_controls.spray_badges(60, 2, None)
        t.add(img, *badges)
        thumbs.add(t)

        def spray_state(v, img=img, badges=badges, n=i + 1):
            kind = menu_controls.spray_kind(v)
            return [(img, "Image", spray_image(f"default_{n}" if v == "Default" else v))] + \
                   [(b, "Visible", int(b.name == f"Badge_{kind}")) for b in badges]
        on(sid, spray_state)

    # every spray image the binds can place (the FB and WH sprays share their texture's), 4 a row
    names = [n for n, _ in menu_controls.spray_families(data["tempusSprayNames"])]
    rows = -(-len(names) // 4)
    gw, gh = 4 * 36 + 3 * 4, rows * 36 + (rows - 1) * 4
    binds = box("Binds", (PW - gw) // 2, (PH - gh) // 2, gw, gh, 2, MouseInputEnabled=0)
    for i, name in enumerate(names):
        t = box(f"Spray{i}", (i % 4) * 40, (i // 4) * 40, 36, 36, 1, MouseInputEnabled=0)
        kind = menu_controls.spray_kind(name)
        t.add(image("Image", 0, 0, 36, 36, 1, spray_image(name)), *menu_controls.spray_badges(36, 2, kind))
        binds.add(t)
    world.add(strokes, thumbs, binds)

    def sprays_view(vk):
        sec = vk[1] if vk[0] == "sprays" else "-"
        both = sec is None
        stroke_y = (PH - (band_h + 16 + 60)) // 2 if both else (PH - band_h) // 2
        thumb_y = stroke_y + band_h + 16 if both else (PH - 60) // 2
        return [(strokes, "Visible", int(sec in (None, "spraypaint"))), (strokes, "YPos", stroke_y),
                (thumbs, "Visible", int(sec in (None, "tempusSprays"))), (thumbs, "YPos", thumb_y),
                (binds, "Visible", int(sec == "sprayBinds"))]
    on_view(sprays_view)


# ---------------------------------------------------------------------------------------------------------------------
# Building
# ---------------------------------------------------------------------------------------------------------------------
class Preview:
    """The built preview: rules (setting id -> value -> changes) to log with each option, and view_changes."""

    def __init__(self, rules, views):
        self.rules = rules
        self._views = views

    def view_changes(self, pid, sid):
        return self._views[view_key(pid, sid)]


def build(parent, data, settings, spray_image):
    """Adds the preview's panels to parent (the PREVIEW_W x PREVIEW_H Preview box) and returns a Preview."""
    _settings.clear(), _views.clear(), _texts.clear(), FONTS.clear()
    hud = full("Hud", 1)
    screen = Panel("Screen", "EditablePanel", 0, 0, PW, PH, 1, MouseInputEnabled=0)
    hud.add(screen)
    world = full("World", 1)
    notes = full("Notes", 5)
    parent.add(hud, world, notes)
    on_view(lambda vk: [(hud, "Visible", int(vk[0] == "hud")), (world, "Visible", int(vk[0] != "hud"))])

    def screen_state(vk):
        cls, z, cy = VIEWS[vk[1] if vk[0] == "hud" else None]
        s = PW / SW * z
        return [(screen, "XPos", round(PW / 2 - 320 * s)), (screen, "YPos", round(PH / 2 - cy * s)),
                (screen, "Wide", round(SW * s)), (screen, "Tall", round(SH * s))]
    on_view(screen_state)

    # General: Team Status's note, just below it
    ts_note = note_label("TeamStatusNote", "Team Status only shows in casual by default", y=13)
    ts_note.keys.update(Font="Menu_Tag", Tall=14, Wide=text_width("Team Status only shows in casual by default",
                                                                  "Regular", 10) + 8)
    ts_note.keys["XPos"] = (PW - ts_note.keys["Wide"]) // 2
    notes.add(ts_note)
    on_view(lambda vk: [(ts_note, "Visible", int(vk == ("hud", "general")))])

    _hud(screen, notes)
    options = {sid: settings[sid]["options"] for sid in ("luxels", "triggers", "tools")}
    _world(world, notes, {"shaderOptions": settings["shader"]["options"], "options": options,
                          "tempusSprayNames": data["tempusSprayNames"]}, spray_image)

    # the fonts follow the view
    for lbl, family, tall in _texts:
        on_view(lambda vk, lbl=lbl, family=family, tall=tall: [(lbl, "Font", font(family, tall, scale(vk)))])

    view_keys = [view_key(p["id"], sid) for p in data["pages"] for sid in [None] + [s["id"] for s in p["sections"]]]
    view_keys = list(dict.fromkeys(view_keys))
    views = _resolve(_views, view_keys, ("hud", None))
    rules = {}
    for sid, fns in _settings.items():
        s = settings[sid]
        rules[sid] = _resolve(fns, option_values(s), default_value(s))
    return Preview(rules, views)


# ---------------------------------------------------------------------------------------------------------------------
# Textures
# ---------------------------------------------------------------------------------------------------------------------
def verdana_width(text_, size):
    from PIL import ImageFont
    f = ImageFont.truetype("C:/Windows/Fonts/verdana.ttf", 100)
    return f.getlength(text_) / 100 * size


def _fresh(name, *sources):
    """True when the texture is newer than its sources (photos take a while to convert)."""
    vtf_ = HUD / "materials/vgui" / FOLDER / f"{name}.vtf"
    return vtf_.exists() and all(vtf_.stat().st_mtime > Path(s).stat().st_mtime for s in sources)


def _photo(name, src, size, crop_aspect, flip=False, comment="", compress=True, top=False):
    """A photo, cropped to crop_aspect (centred like object-cover, or its top), stretched to size (a power of two; the
    panel scales it back). DXT1, or uncompressed (BGR888) for the large previews, where DXT1's blocks showed."""
    from PIL import Image, ImageOps
    if _fresh(name, src, __file__):
        return
    im = Image.open(src).convert("RGB")
    w, h = im.size
    if w / h > crop_aspect:
        cw = round(h * crop_aspect)
        im = im.crop(((w - cw) // 2, 0, (w - cw) // 2 + cw, h))
    else:
        ch = round(w / crop_aspect)
        y0 = 0 if top else (h - ch) // 2
        im = im.crop((0, y0, w, y0 + ch))
    if flip:
        im = ImageOps.mirror(im)
    im = im.resize(size, Image.LANCZOS).convert("RGBA")
    px = list(im.getdata())
    rows = [px[y * size[0]:(y + 1) * size[0]] for y in range(size[1])]
    texture(name, size[0], size[1], rows, f"HUD Settings preview: {comment} (made by tools/build_preview.py). "
            f"{'DXT1' if compress else 'Uncompressed'}, stretched; the panel scales it back.", folder=FOLDER,
            compress=compress)


def _rgba(name, im, comment):
    im = im.convert("RGBA")
    px = list(im.getdata())
    rows = [px[y * im.width:(y + 1) * im.width] for y in range(im.height)]
    texture(name, im.width, im.height, rows, f"HUD Settings preview: {comment} (made by tools/build_preview.py).",
            folder=FOLDER)


def write_textures(repo):
    from PIL import Image, ImageDraw, ImageOps
    assets = Path(repo) / "src/lib/assets"
    prev = assets / "previews"
    bg = assets / "backgrounds/inimica.png"   # backgrounds.ts: previewBackground
    _photo("background", bg, (2048, 2048), 4 / 3, comment="the scene's background, inimica (backgrounds.ts)")
    flipped_vmt("background_flipped", "background", "made by tools/build_preview.py", FOLDER)   # under Mirror World
    for f in prev.glob("shader-*.webp"):
        opt = f.stem[len("shader-"):]
        if opt == "mirror-world":
            continue
        _photo(f"shader_{opt.replace('-', '_')}", f, (1024, 512), 4 / 3, comment=f"the {opt} shader", compress=False)
    _photo("shader_none_flipped", prev / "shader-none.webp", (1024, 512), 4 / 3, flip=True,
           comment="Mirror World: the unshaded image, flipped", compress=False)
    for sid in ("luxels", "triggers", "tools"):
        for f in prev.glob(f"{sid}-*.webp"):
            _photo(f"{sid}_{f.stem[len(sid) + 1:].replace('-', '_')}", f, (1024, 256), 4, comment=f"a {sid} row",
                   compress=False)
    for style, h in TEAM_H.items():
        # the image's top h of 320 x 53.3 (HudScene.svelte crops it to the style's height)
        _photo(f"team_{style.lower()}", prev / f"teamStyle-{style.lower()}.webp", (1024, 128), 320 / h, top=True,
               comment=f"Team Status, {style}: its top {h} of 53.3 units")
    if not _fresh("viewmodel", prev / "viewmodels-opaque.webp", __file__):
        vm = Image.open(prev / "viewmodels-opaque.webp")
        _rgba("viewmodel", vm, "the viewmodels")
    if not _fresh("tf_crosshair", prev / "tfXhairStyle-default.webp", __file__):
        _rgba("tf_crosshair", Image.open(prev / "tfXhairStyle-default.webp"), "TF2's default crosshair")
    if _fresh("circle", __file__):
        return
    n = 256     # drawn 4x, then halved twice
    # the spraypaint strokes' round ends: a white circle (drawcolor tints it)
    dot = Image.new("RGBA", (n, n), (255, 255, 255, 0))
    ImageDraw.Draw(dot).ellipse((0, 0, n - 1, n - 1), fill=(255, 255, 255, 255))
    _rgba("circle", dot.resize((64, 64), Image.LANCZOS), "a spraypaint stroke's round end")
    # the damage indicator: its shape turned 40 degrees, fading towards its far end, 75% at most, white
    bx, by, side = _damage_box()
    a = math.radians(DAMAGE_ANGLE)
    m = 128
    rows = []
    for py in range(m):
        row = []
        for px_ in range(m):
            alpha = 0
            for sy in range(4):          # 4 x 4 samples a texel
                for sx in range(4):
                    x = bx + (px_ + (sx + .5) / 4) / m * side
                    y = by + (py + (sy + .5) / 4) / m * side
                    lx = x * math.cos(a) + y * math.sin(a)        # back to the unturned shape
                    ly = -x * math.sin(a) + y * math.cos(a)
                    if -104 <= ly <= -53:
                        t = (ly + 104) / 51                       # 0 at the far end, 1 near the crosshair
                        half = 6.5 * (1 - 0.3 * t)
                        if abs(lx) <= half:
                            alpha += 0.75 * t
            row.append((255, 255, 255, round(255 * alpha / 16)))
        rows.append(row)
    texture("damage", m, m, rows, "HUD Settings preview: the damage indicator, turned (made by tools/build_preview.py). "
            "drawcolor tints it.", folder=FOLDER)
    # its Rainbow: the HUD's rainbow proxies (materials/vgui/diclr/rainbow.vmt) on this texture
    src = (HUD / "materials/vgui/diclr/rainbow.vmt").read_text(encoding="utf-8")
    body = src[src.index('"UnlitGeneric"'):]
    body = body.replace('"vgui/logos/jh/damageindicator_white"', f'"vgui/{FOLDER}/damage"', 1)
    body = body.replace("{", '{\n        "$0" "0"\n        "$1" "1"\n        "$2" "2"\n        "$translucent" "1"\n'
                        '        "$vertexalpha" "1"\n        "$ignorez" "1"', 1)
    (HUD / "materials/vgui" / FOLDER / "damage_rainbow.vmt").write_text(
        "// HUD Settings preview: the damage indicator's Rainbow, the HUD's rainbow proxies (materials/vgui/diclr/"
        "rainbow.vmt)\n// on the preview's turned texture, with the constants it uses (made by tools/build_preview.py)\n"
        + body, encoding="utf-8")


# ---------------------------------------------------------------------------------------------------------------------
# Fonts: a Preview_<family>_<tall> font for each size the preview uses, in a marked block at the end of each file's
# Fonts (rewritten every build). Main and Mono copy each font file's own Ingame_Large and Default, so they follow the
# font settings; Chat (Verdana) and Glyph (the crosshair font) are in fonts_scheme.res, and the crosshair edge files
# give Glyph the picked edge, so the preview's crosshair follows Crosshair Edge (after a restart, like the HUD's).
# ---------------------------------------------------------------------------------------------------------------------
_START, _END = "// >>> HUD Settings preview fonts", "// <<< HUD Settings preview fonts"


def _block_of(text_, name):
    """A font's "1" block, as written in the file (from its opening brace to its closing one)."""
    import re
    m = re.search(r'"%s"[^\n]*\s*\{\s*"1"\s*(\{.*?\n\s*\})' % re.escape(name), text_, re.S)
    assert m, name
    return m.group(1)


def _put_block(path, entries, indent):
    """Replaces (or adds, before the Fonts block's closing brace) the marked block of font entries in path."""
    t = path.read_bytes().decode("utf-8")
    nl = "\r\n" if "\r\n" in t else "\n"
    lines = [indent + _START + " (made by tools/build_preview.py)"]
    for name, inner in entries:
        lines += [indent + f'"{name}"', indent + "{", indent + '\t"1"' if "\t" in indent else indent + '    "1"']
        lines += [indent + ("\t" if "\t" in indent else "    ") + ln.strip() if i in (0, len(inner) - 1)
                  else indent + ("\t\t" if "\t" in indent else "        ") + ln.strip() for i, ln in enumerate(inner)]
        lines.append(indent + "}")
    lines.append(indent + _END)
    block = nl.join(lines)
    if _START in t:
        s = t.rindex(nl, 0, t.index(_START)) + len(nl)
        e = t.index(_END) + len(_END)
        t = t[:s] + block + t[e:]
    else:
        # the Fonts block's closing brace: the second-to-last closing brace of the file, or the last one before
        # BitmapFontFiles in a scheme file that has it
        last = t.index('"BitmapFontFiles"') if '"BitmapFontFiles"' in t else t.rindex("}")
        close = t.rindex("}", 0, last)
        line_start = t.rindex(nl, 0, close) + len(nl)
        t = t[:line_start] + block + nl + t[line_start:]
    path.write_bytes(t.encode("utf-8"))


def _retall(block, tall, path):
    import re
    out, n = re.subn(r'("tall"\s+)"\d+"', lambda m: f'{m.group(1)}"{tall}"', block, flags=re.I)
    assert n == 1, (path, block)
    return out.splitlines()


def write_fonts():
    by_family = {}
    for family, tall in sorted(FONTS):
        by_family.setdefault(family, []).append(tall)
    fonts_dir = HUD / "resource/ui/custom/fonts"
    for pattern, sources in (("font_prim_*.res", [("Main", "Ingame_Large"), ("Center", "CenterPrintText"),
                                                  ("CenterAdd", "CenterPrintText"),
                                                  *((f"Damage{e}", "DamageFont") for e in ("None", "Outline", "Shadow"))]),
                             ("font_mono_cs_*.res", [("Mono", "Default")])):
        for path in sorted(fonts_dir.glob(pattern)):
            src = path.read_bytes().decode("utf-8")
            if _START in src:
                src = src[:src.index(_START)]
            entries = []
            for family, source in sources:
                block = _block_of(src, source)
                # CenterPrintText is taller in some fonts (Poppins 24, not 18), and its lines are spaced by that
                k = int(re.search(r'"tall"\s+"(\d+)"', block, re.I).group(1)) / T_SPEEDOBG if source == "CenterPrintText" else 1
                if source == "CenterPrintText":      # the menu's Additive Color swaps between the two
                    block, n = re.subn(r'("additive"\s+)"\d"', rf'\g<1>"{int(family == "CenterAdd")}"', block)
                    assert n == 1, path
                if source == "DamageFont":      # the menu's Edge swaps between the three
                    block = re.sub(r'\n[^\n]*"(outline|dropshadow)"[^\n]*', "", block, flags=re.I)
                    key = {"DamageOutline": "outline", "DamageShadow": "dropshadow"}.get(family)
                    if key:
                        block = block.replace("{", '{\n"%s" "1"' % key, 1)
                entries += [(f"Preview_{family}_{t}", _retall(block, round(t * k), path)) for t in by_family.get(family, [])]
            _put_block(path, entries, "        ")
    scheme = HUD / "resource/scheme/fonts_scheme.res"
    xhair = (HUD / "resource/scheme/crosshairs_scheme.res").read_text(encoding="utf-8")
    glyph = _block_of(xhair, "Crosshair_Size_10")
    # leave out its edge keys: clientscheme.res #bases fonts_scheme.res before jh_crosshair_edge.txt, so a copied
    # "outline" "0" would win over the edge file's "1" (the HUD's own Crosshair_Size_* are in crosshairs_scheme.res,
    # #based after it)
    glyph = "\n".join(ln for ln in glyph.splitlines()
                      if not re.match(r'\s*"(outline|dropshadow)"', ln, re.I))
    chat = ["{", '"name" "Verdana"', '"tall" "0"', '"weight" "400"', '"antialias" "1"', "}"]
    entries = [(f"Preview_Chat_{t}", _retall("\n".join(chat), t, scheme)) for t in by_family.get("Chat", [])]
    entries += [(f"Preview_Glyph_{t}", _retall(glyph, t, scheme)) for t in by_family.get("Glyph", [])]
    _put_block(scheme, entries, "        ")
    for edge, key in (("outline", "outline"), ("shadow", "dropshadow")):
        path = HUD / f"resource/ui/custom/crosshair/crosshair_{edge}.res"
        _put_block(path, [(f"Preview_Glyph_{t}", ["{", f'"{key}" "1"', "}"]) for t in by_family.get("Glyph", [])],
                   "\t\t")
