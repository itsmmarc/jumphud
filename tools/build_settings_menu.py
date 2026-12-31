# Builds the HUD Settings menu from the jumphud-svelte mockup's layout, in the Dev Keys style.
# Usage, from the HUD root:
#   node tools/export_mockup.mjs        # when the mockup's layout changed: writes tools/mockup_settings.json
#   python tools/build_settings_menu.py # then restart TF2 if fonts or textures changed, otherwise hud_reloadscheme
#
# Reads:
#   tools/mockup_settings.json   the pages, sections, groups and settings (export_mockup.mjs)
#   tools/settings_aliases.py    what each option runs (the HUD's aliases, cvars, and aliases this menu adds)
# Writes:
#   resource/ui/mainmenu_settings.res        the menu (MainMenuOverride's SafeMode panel, which HUD SETTINGS opens)
#   resource/ui/hudsettings/                 each open section's list and each popover, #base'd only while shown
#   resource/ui/mainmenu_settings_state.res  #base lines for its logged files, loaded before the panels
#   cfg/jh/menu/settings_menu.cfg                 its aliases (exec'd by cfg/jh_setup.cfg), and the settings' own in
#   cfg/jh/menu/settings_menu_logs.cfg            this one: TF2 won't exec a file over 1 MB
#   materials/vgui/logos/jh/settings/previews/  tile images, from the mockup's previews
#   resource/scheme/fonts_scheme.res         the font list's fonts (a block between markers)
#   the preview (build_preview.py): its textures in materials/vgui/logos/jh/settings/preview/, and Preview_* fonts in
#   marked blocks of fonts_scheme.res, the font_prim_* / font_mono_cs_* files and the crosshair edge files
#
# How it works in TF2 (tools/settings_menu.md has more):
# - Each setting has a logged file (jh_m_<id>) holding which option the menu shows as picked. Picking an option runs the
#   HUD's own alias (which changes the HUD), that file's alias, and jh_m_pending_on (lights Apply Changes).
# - One file (jh_m_view) holds the page and open section. A page is a CExScrollingEditablePanel of sections. It counts
#   hidden children in its scroll height, so closed sections are only their header and closed popovers sit at the top;
#   opening one logs its real size and position.
# - Popovers share one file (jh_m_pop), so only one is open. Row popovers are inside the page, so they scroll with it.
#
# Before regenerating, diff the .res against the last generated version and move any hand-tuned values here or into
# menu_kit.py, so they aren't lost.
import json
import re
from pathlib import Path

import build_preview
import build_tempus_speedo as TS
import menu_anims
import menu_controls
import menu_kit
import settings_aliases as SA
from menu_controls import (NOTE_ROW, Menu, _label, color_picker, color_row, cvar_toggle, dropdown, glyphs, grid,
                           linux_stripe, menu_button, picker_size, reset_control, segments, slider, speedo_toggles, sprays, step_slider, tiles,
                           toggle)
from menu_kit import (B_EDGE, B_SWATCH_SMALL, B_LINE_LEFT, B_LIT_RAISED, B_POPOVER_SHADOW, B_RAISED, B_SECTION_RECESS, B_FOOTER_FRAME, B_COLUMN_LINE, C_DANGER,
                      C_EDGE, C_LABEL, C_LAMP, C_MENU, C_POPOVER, C_POPOVER_DIM, C_SECTION, C_SELECTED, C_TEXT, COLORS, HUD, IMG, LAMP,
                      LABEL_X, RIGHT, ROW, SWATCH_W, TAG_PAD, LogFile, Panel, aliases, bordered, box, child, click, fill, grid_lines,
                      hover_image, image, key, key_shadow, label, raised_edge, settings_block, text_width, write_cfg, write_split,
                      write_hover_textures, write_res, write_state)
from vtf import flipped, lerp, texture
from make_menu_textures import SINK, SINK_LEFT

DATA = json.loads((HUD / "tools/mockup_settings.json").read_text(encoding="utf-8"))
W, H = 584, 432                      # HudSettings.svelte: fits 4:3 and 5:4, centred on wider screens
HEADER, SECTION = 36, 28
# Inset Well (themes.css, .menu-frame with a header): the title bar sits on a 3-unit rim like a plate, and the list and
# preview column are in the well, 3 under it. The window keeps its size, so the list is 6 narrower.
RIM = 3
WELL_X, WELL_Y, WELL_W = RIM, RIM + HEADER + RIM, W - 2 * RIM
PREVIEW_W = 280
LIST_W = WELL_W - PREVIEW_W
LIST_H = H - WELL_Y - RIM
PREVIEW_H = PREVIEW_W * 3 // 4       # the preview is 4:3
FOOTER = 4 + 36 + 4
VERSION = "v3.1.3"                   # MenuHeader.svelte's version label
PREFIX = "jh_m"
GLYPH_FONT = "Crosshair_Size_18"
FONT_LIST_W, FONT_ROWS = 200, 10     # the font list: wide enough for the names and digits, 10 rows then it scrolls
RELOAD = "hud_reloadscheme"          # HUD SETTINGS already stops Esc closing the menu (gameui_preventescape)

LogFile.all.clear()
menu_kit.HOVER_DIR = "hover_menu"
SETTINGS = {s["id"]: s for p in DATA["pages"] for sec in p["sections"] for g in sec["groups"] for s in g["settings"]}
HIDDEN = {s["id"]: s for s in DATA["hidden"]}
# Buttons that open an in-game menu have no value. The settings that menu changes have no row, but the preview, the resets and
# the saved files treat them like the others
BUTTONS = {i: SETTINGS.pop(i) for i in [i for i, s in SETTINGS.items() if s["type"] == "button"]}
SETTINGS.update({i: HIDDEN[i] for b in BUTTONS.values() for i in b["sets"]})
# Settings that need a restart: tagged Restart themselves, or in a group or section that is. Changing one logs
# jh_m_restart, which shows "Restart game to apply all changes" until the game restarts (jh_setup.cfg clears it).
RESTART_IDS = {s["id"] for p in DATA["pages"] for sec in p["sections"] for g in sec["groups"] for s in g["settings"]
               if "Restart" in s.get("tags", []) + g.get("tags", []) + sec.get("tags", [])}
SPECS = SA.apply_specs(DATA["monoFonts"], DATA["mainFonts"], DATA["tempusSprayNames"])
missing = [i for i in SETTINGS if i not in SPECS]
assert not missing, f"no entry in settings_aliases.py for {missing}"


def colour_name(value):
    """bg-m0re-white -> White; Default/Rainbow/Disabled/Dynamic stay."""
    return value.replace("bg-m0re-", "").capitalize() if value.startswith("bg-m0re-") else value


def scheme_colour(look):
    """A Default look as a .res colour: bg-m0re-white -> m0reWhite, rgb(255 50 50) -> 255 50 50 255. The second has spaces, so
    it can be written in a .res but not logged."""
    m = re.fullmatch(r"rgb\((\d+ \d+ \d+)\)", look)
    return f"{m.group(1)} 255" if m else "m0re" + colour_name(look)


# ---------------------------------------------------------------------------------------------------------------------
# Names: aliases and logged files are jh_m_<short id>, at most 31 characters with their suffixes
# ---------------------------------------------------------------------------------------------------------------------
ABBREV = [("soldier", "s"), ("demoman", "d"), ("horizontal", "h"), ("vertical", "v"), ("absolute", "a"),
          ("heighto", "ho"), ("mode", "m"), ("color", "c"), ("background", "bg"), ("position", "pos"),
          ("resolution", "res"), ("inventory", "inv"), ("viewmodels", "vm"), ("particles", "part"), ("scoreboard", "sb")]
SHORT_MAX = 18
_shorts = {}


# over the limits: jh_m_view_sprays_tempussprays, jh_m_view_speedos_tempusspeedo and the section's longer settings
SHORT_NAMES = {"tempusSprays": "tsprays", "tempusSpeedo": "tspeedo",
               **{f"tempusSpeedo{k}": f"tspeedo{k.lower()}" for k in ("Yoff", "Xoff", "Color", "Additive", "Lines", "Rounded", "Opacity",
                                                                    "Auto", "Spawn", "Suffix")}}


def short(name):
    s = SHORT_NAMES.get(name, name).lower()
    for a, b in ABBREV:
        if len(s) <= SHORT_MAX:
            break
        s = s.replace(a, b)
    assert len(s) <= SHORT_MAX, name
    assert _shorts.setdefault(s, name) == name, f"{name} and {_shorts[s]} both shorten to {s}"
    return s


# ---------------------------------------------------------------------------------------------------------------------
# What an option runs
# ---------------------------------------------------------------------------------------------------------------------
def real_command(sid, value):
    """The HUD's command for picking value on setting sid ("" if it only changes the menu)."""
    spec = SPECS.get(sid)
    if spec is None or value is None:
        return ""
    if isinstance(spec, str) and spec.startswith("glyph:"):
        return spec[6:] + str(SETTINGS[sid]["options"].index(value) + 1)
    if isinstance(spec, dict) and spec.get("kind") == "cvar":
        return ""
    return spec[value]


# Settings Reset All and section Resets leave alone (the mockup's noReset): TF2's own cvars and crosshair are the
# player's config, not the HUD's
NO_RESET = set(DATA["noReset"])


def default_command(sid):
    """The command that puts setting sid back to its default (Reset All, a section's Reset). Empty for NO_RESET."""
    if sid in NO_RESET:
        return ""
    s = SETTINGS[sid]
    spec = SPECS[sid]
    if isinstance(spec, dict) and spec.get("kind") == "cvar":
        assert not spec["opposite"], f"{sid}: resetting a cvar with an opposite isn't built yet"
        return f"{spec['cvar']} {int(s['default']) if isinstance(s['default'], bool) else s['default']}"
    if s["type"] == "speedoColor":
        return real_command(sid, s["default"])
    if s["type"] == "color":
        return real_command(sid, colour_name(s["default"]))
    if s.get("isStepped"):   # also what the Speedo Position menu's keys do next
        a = POSITIONS[sid]
        return f"jh_tspeedo_{a}p_reset; jh_m_t{a}_sd"     # not the 0.67 pick, which saves and sends it
    if s["type"] == "speedoToggles":   # also what its keys do next
        return f"{real_command(sid, s['default'])}; jh_m_ts_s_{TS.SPAWN[s['default']]}"
    if sid == "tempusSpeedoSuffix":
        return "jh_tspeedo_suffix_reset"     # not the On pick, which saves it
    return real_command(sid, s["default"])


POSITIONS = {"tempusSpeedoYoff": "y", "tempusSpeedoXoff": "x"}      # position_aliases's settings -> their aliases' letter
# Settings whose picks change the speedo previews' materials (they #base the HUD's speedo files): picking one reloads
# them, so the preview shows it straight away. Not the Shadows checkboxes, which only show and hide panels
SPEEDO_RELOAD = ({s["id"] for p in DATA["pages"] if p["id"] == "speedos" for sec in p["sections"]
                  if sec["id"] != "tempusSpeedo" for g in sec["groups"] for s in g["settings"]} | {"mainFont", "shadowStyle"}) - {"soldierShadows", "demomanShadows"}
# The mockup's appliesNow: picking one runs its command straight away, so it doesn't light Apply Changes
APPLIES_NOW = {sid for sid, s in SETTINGS.items() if s.get("appliesNow")}

# (setting id, value) -> the alias that logs picking it, so the preview's changes can be added to that log
# Every pick shows with a HUD animation instead of a reload (menu_anims.py), except these settings': they resize or restyle
# parts of the preview with many panels, which animations can't do and copies of them for every option would be too many
RELOAD_IDS = {"xhairStyle", "xhairSize", "hitStyle", "hitSize", "inputSize", "inputPosition", "soldierSize", "demomanSize",
              "shadowStyle"}
assert RELOAD_IDS <= set(SETTINGS), RELOAD_IDS - set(SETTINGS)
ANIM_FILE = "scripts/animations/hudanimations_settings_menu.txt"


def anim_event(alias):
    """The event that shows what a log alias logs."""
    return "JH_M_" + alias.removeprefix(PREFIX + "_")


TINT_IDS = {"tempusSpeedoOpacity"}     # settings that change colours in the preview, besides the colour pickers


def tint(sid, alias):
    """What a colour pick adds, so jh_m_tint_<section> can set it again (menu_anims.AGAIN)."""
    return f"alias jh_m_t_{short(sid)} testhudanim {anim_event(alias)}"


PICKS = {}


class SettingsMenu(Menu):
    """The test bed's Menu, plus: picking an option also runs the setting's own alias and lights Apply Changes, and a
    popover can be inside a page (so it scrolls with its row), placed above its control if it won't fit below."""

    def __init__(self, frame, popup):
        super().__init__(frame, popup, PREFIX)
        self.page = None          # the scroll panel's Content while building its rows, else None (the header's popovers)
        self.page_catch = None    # that panel's click-to-close area
        self.section = None       # (top, bottom) of the open section, in the page
        self.content_h = 0        # the Content's height (at least the list's, so popovers have room in a short one)

    def alias(self, *parts):
        return "_".join([self.prefix, *[short(p) for p in parts]])

    def act(self, name, value, alias, close=False):
        if value is not None and alias:
            PICKS[(name, value)] = alias      # the preview's changes are logged with it (build_preview)
        cmds = [c for c in (real_command(name, value), alias) if c]
        cvar_only = isinstance(SPECS.get(name), dict) and SPECS[name].get("kind") == "cvar"
        if not cvar_only and name not in APPLIES_NOW:
            cmds.append("jh_m_pending_on")
        if name in RESTART_IDS:
            cmds.append("jh_m_restart_on")
        if name == "tempusSpeedoAuto" and value:
            cmds.append("jh_m_ts_match")   # the background's Height follows the speedos (spawn_row)
        if name in SPEEDO_RELOAD:
            cmds.append("jh_m_speedo_reload")
        if name in TINT_IDS:
            cmds.append(tint(name, alias))
        if alias and value is not None and name not in RELOAD_IDS and self.alias(name) in {log.name for log in LogFile.all}:
            cmds.append(f"testhudanim {anim_event(alias)}")
        cmds.append(f"{self.popup.name}_clear")   # a click anywhere in the menu closes an open popover
        return "; ".join(cmds)

    def repick(self, name, acts, default):
        """A glyph picker's pinned Selected layer runs jh_m_<id>_re, which picking an option points at that option's
        command (jh_m_<id>_a<i>) through jh_m_<id>_r<i>. Picking also writes jh_m_<id>_r<i> to the setting's word file,
        and opening the picker runs the default's, then execs the file, so it's set after a restart too (like the
        colour pickers' jh_m_c<k>s_<colour>)."""
        sid = short(name)
        word = word_files[name] = f"jh_m_{sid}_o"
        color_lines.append(f'alias jh_m_{sid}_re ""')     # until the picker is opened
        for i, a in enumerate(acts):
            color_lines.extend(chain(f"jh_m_{sid}_a{i}", a.split("; ")))
            color_lines.append(f'alias jh_m_{sid}_r{i} "alias jh_m_{sid}_re jh_m_{sid}_a{i}"')
        return dict(open=f"jh_m_{sid}_r{default}; exec jumphud/{word}.txt",
                    pick=[f"{word}_clear; {word}_log; echo jh_m_{sid}_r{i}; console_unlog" for i in range(len(acts))],
                    again=f"jh_m_{sid}_re")

    def new_popover(self, name, w, h):
        """A hidden popover in the Content, at its top: (its panel, its Box). The Content clips it, so opening it also
        makes the Content tall enough for it (place)."""
        pop = box(f"Pop_{name}", 0, 0, w + 16, h + 16, 50, visible=False, MouseInputEnabled=1)
        pop.add(bordered("Shadow", 0, 0, w + 16, h + 16, 1, B_POPOVER_SHADOW))
        b = box("Box", 8, 5, w, h, 2, PaintBackground=1, BGColor_Override=C_POPOVER, PaintBorder=1, border=B_EDGE)
        pop.add(b)
        self.page.add(pop)
        return pop, b

    def place(self, pop, alias, x, y, w, h, opens, ctl_h=20):
        """The alias that opens pop for a control whose popover Box goes at (x, y), opens: its Open layer. ctl_h: the
        control's height (with the gap under it), the units above y."""
        top, bottom = self.section
        # PopoverMenu.svelte: down, unless that goes past the end of its section or the menu's bottom (scrolled to the
        # top); up only if it fits in its section. The control is the ctl_h units above y.
        if y + h > min(bottom, LIST_H) and (y - ctl_h) - top >= h:
            y = y - ctl_h - h
        # The Content clips it, and can't grow while it's open (TF2 kept scrolling as far as the grown height after it
        # closed, tested in-game), so past the Content's end it opens up if it fits above its control, or else sits at
        # the end
        if y + h + 3 > self.content_h:
            y = y - ctl_h - h if y - ctl_h - h >= 0 else self.content_h - h - 3
        changes = [(pop, "Visible", 1), (pop, "XPos", x - 8), (pop, "YPos", y - 5), (opens, "Visible", 1),
                   (self.page_catch, "Visible", 1), (frame_catch, "Visible", 1), (frame_dim, "Visible", 1),
                   (screen_dim, "Visible", 1)]
        return self.popup.value(alias, changes)

    def popover(self, name, x, y, w, h, opens, ctl_h=20):
        if self.page is None:
            # a header popover's own Catch dims the frame; the screen around it dims too
            b, alias = super().popover(name, x, y, w, h, opens)
            self.popup.values[alias].append((screen_dim, "Visible", 1))
            return b, alias
        pop, b = self.new_popover(name, w, h)
        return b, self.place(pop, self.alias("open", name), x, y, w, h, opens, ctl_h)


# ---------------------------------------------------------------------------------------------------------------------
# Frame
# ---------------------------------------------------------------------------------------------------------------------
popup = LogFile("jh_m_pop")
# Close and Apply Changes (also stop the preview's crosshair animation)
CLOSE_MENU = "cl_mainmenu_safemode 0; mat_queue_mode -1; gameui_allowescape; alias jh_m_anim; jh_m_anim_stop"
view = LogFile("jh_m_view")
pending = LogFile("jh_m_pending")
restart = LogFile("jh_m_restart")   # a setting that needs a restart was changed; only startup clears it

safemode = box("SafeMode", "cs-0.5", "cs-0.5", "f0", "f0", 50, ProportionalToParent=1, PaintBackground=0)
# behind the menu: the old menu's dimmed screen, and a click there closes an open popover
safemode.add(fill("Dim", 0, 0, "f0", "f0", 0, "TransparentLightBlack"),
             click("Catch", 0, 0, "f0", "f0", 1, f"{popup.name}_clear", pressed=False, reload=False))
# and dimmed a bit more while a popover is open, like the menu under it (the Catches' C_POPOVER_DIM)
screen_dim = fill("PopoverDim", 0, 0, "f0", "f0", 2, C_POPOVER_DIM, visible=False)
safemode.add(screen_dim)
# the rim (darker toward the bottom) and its edge, then the well with the grid in it (menu-tiled), like the pause menu
# window's (build_menu_window.py), whose textures it shares
frame = box("Menu", "c-292", "c-216", W, H, 10, ProportionalToParent=1, PaintBackground=1,
            BGColor_Override="Button_Panel_Rim")
safemode.add(frame)
frame.add(image("Shade", 0, 0, W, H, 0, "logos/jh/hotbar/panel_shade"),
          bordered("Rim", 0, 0, W, H, 1, "Button_Panel_Rim_Frame"),
          bordered("Well", WELL_X, WELL_Y, WELL_W, LIST_H, 1, "Button_Panel_Well_Frame"),
          # each column has its own grid in the well (themes.css, .menu-tiled): the list's starts from the right, like
          # the sections' panels, and casts a soft shadow along its left (--sink-left), under the sections. The preview
          # column's starts under the preview (PreviewColumn below).
          grid_lines("Backdrop", WELL_X, WELL_Y, LIST_W, LIST_H, 2, "frame", 36, right=4),
          image("SinkLeft", WELL_X, WELL_Y, SINK_LEFT, LIST_H, 3, IMG + "shadow_sink_left"))
menu = SettingsMenu(frame, popup)
menu.origin = (0, 0)
# While a row's popover is open, a click outside the list only closes it (the list's own Catch covers the list). Below
# the lists (z 30), whose popovers have to stay clickable, and above the header (20) and the preview column (5).
frame_catch = click("FrameCatch", 0, 0, W, H, 25, f"{popup.name}_clear", pressed=False, visible=False)
frame.add(frame_catch)
# and the menu outside the list dims, just under it: the list's own Catch dims the list (the lists are see-through, so
# dimming the whole frame would dim the list twice). The strips beside and under the list are placed in a box at the
# list's corner, so their edges meet the list's at every resolution (WELL_X + LIST_W can round 1 px off WELL_X, then LIST_W)
frame_dim = box("FrameDim", 0, 0, "f0", "f0", 24, visible=False, MouseInputEnabled=0)
frame_dim.add(fill("Top", 0, 0, "f0", WELL_Y, 0, C_POPOVER_DIM),
              fill("Left", 0, WELL_Y, WELL_X, "f0", 0, C_POPOVER_DIM),
              box("Well", WELL_X, WELL_Y, "f0", "f0", 0, MouseInputEnabled=0).add(
                  fill("Right", LIST_W, 0, "f0", "f0", 0, C_POPOVER_DIM),
                  fill("Bottom", 0, LIST_H, LIST_W, "f0", 0, C_POPOVER_DIM)))
frame.add(frame_dim)


def stacked_buttons(s):
    """Whether a buttons row puts its keys under the label (SettingRow.svelte): three keys leave about 60 units for
    the label, at rough widths of 6 a letter, 46 a word tag and 18 for Restart's square (its 12 and the 6 gap)."""
    tags_w = sum(18 if t == "Restart" else 46 for t in s.get("tags", []))
    return len(s["options"]) > 2 and len(s["label"]) * 6 + tags_w > 60


def tags_at(parent, x, y, h, tags, z=3):
    """Tags (Tags.svelte) from x: Restart a solid 12x12 square with the restart arrow, the others outlined words.
    Returns the x after them."""
    for i, tag in enumerate(tags or []):
        x += 6
        parent.add(menu_controls.tag_label(f"Tag{i}", x, y + (h - 12) // 2, z, tag))
        x += menu_controls.tag_width(tag)
    return x


# ---------------------------------------------------------------------------------------------------------------------
# Header: title, page tabs, version, Reset All, Close
# ---------------------------------------------------------------------------------------------------------------------
HEADER_W = WELL_W
header = box("Header", RIM, RIM, HEADER_W, HEADER, 20)
header.add(image("Face", 0, 0, HEADER_W, HEADER, 1, IMG + "header"),
           bordered("Plate", 0, 0, HEADER_W, HEADER, 2, "Menu_Plate_Frame"))
title_w = text_width("HUD Settings", "Bold", 31)
header.add(label("Title", 10, 0, title_w + 4, HEADER, 3, "HUD Settings", "Menu_Title", C_TEXT))
tab_x = 10 + title_w + 10 + 8
tabs = {}
for page in DATA["pages"]:
    tw = 20 + max(text_width(page["title"], wt, 17) for wt in ("Medium", "Bold"))
    t = box(f"Tab_{page['id']}", tab_x, 0, tw, HEADER, 3)
    is_first = page is DATA["pages"][0]
    on = box("On", 0, 0, tw, HEADER, 2, visible=is_first, MouseInputEnabled=0)
    on.add(image("Glow", 0, 0, tw, HEADER, 1, IMG + "tab_on"),  # its lamp is in the image, like tab_hover's
           label("Text", 0, 0, tw, HEADER, 3, page["title"], "Menu_Tab_Bold", C_SELECTED, "center"))
    c = click("Click", 0, 0, tw, HEADER, 1, None, IMG + "tab_hover")
    t.add(c, label("Text", 0, 0, tw, HEADER, 2, page["title"], "Menu_Tab", C_TEXT, "center", visible=not is_first), on)
    header.add(t)
    tabs[page["id"]] = t
    tab_x += tw
# the right side, from the right: Close, Reset All, the version (gap 8, 6 from the edge)
close_x = HEADER_W - 6 - 20
reset_w = text_width("Reset All", "Medium", 13) + 12 + 2
reset_x = close_x - 8 - reset_w
header.add(label("Version", reset_x - 8 - 40, 0, 40, HEADER, 3, VERSION, "Menu_Tag", C_LABEL, "east"),
           key_shadow("CloseShadow", close_x, 8, 20, 20, 3),
           key("Close", close_x, 8, 20, 20, 3, "r",
               f"{CLOSE_MENU}; {popup.name}_clear; jh_m_late", font="Menu_Close",
               kind="danger", round_bg="Header"))
# Close only closes: no reload (hand-tuned in the .res, 2026-12-09; key() would add one)
child(child(header, "Close"), "Click").keys["Command"] = f"engine {CLOSE_MENU}; {popup.name}_clear; jh_m_late"
frame.add(header)

# ---------------------------------------------------------------------------------------------------------------------
# Preview column: the preview (build_preview.py, filled in further down), the Linux note, Apply Changes
# ---------------------------------------------------------------------------------------------------------------------
pv = box("PreviewColumn", WELL_X + LIST_W, WELL_Y, PREVIEW_W, LIST_H, 5)
# the preview's border draws over its panels (vgui paints a panel's border after its children), which it clips
preview_box = box("Preview", 0, 0, PREVIEW_W, PREVIEW_H, 1, MouseInputEnabled=0, PaintBackground=1,
                  BGColor_Override="Button_Popover_Background", PaintBorder=1, border="InnerShadowBorder")
pv.add(bordered("Line", 0, 0, 2, LIST_H, 9, B_COLUMN_LINE),   # a texel wide, the edge colour, like the mockup's border-l
       preview_box, fill("PreviewEdge", 0, PREVIEW_H, PREVIEW_W, 1, 2, C_EDGE))


def _any_broken(o):
    """Whether the mockup marks any setting, group or section brokenOnLinux."""
    if isinstance(o, dict):
        return bool(o.get("brokenOnLinux")) or any(_any_broken(v) for v in o.values())
    return isinstance(o, list) and any(_any_broken(v) for v in o)


# the Linux note shows only on Linux, and only while some setting is marked
LINUX_NOTE = _any_broken(DATA["pages"])


def linux_shift(y):
    """y, moved down 25 on Linux to make room for the Linux note while it's there."""
    return [(y, "[!$LINUX]"), (y + 25, "[$LINUX]")] if LINUX_NOTE else y


if LINUX_NOTE:
    note = box("LinuxNote", 0, PREVIEW_H + 1, PREVIEW_W, 30, 2, visible=[(0, "[!$LINUX]"), (1, "[$LINUX]")],
               MouseInputEnabled=0)
    note.add(fill("Stripe", 6, 6, 2, 13, 1, C_DANGER),
             label("Text", 14, 6, PREVIEW_W - 20, 13, 1, "Marked settings may be broken on Linux.", "Menu_Item",
                   C_LABEL))
    pv.add(note)
# the Sprays page explains the badges on its spray images (PreviewColumn.svelte), under the Linux note when it shows
LEGEND_Y = PREVIEW_H + 1
legend = box("SprayLegend", 0, linux_shift(LEGEND_Y), PREVIEW_W, 46, 2, visible=False, MouseInputEnabled=0)
for i, (kind, text) in enumerate([("fullbright", "Fullbright"), ("wallhack", "Wallhack")]):
    ly = 6 + i * (menu_controls.BADGE + 4)
    legend.add(menu_controls.spray_badge(f"Badge_{kind}", 6, ly, 1, kind),
               label(f"Text_{kind}", 6 + menu_controls.BADGE + 6, ly, 100, menu_controls.BADGE, 1, text, "Menu_Item",
                     C_LABEL))
pv.add(legend)

# Notes about the open section, under the preview (PreviewColumn.svelte's Info, SpeedoInfo.svelte). The Notes box
# reaches the footer, and the restart log shrinks it to end above the restart notice. Inside it, the Linux note's room
# (while there is one) is a static [$LINUX] key, since a logged value can't hold one. Each note set is its own scroll panel (the mockup's
# area scrolls when they don't fit), shown by jh_m_view. Mirror World's note shows only while its tile is picked too:
# its box is inside one jh_m_view shows, and the shader's log shows the note itself.
NOTES_Y = PREVIEW_H + 1
NOTES_H = LIST_H - FOOTER - NOTES_Y
INFO_W = PREVIEW_W - 12          # p-6
INFO_HEAD, INFO_LINE, INFO_NOTE = 14, 13, 12    # Menu_Info_Heading (11), Menu_Item (10), Menu_Note (9) line heights
GOOD, CLOSE, NONE = "m0reGreen", "m0reBlue", [("None", None)]
# the empty space under the preview has its own grid from its top left, sunk below the preview and the column's line
pv.add(grid_lines("Backdrop", 0, NOTES_Y, PREVIEW_W, NOTES_H, 0, "frame", 36),
       image("Sink", 0, NOTES_Y, PREVIEW_W, SINK, 1, IMG + "shadow_sink"),
       image("SinkLeft", 0, NOTES_Y, SINK_LEFT, NOTES_H, 1, IMG + "shadow_sink_left"))
notes_box = box("SectionNotes", 0, NOTES_Y, PREVIEW_W, NOTES_H, 2)
notes_tall = [("f0", "[!$LINUX]"), ("f25", "[$LINUX]")] if LINUX_NOTE else "f0"
notes_in = box("Inner", 0, linux_shift(0), "f0", notes_tall, 1, ProportionalToParent=1)
notes_box.add(notes_in)
pv.add(notes_box)


def info_notes(parent, notes, y):
    """PreviewColumn's Info: each note's heading and its lines (gap 10 between notes, 4 inside one). Returns the y
    after them."""
    for i, (title, lines) in enumerate(notes):
        y += 10 if i else 0
        lines_n = menu_kit.wrap_lines(title, INFO_W, "Bold", INFO_HEAD)
        parent.add(label(f"Title{i}", 6, y, INFO_W, INFO_HEAD * lines_n, 1, title, "Menu_Info_Heading", C_TEXT,
                         "north-west", **({"wrap": 1} if lines_n > 1 else {})))
        y += INFO_HEAD * lines_n
        for j, line in enumerate(lines):
            h = menu_kit.wrap_lines(line, INFO_W) * INFO_LINE
            parent.add(label(f"Text{i}_{j}", 6, y + 4, INFO_W, h, 1, line, "Menu_Item", C_LABEL, "north-west", wrap=1))
            y += 4 + h
    return y


def speedo_info(parent, blocks, y):
    """SpeedoInfo.svelte: each block's title and units, then a two-column list (70 wide labels, gap 6), values in
    fixed colours (a label can't follow the dynamic colours), a wrapped note under a row's values."""
    dd_x, dd_w = 6 + 70 + 6, INFO_W - 70 - 6
    for i, (title, sub, rows) in enumerate(blocks):
        y += 10 if i else 0
        tw = text_width(title, "Bold", INFO_HEAD)
        parent.add(label(f"Title{i}", 6, y, tw + 2, INFO_HEAD, 1, title, "Menu_Info_Heading", C_TEXT, "south-west"),
                   label(f"Units{i}", 6 + tw + 6, y, 60, INFO_HEAD - 1, 1, sub, "Menu_Note", C_LABEL, "south-west"))
        y += INFO_HEAD + 2
        for r, (dt, values, note) in enumerate(rows):
            y += 1 if r else 0
            if dt:
                parent.add(label(f"Label{i}_{r}", 6, y, 70, INFO_LINE, 1, dt, "Menu_Item", C_LABEL, "north-west"))
            x = dd_x
            for v, (text, colour) in enumerate(values):
                vw = text_width(text, "Bold", INFO_LINE)
                parent.add(label(f"Value{i}_{r}_{v}", x, y, vw + 2, INFO_LINE, 1, text, "Menu_Info_Value",
                                 colour or C_TEXT, "north-west"))
                x += vw + 8
            y += INFO_LINE
            if note:
                h = menu_kit.wrap_lines(note, dd_w, "Regular", INFO_NOTE) * INFO_NOTE
                parent.add(label(f"Note{i}_{r}", dd_x, y, dd_w, h, 1, note, "Menu_Note", C_LABEL, "north-west", wrap=1))
                y += h
    return y


def notes_panel(name, fill_content):
    """One note set's scroll panel, filling Notes' Inner. Its Content has no YPos, like the lists' (scroll_panel)."""
    sp = Panel(name, "CExScrollingEditablePanel", 0, 0, "f0", "f0", 1, visible=False, PaintBackground=0,
               restrict_width=0, ProportionalToParent=1)
    sp.add(settings_block("ScrollBar", XPos="rs1", YPos=0, Wide=4, Tall="f0", ZPos=1000, ProportionalToParent=1,
                          nobuttons=1).add(settings_block("Slider", PaintBackgroundType=0,
                                                          FGColor_Override="Button_Panel_Divider")))
    content = box("Content", 0, 0, PREVIEW_W, 0, 1)
    del content.keys["YPos"]
    content.keys["Tall"] = fill_content(content, 6)   # no padding below: Soldier's two blocks then just fit
    sp.add(content)
    notes_in.add(sp)
    return sp


AIRPOGO_V = "Crouched vertical airpogo. Fire at 1100, just after the speedo flashes green."
SPEEDO_NOTES = {
    "soldier": [("Dynamic Colors", "u/s", [
        ("Horizontal", [("850-1350", CLOSE), ("1050-1150", GOOD)], None),
        ("Vertical", NONE, None),
        ("Absolute", [("850-1350", CLOSE), ("1050-1150", GOOD)], None)]),
        ("Heighto Highlights", "units", [
            ("Re-Sync Double", [("1260", CLOSE)], None),
            ("Re-Sync Triple", [("2160", GOOD)], None),
            ("Max Velocity", [("7700", "m0reYellow")], None)])],
    "demoman": [("Dynamic Colors", "u/s", [
        ("Horizontal", [("700-1200", CLOSE), ("850-900", GOOD)], "Uncharged horizontal airpogo"),
        ("Vertical", [("800-1500", CLOSE), ("1100-1200", GOOD)], AIRPOGO_V),
        ("Absolute", NONE, None)])],
    "bars": [("Sweetspots", "u/s", [
        ("Horizontal", [("850-900", GOOD)], "Uncharged horizontal airpogo range"),
        ("Vertical", [("1100", GOOD)], AIRPOGO_V),
        ("", [("450", None)], "Downair timing")])],
    # the bars with Class: Soldier (SpeedoInfo.svelte's soldierBars)
    "bars_soldier": [("Sweetspots", "u/s", [
        ("Horizontal", [("1100", GOOD)], "Rocket projectile speed")])],
}
# (page, or None for any page; section) -> the panel jh_m_view shows while that section is open
section_notes = {
    (None, "jump"): notes_panel("Notes_jump", lambda c, y: info_notes(c, [
        ("Input Display", ["JumpHUD's movement and attack binds (+jh_forward, +jh_jump, +jh_attack, etc) must be used for "
                           "your inputs to be displayed."])], y)),
    (None, "jumpSoldier"): notes_panel("Notes_jumpSoldier", lambda c, y: info_notes(c, [
        ("Rocket Firing Speed Timer", ["Attack must be bound to +jh_attack, and weapon slots to jh_slot1-3 so the bar activates when "
                          "holding your rocket launcher."])], y)),
    (None, "jumpDemoman"): notes_panel("Notes_jumpDemoman", lambda c, y: info_notes(c, [
        ("Sticky Arm Timer, Pipe Timer, & Sticky Count Arm Color", [
            "Attack must be bound to +jh_attack, and weapon slots to jh_slot1-3 so these activate when holding your "
            "sticky or grenade launcher."])], y)),
}


section_notes[("speedos", "tempusSpeedo")] = notes_panel("Notes_tempusSpeedo", lambda c, y: info_notes(c, [
    ("Color, Position, & Suffix", [
        "After you change the color, position, or suffix, the hud will automatically set them every time you spawn using "
        "/speedo_yoff, /speedo_xoff, /speedocustom, and /speedosuffix."])], y))


def class_notes(c, y):
    """The bars' notes follow their Class: a box for each, which the Class's log swaps (CLASS_NOTES)."""
    tall = 0
    for name, key in (("Demoman", "bars"), ("Soldier", "bars_soldier")):
        b = box(name, 0, 0, PREVIEW_W, 0, 1, visible=name == "Demoman")
        b.keys["Tall"] = speedo_info(b, SPEEDO_NOTES[key], y)
        c.add(b)
        tall = max(tall, b.keys["Tall"])
    return tall


for sid, blocks in SPEEDO_NOTES.items():
    if sid == "bars_soldier":
        continue
    fill_ = class_notes if sid == "bars" else (lambda c, y, b=blocks: speedo_info(c, b, y))
    section_notes[("speedos", sid)] = notes_panel(f"Notes_{sid}", fill_)
_bars_notes = child(section_notes[("speedos", "bars")], "Content")
CLASS_NOTES = {"Soldier": [(child(_bars_notes, "Demoman"), "Visible", 0), (child(_bars_notes, "Soldier"), "Visible", 1)]}
shader_notes = box("Notes_shaders", 0, 0, PREVIEW_W, "f0", 1, visible=False)
mirror_note = box("MirrorWorld", 0, 0, PREVIEW_W, "f0", 1, visible=False)
info_notes(mirror_note, [("Mirror World", [
    "A & D must be bound to +jh_moveleft & +jh_moveright so your inputs are mirrored to match the screen.",
    "Audio, damage indicators, and damage numbers aren't flipped."])], 6)
shader_notes.add(mirror_note)
notes_in.add(shader_notes)
section_notes[("world", "shaders")] = shader_notes
# what picking a tile also changes: Mirror World's note
TILE_EXTRAS = {"shader": {"Mirror World": [(mirror_note, "Visible", 1)]}}
# just above the footer while jh_m_restart is logged: explains the Restart tag's arrow, like the Linux note explains
# its stripe. Apply Changes leaves it, since only a restart applies those settings.
NOTICE_H = 24
notice = box("RestartNotice", 0, LIST_H - FOOTER - NOTICE_H, PREVIEW_W, NOTICE_H, 3, visible=False,
             MouseInputEnabled=0)
notice.add(label("Icon", 6, (NOTICE_H - 12) // 2, 12, 12, 1, menu_controls.RESTART_GLYPH, "Menu_Restart", C_LABEL,
                 "center"),
           label("Text", 24, 0, PREVIEW_W - 30, NOTICE_H, 1, "Restart game to apply all changes", "Menu_Item", C_LABEL))
pv.add(notice)
# the footer: one panel the size of the whole footer (its gaps along its top and left, inside the column's lines), an
# edge above it
foot = box("Footer", 0, LIST_H - FOOTER, PREVIEW_W, FOOTER, 3, PaintBackground=1, BGColor_Override=C_SECTION)
foot.add(bordered("Frame", 0, 0, PREVIEW_W, FOOTER, 1, B_FOOTER_FRAME),   # its edge all round, like the title bar's
         grid_lines("Gaps", 1, 1, PREVIEW_W - 1, FOOTER - 1, 0, "section", 400, top=0))
aw = PREVIEW_W - 8
apply_cmd = f"alias jh_m_late; jh_reloadkeymaterials; jh_m_pending_clear; {popup.name}_clear; {CLOSE_MENU}"
apply_key = box("Apply", 4, 5, aw, 36, 2)
lit = box("Lit", 0, 0, aw, 36, 12, visible=False, MouseInputEnabled=0)
lit.add(image("Face", 0, 0, aw, 36, 1, IMG + "lit"), *raised_edge(B_LIT_RAISED),
        label("Text", 0, 0, aw, 36, 11, "Apply Changes", "Menu_Section", "Menu_Lit_Text", "center"))
apply_key.add(image("Face", 0, 0, aw, 36, 1, IMG + "key"), *raised_edge(B_RAISED),
              click("Click", 0, 0, aw, 36, 10, apply_cmd, hover_image("ring", (aw, 36, False)),
                    down=menu_kit.B_BUTTON_DOWN),
              label("Text", 0, 0, aw, 36, 11, "Apply Changes", "Menu_Section", C_TEXT, "center"), lit,
              # while there are changes: the lit key's own click, brighter on hover
              click("ClickLit", 0, 0, aw, 36, 13, apply_cmd, IMG + "lit_hover", visible=False,
                    down=menu_kit.B_BUTTON_DOWN),
              label("TextLit", 0, 0, aw, 36, 14, "Apply Changes", "Menu_Section", "Menu_Lit_Text", "center",
                    visible=False))
foot.add(key_shadow("ApplyShadow", 4, 5, aw, 36, 1), apply_key)
pv.add(foot)
frame.add(pv)
pending.value("jh_m_pending_on", [(lit, "Visible", 1), (child(apply_key, "ClickLit"), "Visible", 1),
                                  (child(apply_key, "TextLit"), "Visible", 1)])
restart.value("jh_m_restart_on", [(notice, "Visible", 1), (notes_box, "Tall", NOTES_H - NOTICE_H)])

# ---------------------------------------------------------------------------------------------------------------------
# Reset All (in the header, its dialog in the frame)
# ---------------------------------------------------------------------------------------------------------------------
def chain(name, commands, limit=400):
    """Alias lines running commands in order, split into name, name_2, ... so no line is too long."""
    parts, cur = [], []
    for c in commands:
        if cur and len("; ".join(cur + [c])) > limit:
            parts.append(cur)
            cur = []
        cur.append(c)
    parts.append(cur)
    names = [name] + [f"{name}_{i}" for i in range(2, len(parts) + 1)]
    assert all(len(n) <= 31 for n in names), name
    return [f'alias {names[i]} "' + "; ".join(p + ([names[i + 1]] if i + 1 < len(parts) else [])) + '"'
            for i, p in enumerate(parts)]


menu.origin = (RIM, RIM)   # the header's
ra_ctl, ra_shadow = reset_control(menu, "ResetAll", reset_x, 8, "Reset All", "Reset all settings?",
                                  "Every setting will be reset to default. This cannot be undone!", "jh_m_reset_all")
header.add(ra_shadow, ra_ctl)

# ---------------------------------------------------------------------------------------------------------------------
# Pages and sections
# ---------------------------------------------------------------------------------------------------------------------
CONTROL_ROWS = {"buttons", "grid", "tiles", "dropdown", "fonts", "glyphs", "sprays"}


def font_scheme_name(font):
    return "Menu_Font_" + re.sub(r"[^A-Za-z0-9]", "", font)


# ---------------------------------------------------------------------------------------------------------------------
# Colour pickers: the colour settings in a list share pickers (one per kind of picker: its extras, a speedo's dynamic
# colours, the Default swatch's look), which saves most of the menu's panels. Opening one:
# - jh_m_<id>_b points the picker's commands (jh_m_c<k>_<colour>) at this setting's (jh_m_<id>_p_<colour>),
# - the open alias logs where the picker goes (jh_m_pop),
# - jh_m_c<k>s_<default> logs the picker's picked item as the default (jh_m_psel, through jh_m_c<k>l_<colour>), then
#   exec'ing jh_m_<id>_o.txt runs the one for the setting's real value: picking a colour writes that alias's name there.
#   Empty means the default. Each also points jh_m_c<k>_re at its colour's command (jh_m_c<k>_<colour>), which the
#   pinned Selected tile runs, so clicking the picked colour picks it again.
# ---------------------------------------------------------------------------------------------------------------------
psel = LogFile("jh_m_psel")
pickers = {}        # (Content, extras, dynamic ids, Default look) -> {"k", "pop"}
picker_of = {}      # setting id -> its picker's panel
word_files = {}     # setting id -> its file holding one alias name (exec'd)
color_lines = []


def shared_color(sid, s, w, y):
    if s["type"] == "speedoColor":
        default, extras, look_default = s["default"], ("Dynamic", "Rainbow"), "m0reWhite"
        dynamic, dyn_ids = [colour_name(SETTINGS[d]["default"]) for d in s["dynamicIds"]], tuple(s["dynamicIds"])
    else:
        default, extras = colour_name(s["default"]), tuple(s.get("extras") or ())
        look_default = scheme_colour(s.get("defaultLook", "bg-m0re-white"))
        dynamic, dyn_ids = None, ()
    row, c, opened, look = color_row(sid, s["label"], w, y, default, extras, dynamic)
    bw, bh = picker_size(extras)
    key_ = (id(menu.page), extras, dyn_ids, look_default)
    if key_ not in pickers:
        k = len(pickers)
        pop, b = menu.new_popover(f"Picker{k}", bw, bh)
        selection = color_picker(menu, b, extras, look_default, dynamic, lambda v, k=k: f"jh_m_c{k}_{v[:4].lower()}",
                                 f"{popup.name}_clear", None, again=f"jh_m_c{k}_re")
        for v in [*extras, *COLORS]:
            v4 = v[:4].lower()
            psel.value(f"jh_m_c{k}l_{v4}", selection(v))
            color_lines.append(f'alias jh_m_c{k}s_{v4} "jh_m_c{k}l_{v4}; alias jh_m_c{k}_re jh_m_c{k}_{v4}; alias jh_m_psel_show testhudanim {anim_event(f"jh_m_c{k}l_{v4}")}"')
            color_lines.append(f'alias jh_m_c{k}_{v[:4].lower()} ""')     # until a picker is opened
        color_lines.append(f'alias jh_m_c{k}_re ""')     # until a picker is opened
        pickers[key_] = dict(k=k, pop=pop)
    k, pop = pickers[key_]["k"], pickers[key_]["pop"]
    picker_of[sid] = pop
    ox, oy = menu.origin
    x = w - RIGHT - SWATCH_W
    open_alias = menu.place(pop, menu.alias("open", sid), ox + x + SWATCH_W - bw, oy + y + 22, bw, bh, opened)
    log = LogFile(menu.alias(sid))
    word = word_files[sid] = f"jh_m_{short(sid)}_o"
    binds = []
    for v in [*extras, *COLORS]:
        v4 = v[:4].lower()                                  # 4 letters: Grey and Green
        log_alias = log.value(menu.alias(sid, v4), [] if v == default else look(v))
        PICKS[(sid, v)] = log_alias
        pick = f"jh_m_{short(sid)}_p_{v4}"
        cmds = [real_command(sid, v), log_alias, f"{word}_clear", f"{word}_log", f"echo jh_m_c{k}s_{v4}", "console_unlog",
                "" if sid in APPLIES_NOW else "jh_m_pending_on", f"{popup.name}_clear"] + (["jh_m_speedo_reload"] if sid in SPEEDO_RELOAD else [])
        cmds.append(tint(sid, log_alias))
        cmds.append(f"testhudanim {anim_event(log_alias)}")     # the picker's tiles run jh_m_refresh after it
        color_lines.extend(chain(pick, [cm for cm in cmds if cm]))
        binds.append(f"alias jh_m_c{k}_{v4} {pick}")
    color_lines.extend(chain(f"jh_m_{short(sid)}_b", binds))
    c.keys["Command"] = (f"engine jh_m_{short(sid)}_b; {open_alias}; jh_m_c{k}s_{default[:4].lower()}; "
                         f"exec jumphud/{word}.txt; {RELOAD}")
    # for a shownWhen row above it: where the picker goes and what opens it, so a copy can open higher (hide_row)
    color_opens[sid] = dict(pop=pop, x=ox + x + SWATCH_W - bw, y=oy + y + 22, w=bw, h=bh, opened=opened, click=c,
                            alias=open_alias)
    return row, ROW


color_opens = {}     # colour setting id -> its picker's place and its row's click (shared_color)


def hide_row(s, row, ry, rh, body, cont, later, content, content_h, top, bh):
    """The mockup's shownWhen: the row only shows while another setting has a value. Every other value's log hides it
    and moves what's under it up by its height: the rest of the section's body, the section's and body's heights, the
    sections after it and the Content's shadow. A colour row under it gets a copy of its click that opens its picker that
    much higher (a logged value can't hold a command, which has spaces), and the log swaps the clicks. Returns the
    log's changes."""
    ch = [(row, "Visible", 0)]
    for c in body.children:
        cy = c.keys.get("YPos")
        if isinstance(cy, int) and cy >= ry + rh:
            ch.append((c, "YPos", cy - rh))
        elif c.name in ("Backdrop", "SinkLeft"):
            ch.append((c, "Tall", bh - rh))
        if isinstance(cy, int) and cy >= ry + rh and c.name in color_opens:
            o = color_opens[c.name]
            saved = menu.section, menu.content_h
            menu.section = (top, top + SECTION + bh - rh)
            menu.content_h = max(content_h - rh, LIST_H)
            alias = menu.place(o["pop"], menu.alias("opens", c.name), o["x"], o["y"] - rh, o["w"], o["h"], o["opened"])
            menu.section, menu.content_h = saved
            old = o["click"]
            new = Panel(old.name + "_S", old.keys["ControlName"], visible=False)
            new.keys.update({k: v for k, v in old.keys.items() if k not in ("FieldName", "Visible")})
            new.keys["Command"] = old.keys["Command"].replace(o["alias"] + ";", alias + ";")
            assert new.keys["Command"] != old.keys["Command"], c.name
            for sub in old.children:
                new.add(Panel(sub.name, sub.keys["ControlName"], **{k: v for k, v in sub.keys.items()
                                                                    if k not in ("ControlName", "FieldName")}))
            old.parent.add(new)
            ch += [(old, "Visible", 0), (new, "Visible", 1)]
        elif isinstance(cy, int) and cy >= ry + rh:
            # other popovers (lists, glyphs, sprays) would need the same copy
            kind = SETTINGS.get(c.name, {}).get("control")
            assert kind not in ("dropdown", "fonts", "glyphs", "sprays"), f"{s['id']} hides a row above {c.name}'s popover"
    ch += [(body, "Tall", bh - rh), (cont, "Tall", SECTION + bh - rh)]
    ch += [(sec_box, "YPos", sec_box.keys["YPos"] - rh) for sec_box in later]
    # The Content keeps its full height: TF2 sets the scroll range before a reload applies a new one, so a row shown while
    # the menu is open left the list's end out of reach. While the row is hidden the list ends rh units lower, on the grid
    ch.append((child(content, "Drop"), "YPos", content_h - rh))
    return ch


def position_aliases(sid):
    """The Tempus speedo's vertical (y) or horizontal (x) position, which has no row: the in-game Speedo Position menu
    (build_slot_menus.py) runs these. jh_m_ty_p<n> picks a position: it runs the HUD's alias, logs
    the preview, and saves jh_m_ty_s<n>, which points the menu's steps (jh_m_ty_k<i>: -.10, -.01, +.01, +.10) at the positions
    they'd go to, and tells it what to show (jh_slm_y_<n>). x also has Center (c). The saved one is exec'd with this menu's cfg, so
    the steps are right after a restart, without sending the server anything. Until one is picked nothing is sent, and the steps
    and the preview start from the plugin's default."""
    a = POSITIONS[sid]
    log = LogFile(menu.alias(sid))
    word = word_files[sid] = f"jh_m_{short(sid)}_o"

    def keys_to(v, to):
        return (f'alias jh_m_t{a}_s{v} "' + "; ".join(f"alias jh_m_t{a}_k{i} jh_m_t{a}_p{n}" for i, n in enumerate(to))
                + f'; jh_slm_{a}_{v}"')

    for v in range(101) if a == "y" else TS.XS:
        alias = PICKS[(sid, TS.value(v))] = log.value(menu.alias(sid, str(v)), [])      # the preview's changes are added to it
        color_lines.append(keys_to(v, TS.steps(v)))
        color_lines.extend(chain(f"jh_m_t{a}_p{v}", [
            real_command(sid, TS.value(v)), alias, f"{word}_clear", f"{word}_log", f"echo jh_m_t{a}_s{v}", "console_unlog",
            f"jh_m_t{a}_s{v}", f"{popup.name}_clear"]))
    color_lines.append(keys_to("d", TS.steps(TS.DEFAULT if a == "y" else None)))     # none picked
    color_lines.extend(f'alias jh_m_t{a}_k{i} ""' for i in range(4))      # defined for the checks; the next lines set them
    startup_lines.extend([f"jh_m_t{a}_sd", f"exec jumphud/{word}.txt"])


def button_row(sid, s, w, y):
    """The button that opens an in-game slot key menu (build_slot_menus.py): it closes this menu and the pause menu first. Not the
    menu's own bind, which would close it if it was already open."""
    alias = f"jh_m_{s['opens']}menu"
    color_lines.append(f'alias {alias} "{CLOSE_MENU}; {popup.name}_clear; jh_m_late; gameui_hide; jh_slm_{s["opens"]}_show"')
    for i in s["sets"]:
        position_aliases(i)
    return menu_button(sid, s["label"], w, y, s["notes"], alias, s["text"])


def spawn_row(sid, s, w, y):
    """The Tempus speedos to enable on spawn (the mockup's speedoToggles). jh_m_ts_p_<speedos> picks a set: it saves it, logs the
    row and the preview, and runs jh_m_ts_s_<speedos>, which points the keys (jh_m_ts_k<letter>) at the sets they'd go
    to, and jh_m_ts_match at the background Height that fits this one (matchTempusHeight in the mockup; none on leaves the
    Height alone). The Height needs a HUD reload, so that lights Apply Changes. Like position_aliases, the last one is exec'd with
    this menu's cfg, so the keys are right after a restart."""
    row, h, ons = speedo_toggles(sid, s["label"], w, y, "HVA", s["default"], [f"jh_m_ts_k{c.lower()}" for c in "HVA"])
    log = LogFile(menu.alias(sid))
    word = word_files[sid] = f"jh_m_{short(sid)}_o"
    for v, n in TS.SPAWN.items():
        alias = log.value(menu.alias(sid, n), [(on, "Visible", int(c in v)) for c, on in zip("HVA", ons)
                                               if (c in v) != (c in s["default"])])
        PICKS[(sid, v)] = alias
        after = {c: "".join(x for x in "HVA" if (x in v) != (x == c)) for c in "HVA"}
        color_lines.append(f'alias jh_m_ts_s_{n} "' + "; ".join(
            f"alias jh_m_ts_k{c.lower()} jh_m_ts_p_{TS.SPAWN[to]}" for c, to in after.items())
            + f'; alias jh_m_ts_match jh_m_ts_l{len(v)}"')
        color_lines.extend(chain(f"jh_m_ts_p_{n}", [
            real_command(sid, v), alias, f"{word}_clear", f"{word}_log", f"echo jh_m_ts_s_{n}", "console_unlog",
            f"jh_m_ts_s_{n}", "jh_m_ts_match", f"testhudanim {anim_event(alias)}", f"{popup.name}_clear"]))
    lines = SETTINGS["tempusSpeedoLines"]["options"]
    color_lines.append('alias jh_m_ts_l0 ""')
    for i, option in enumerate(lines):
        color_lines.append(f'alias jh_m_ts_l{i + 1} "{real_command("tempusSpeedoLines", option)}; '
                           f'{menu.alias("tempusSpeedoLines", f"o{i}")}; jh_m_pending_on; '
                           f'testhudanim {anim_event(menu.alias("tempusSpeedoLines", f"o{i}"))}"')
    color_lines.extend(f'alias jh_m_ts_{k} ""' for k in ("kh", "kv", "ka", "match"))   # the next lines set them
    startup_lines.extend([f"jh_m_ts_s_{TS.SPAWN[s['default']]}", f"exec jumphud/{word}.txt"])
    return row, h


def hidden_by_default(s):
    """Whether a shownWhen row is hidden until the setting it follows changes."""
    cond = s.get("shownWhen")
    return bool(cond) and SETTINGS[cond["id"]]["default"] != cond["value"]


startup_lines = []   # run at the end of jh/menu/settings_menu.cfg


def build_row(sid, s, w, y, broken):
    """One setting's row. Returns (row, height)."""
    if s["type"] == "button":
        return button_row(sid, s, w, y)
    spec = SPECS[sid]
    kind = s["type"]
    # a note (a second line under the label) is only built for toggles so far
    assert not s.get("note") or kind == "toggle", f"{sid}: a note on a {kind} row isn't built yet"
    if kind == "toggle":
        if spec.get("kind") == "cvar":
            row, h = cvar_toggle(menu, sid, s["label"], w, y, spec["cvar"], note=s.get("note"),
                                opposite=spec["opposite"])
        else:
            row, h = toggle(menu, sid, s["label"], w, y, default=s["default"], note=s.get("note"))
    elif kind == "speedoToggles":
        row, h = spawn_row(sid, s, w, y)
    elif s.get("control") == "opacity":
        row, h = step_slider(menu, sid, s["label"], w, y, s["options"], s["default"], ("20%", "100%"))
    elif s.get("control") == "steps":
        row, h = step_slider(menu, sid, s["label"], w, y, s["options"], s["default"], (s["options"][0], s["options"][-1]),
                             show_value=True)
    elif kind == "slider":
        row, h = slider(menu, sid, s["label"], w, y, spec["cvar"], s["min"], s["max"])
    elif kind in ("color", "speedoColor"):
        row, h = shared_color(sid, s, w, y)
    elif s["control"] == "buttons":
        row, h = segments(menu, sid, s["label"], w, y, s["options"], s["default"],
                          stacked=stacked_buttons(s))
    elif s["control"] == "grid":
        row, h = grid(menu, sid, s["label"], w, y, s["options"], s["default"], columns=s.get("columns", 2))
    elif s["control"] == "tiles":
        row, h = tiles(menu, sid, s["label"], w, y, s["options"], s["default"],
                       [preview_image(sid, o) for o in s["options"]], label_hidden=s.get("isLabelHidden", False),
                       extras=TILE_EXTRAS.get(sid))
    elif s["control"] == "dropdown":
        row, h = dropdown(menu, sid, s["label"], w, y, s["options"], s["default"])
    elif s["control"] == "fonts":
        row, h = dropdown(menu, sid, s["label"], w, y, s["options"], s["default"],
                          fonts={f: font_scheme_name(f) for f in s["options"]}, max_rows=FONT_ROWS, list_w=FONT_LIST_W,
                          groups=s.get("optionGroups"), keys=SA.FONT_KEYS)
    elif s["control"] == "glyphs":
        row, h = glyphs(menu, sid, s["label"], w, y, s["options"], s["default"], font=GLYPH_FONT)
    elif s["control"] == "sprays":
        slot_n = sid[-1]   # tempusSpray<n>: the Default item shows the slot's own decal (sprays/default_<n>)
        images = [spray_image(f"default_{slot_n}" if o == "Default" else o) for o in s["options"]]
        strips = [spray_strip(o) for o in s["options"]]
        row, h = sprays(menu, sid, s["label"], w, y, s["options"], s["default"], images,
                        DATA["tempusSprayDefaults"][sid], strips)
    else:
        raise ValueError(f"{sid}: no control for {s}")
    if s.get("tags"):
        lbl = next((c for c in row.children if c.name == "Label"), None)
        if lbl is not None:
            tags_at(row, LABEL_X + text_width(s["label"], "Regular", 14), lbl.keys["YPos"], lbl.keys["Tall"], s["tags"],
                    z=12)
    if broken:
        stripe = linux_stripe()
        stripe.keys["Tall"] = h
        row.add(stripe)
    return row, h


PREVIEWS = Path(DATA["repo"]) / "src/lib/assets/previews"
_previews = []


def preview_image(sid, option):
    name = f"{sid}-{option.lower().replace(' ', '-')}"
    _previews.append((sid, option, name))
    return f"logos/jh/settings/previews/{name.replace('-', '_').lower()}"


def write_previews():
    """Each tile's image: the mockup's preview, cropped like its object-cover (or fitted, object-contain) to the tile's
    image area (68 x 52), then stretched to a 128 x 128 texture, which the ImagePanel scales back."""
    from PIL import Image
    tw, th = 68, 52
    for sid, option, name in _previews:
        if option == "Mirror World":
            flipped("shader_mirror_world", "shader_none", "made by tools/build_settings_menu.py", "logos/jh/settings/previews")
            continue
        src = Image.open(PREVIEWS / f"{name}.webp").convert("RGBA")
        if sid in SA.CONTAIN:
            canvas = Image.new("RGBA", (tw * 8, th * 8), (42, 43, 36, 255))   # bg-dev-surface
            scale = min(canvas.width / src.width, canvas.height / src.height)
            fit = src.resize((round(src.width * scale), round(src.height * scale)), Image.LANCZOS)
            left = canvas.width - fit.width if sid in SA.ALIGN_RIGHT else (canvas.width - fit.width) // 2
            canvas.alpha_composite(fit, (left, (canvas.height - fit.height) // 2))
            img = canvas
        else:
            scale = max(tw / src.width, th / src.height)
            cw, ch = tw / scale, th / scale
            left = 0 if (sid, option) in SA.ALIGN_LEFT else (src.width - cw) / 2
            img = src.crop((round(left), round((src.height - ch) / 2), round(left + cw), round((src.height + ch) / 2)))
        img = img.resize((128, 128), Image.LANCZOS)
        px = img.load()
        rows = [[px[x, y] for x in range(128)] for y in range(128)]
        texture(name.replace("-", "_").lower(), 128, 128, rows,
                f"HUD Settings menu: the {option} tile of {sid} (made by tools/build_settings_menu.py from the mockup's "
                f"previews). Stretched; the tile scales it back. DXT1, since photos look the same compressed.",
                folder="logos/jh/settings/previews", compress=True)


# ---------------------------------------------------------------------------------------------------------------------
# The Sprays page: spray thumbnails, a group's intro line, and the binds lists (GroupList.svelte's info)
# ---------------------------------------------------------------------------------------------------------------------
SPRAY_PLACEHOLDER = IMG + "spray_placeholder"
SPRAY_VMTS = HUD / "materials/vgui" / IMG / "sprays"
_spray_previews = {}


def spray_image(name):
    """A spray's thumbnail (SprayThumb.svelte): its hand-made preview VMT in logos/jh/settings/sprays/ (an UnlitGeneric
    copy of the spray's texture, since the LightmappedGeneric decals draw black in vgui; default_<n> for a slot's own
    decal), else the mockup's spray-<name>.webp if it has one, else a quiet checkerboard."""
    if (SPRAY_VMTS / f"{name.lower()}.vmt").exists():
        return f"{IMG}sprays/{name.lower()}"
    slug = f"spray-{name.lower().replace(' ', '-')}"
    if (PREVIEWS / f"{slug}.webp").exists():
        _spray_previews[slug] = name
        return f"logos/jh/settings/previews/{slug.replace('-', '_')}"
    return SPRAY_PLACEHOLDER


def spray_strip(name):
    """A version's own image for its slim tile in a spray picker (SprayThumb.svelte's spray-strip-<name>.webp): a 4:1
    <name>_strip VMT in logos/jh/settings/sprays/, when the middle of its texture isn't the part to show. None: the
    tile shows the middle of its thumbnail."""
    return f"{IMG}sprays/{name.lower()}_strip" if (SPRAY_VMTS / f"{name.lower()}_strip.vmt").exists() else None


def write_spray_textures():
    """The checkerboard (bg-dev-bg squares on bg-dev-surface, as they show), and any spray thumbnails, square."""
    from PIL import Image
    dark, light = (31, 32, 27, 255), (42, 43, 36, 255)
    rows = [[dark if (x // 8 + y // 8) % 2 == 0 else light for x in range(64)] for y in range(64)]
    texture("spray_placeholder", 64, 64, rows, "HUD Settings menu: a spray with no thumbnail yet, a checkerboard "
            "(made by tools/build_settings_menu.py). Scaled.")
    for slug, name in _spray_previews.items():
        src = Image.open(PREVIEWS / f"{slug}.webp").convert("RGBA")
        side = min(src.size)
        img = src.crop(((src.width - side) // 2, (src.height - side) // 2, (src.width + side) // 2,
                        (src.height + side) // 2)).resize((128, 128), Image.LANCZOS)
        px = img.load()
        texture(slug.replace("-", "_"), 128, 128, [[px[x, y] for x in range(128)] for y in range(128)],
                f"HUD Settings menu: the {name} spray's thumbnail (made by tools/build_settings_menu.py from the mockup's "
                f"previews). DXT1.", folder="logos/jh/settings/previews", compress=True)


TEXT_W = LIST_W - LABEL_X - RIGHT   # text indented like the settings (pl-14 pr-6)
LINE = 13                           # a wrapped Menu_Item line: TF2 spaces lines by the font's tall


def text_lines(text, width=TEXT_W):
    """How many lines text wraps to in Menu_Item (Regular, 13), word by word like a label with "wrap" "1"."""
    return menu_kit.wrap_lines(text, width)


def intro_height(g):
    """A group's intro line (GroupList.svelte: pt-2, the text, pb-4)."""
    return 2 + text_lines(g["intro"]) * LINE + 4 if g.get("intro") else 0


def wrapped(name, x, y, w, text, colour=C_LABEL):
    return label(name, x, y, w, text_lines(text, w) * LINE, 1, text, "Menu_Item", colour, "north-west", wrap=1)


def command_field(name, x, y, w, command):
    """A command (CommandField.svelte), 12 tall, in the scheme's Default font, which the Mono Font setting sets
    (resource/ui/custom/fonts/font_mono_cs_*.res), so it's in the HUD's mono font like the mockup's.
    The mockup's is a field to copy from, but the keyboard never reaches a text panel on these menus, so Ctrl+C can't
    work, and the copyable ones take the list's scroll wheel or can only be copied awkwardly (the test bed's Text fields,
    user-tested 2026-12-09, tools/settings_test_bed.md). So clicking it prints the command to the console and opens
    the console, where it can be copied. Its click is 1 unit bigger all round, with a colour control's hover outline.
    A button passes the wheel on to its parent, so the list still scrolls over it."""
    field = box(name, x - 1, y - 1, w + 2, 14, 2)
    return field.add(label("Text", 1, 1, w, 12, 1, command, "Default", C_TEXT, inset=3, PaintBackground=1,
                           BGColor_Override=C_MENU),
                     bordered("Edge", 1, 1, w, 12, 2, "Menu_Tag"),
                     click("Click", 0, 0, w + 2, 14, 3, f"echo {command}; showconsole",
                           hover_image("outline", (w + 2, 14)), reload=False))


def swatch_box(name, x, y, size, look):
    """A small outlined square: a colour (or the rainbow) or a spray's thumbnail."""
    sw = box(name, x, y, size, size, 1, MouseInputEnabled=0)
    if look == "Rainbow":
        sw.add(image("Look", 0, 0, size, size, 1, IMG + "rainbow"))
    elif look in COLORS:
        sw.add(fill("Look", 0, 0, size, size, 1, f"m0re{look}"))
    else:
        sw.add(image("Look", 0, 0, size, size, 1, look))
    return sw.add(bordered("Edge", 0, 0, size, size, 3, B_SWATCH_SMALL))


def spray_binds(y):
    """SprayBinds.svelte: +jh_spraypaint and the menu that picks its colour (cfg/jh/binds/slotmenus.cfg), then every
    +jh_spraypaint_<colour> bind (rainbow first, like cfg/jh/core/spraylist.cfg), 2 columns, each with its colour, under an example. Returns (panel, height)."""
    p = box("SprayBinds", 0, y, LIST_W, 0, 1)
    yy = 2
    text = "Bind a key to spray and a key to pick the color in-game."  # SprayBinds.svelte's text
    p.add(wrapped("MenuText", LABEL_X, yy, TEXT_W, text))
    yy += text_lines(text) * LINE + 4
    for name, what, command in (("Spray", "Spray:", "bind t +jh_spraypaint"), ("Menu", "Pick color:", "bind c jh_spraypaintmenu")):
        p.add(label(f"{name}Label", LABEL_X, yy, 70, LINE, 1, what, "Menu_Item", C_LABEL),
              command_field(f"{name}Cmd", LABEL_X + 72, yy, TEXT_W - 72, command))
        yy += LINE + 4
    text = "The menu needs your slot keys bound to jh_slot1 to jh_slot10."
    p.add(wrapped("KeysText", LABEL_X, yy, TEXT_W, text))
    yy += text_lines(text) * LINE + 4 + 6
    text = "Or bind a key to a single color."
    p.add(wrapped("Text", LABEL_X, yy, TEXT_W, text))
    yy += text_lines(text) * LINE + 4
    p.add(label("Example", LABEL_X, yy, 70, LINE, 1, "For example:", "Menu_Item", C_LABEL),
          command_field("ExampleCmd", LABEL_X + 72, yy, TEXT_W - 72, "bind t +jh_spraypaint_blue"))
    yy += LINE + 4
    col_w = (TEXT_W - 2) // 2
    looks = ["Rainbow", *COLORS]
    for i, look in enumerate(looks):
        cx, cy = LABEL_X + (i % 2) * (col_w + 2), yy + (i // 2) * (12 + 2)
        p.add(swatch_box(f"Swatch_{look}", cx, cy, 12, look),
              command_field(f"Cmd_{look}", cx + 15, cy, col_w - 15, f"+jh_spraypaint_{look.lower()}"))
    rows = -(-len(looks) // 2)
    yy += rows * 12 + (rows - 1) * 2 + 4
    # the FB and WH versions (cfg/jh/binds/spraypaint.cfg): a compact badge before each example, 2 units apart like the mockup
    text = "You can also bind fullbright and wallhack sprays as follows."
    p.add(wrapped("AltText", LABEL_X, yy, TEXT_W, text))
    yy += text_lines(text) * LINE + 4
    bw = menu_controls.BADGE_COMPACT
    fw = (TEXT_W - 2 * bw - 3 * 2) // 2
    for j, (kind, suffix) in enumerate((("fullbright", "FB"), ("wallhack", "WH"))):
        bx = LABEL_X + j * (bw + 2 + fw + 2)
        p.add(menu_controls.spray_badge(f"AltBadge_{suffix}", bx, yy, 1, kind, compact=True),
              command_field(f"AltCmd_{suffix}", bx + bw + 2, yy, fw, f"+jh_spraypaint_blue{suffix}"))
    yy += 12
    p.keys["Tall"] = yy
    return p, yy


def spray_menu_bind(y):
    """SprayMenuBind.svelte: the in-game spray menu's bind (cfg/jh/binds/slotmenus.cfg), its instructions around an example
    bind like spray_binds'. Returns (panel, height)."""
    p = box("SprayMenuBind", 0, y, LIST_W, 0, 1)
    yy = 2
    text = "Opens a menu of sprays to use with your slot keys. The same key closes it."  # SprayMenuBind.svelte's text
    p.add(wrapped("Text", LABEL_X, yy, TEXT_W, text))
    yy += text_lines(text) * LINE + 4
    p.add(label("Example", LABEL_X, yy, 70, LINE, 1, "For example:", "Menu_Item", C_LABEL),
          command_field("ExampleCmd", LABEL_X + 72, yy, TEXT_W - 72, "bind g jh_spraymenu"))
    yy += LINE + 4
    text = "Needs your slot keys bound to jh_slot1 to jh_slot10."
    p.add(wrapped("KeysText", LABEL_X, yy, TEXT_W, text))
    yy += text_lines(text) * LINE + 4
    p.keys["Tall"] = yy
    return p, yy


def tempus_spray_binds(y):
    """TempusSprayBinds.svelte: an sm_spray bind for each spray in cfg/jh/core/spraylist.cfg, 2 columns of textures: its 44
    thumbnail and name, then its bind, with its FB and WH binds under it (they share its image). Each row of 2 is as tall
    as its taller texture. Returns (panel, height)."""
    p = box("TempusSprayBinds", 0, y, LIST_W, 0, 1)
    yy = 2
    text = "Commands to spray surfaces on Tempus servers."  # TempusSprayBinds.svelte's text
    p.add(wrapped("Text", LABEL_X, yy, TEXT_W, text))
    yy += text_lines(text) * LINE + 4
    col_w = (TEXT_W - 2) // 2
    fams = menu_controls.spray_families(DATA["tempusSprayNames"])
    for k in range(0, len(fams), 2):
        row_h = 0
        for j, (name, versions) in enumerate(fams[k:k + 2]):
            cx = LABEL_X + j * (col_w + 2)
            thumb = swatch_box(f"Thumb_{name}", cx, yy, 44, spray_image(name))
            if menu_controls.spray_kind(name):
                thumb.add(menu_controls.spray_badge("Badge", 44 - 2 - menu_controls.BADGE, 2, 4,
                                                    menu_controls.spray_kind(name)))
            p.add(thumb, label(f"Name_{name}", cx + 48, yy, col_w - 48, 44, 1, name, "Menu_Item", C_TEXT))
            for m, bind in enumerate([name] + versions):
                by, kind = yy + 46 + m * 14, menu_controls.spray_kind(bind) if m else None
                bw = menu_controls.BADGE_COMPACT + 2 if kind else 0  # a version's compact badge after its field
                p.add(command_field(f"Cmd_{bind}", cx, by, col_w - bw, f"sm_spray {bind}"))
                if kind:
                    p.add(menu_controls.spray_badge(f"Badge_{bind}", cx + col_w - menu_controls.BADGE_COMPACT, by, 1,
                                                    kind, compact=True))
            row_h = max(row_h, 44 + 2 + (1 + len(versions)) * 14 - 2)
        yy += row_h + 6
    yy -= 6 if fams else 0
    p.keys["Tall"] = yy
    return p, yy


INFO = {"sprayBinds": spray_binds, "sprayMenuBind": spray_menu_bind, "tempusSprayBinds": tempus_spray_binds}


def info_height(g):
    return INFO[g["info"]](0)[1] if g.get("info") else 0


def group_heading(body, y, w, title, tags):
    """A group's heading (GroupList.svelte): 24 tall, its text 3 down, with tags."""
    body.add(label(f"Group_{re.sub(r'[^A-Za-z0-9]', '', title)}_{y}", 6, y + 3, w - 12, 21, 1, title, "Menu_Group", C_TEXT))
    if tags:
        holder = box(f"GroupTags_{y}", 0, y + 3, w, 21, 1, MouseInputEnabled=0)
        tags_at(holder, 6 + text_width(title, "Bold", 18), 0, 21, tags)
        body.add(holder)


def section_height(sec):
    """An open section's body height: its groups' headings and rows, and 4 below (GroupList.svelte's pb-4)."""
    y = 0
    for g in sec["groups"]:
        if g.get("title"):
            y += ROW
        y += intro_height(g)
        for s in g["settings"]:
            y += {"tiles": (0 if s.get("isLabelHidden") else ROW) + -(-len(s.get("options", [])) // 4) * 72,
                  "grid": -(-len(s.get("options", [])) // s.get("columns", 2)) * ROW,
                  "sprays": NOTE_ROW, "opacity": NOTE_ROW, "steps": NOTE_ROW}.get(s.get("control"), None) or (
                NOTE_ROW if s.get("note") or s["type"] == "button" else
                ROW + 10 if s["type"] == "slider" else
                ROW * 2 if s.get("control") == "buttons" and stacked_buttons(s) else ROW)
        y += info_height(g)
    return y + 4


def scroll_panel(name, visible, content_h):
    """A page's list in one state (each open section has its own, so its content never moves). Returns its Content: one
    box holding everything, with no YPos. A hud_reloadscheme (every click) puts each panel back where its .res says, but
    the scroll bar keeps its value, so content placed directly in the list jumped back to the top while the bar stayed
    scrolled. A panel with no YPos keeps its position (Panel::ApplySettings). TF2 measures the scroll height from the
    Content's height: at least the list's, so a popover has room below a short section. A thin scroll bar sits in the list's right margin
    (controls are 6 from the right). restrict_width 0: by default every child is made narrower by the scroll bar's
    width, shown or not (CExScrollingEditablePanel::PerformLayout)."""
    lst = Panel(name, "CExScrollingEditablePanel", WELL_X, WELL_Y, LIST_W, LIST_H, 30, visible=visible, PaintBackground=0,
                restrict_width=0)
    lst.add(settings_block("ScrollBar", XPos="rs1", YPos=0, Wide=4, Tall="f0", ZPos=1000, ProportionalToParent=1,
                           nobuttons=1).add(settings_block("Slider", PaintBackgroundType=0,
                                                           FGColor_Override="Button_Panel_Divider")))
    content = box("Content", 0, 0, LIST_W, max(content_h, LIST_H), 1)
    del content.keys["YPos"]
    # the last section casts a soft shadow onto the grid below it (--drop; the others' are under the next section)
    content.add(image("Drop", 0, content_h, LIST_W, SINK, 0, IMG + "shadow_sink"))
    lst.add(content)
    frame.add(lst)
    return content


def section_header(sec, k, top, body_h=None):
    """A section's box at top: its header, and its body below when open (body_h). Returns (box, click): the click
    opens it, or closes it when open."""
    is_open = body_h is not None
    cont = box(f"Sec_{sec['id']}", 0, top, LIST_W, SECTION + (body_h or 0), 10 + k)
    title_w = text_width(sec["title"], "Bold", 23)
    c = click("Closer" if is_open else "Opener", 0, 0, LIST_W, SECTION, 2, None, IMG + "section_hover")
    arrow = (label("Arrow", LIST_W - 20, 0, 14, SECTION, 4, "6", "Menu_Arrow_Large", "Toggle_Button_Lamp_On", "center")
             if is_open else label("Arrow", LIST_W - 20, 0, 14, SECTION, 4, "4", "Menu_Arrow_Large", C_LABEL, "center"))
    cont.add(image("Head", 0, 0, LIST_W, SECTION, 1, IMG + "section"),
             # recessed like the title bar: its edge replaces the line between sections (themes.css, --recess)
             bordered("Recess", 0, 0, LIST_W, SECTION, 3, B_SECTION_RECESS),
             label("Title", 6, 0, title_w + 4, SECTION, 3, sec["title"], "Menu_Section", C_TEXT), c, arrow)
    tags_at(cont, 6 + title_w, 0, SECTION, sec.get("tags"))
    return cont, c


lists = {}          # (page id, open section id or None) -> its scroll panel
sections = {}       # (page id, section id) -> the open section's parts
openers, closers = [], []
shown_when = []     # (the mockup's shownWhen, what hiding its row changes)
for page in DATA["pages"]:
    pid = page["id"]
    secs = page["sections"]
    heights = [section_height(sec) for sec in secs]
    closed = scroll_panel(f"List_{pid}", page is DATA["pages"][0], len(secs) * SECTION)
    lists[(pid, None)] = closed.parent
    for k, sec in enumerate(secs):
        cont, c = section_header(sec, k, k * SECTION)
        closed.add(cont)
        openers.append((c, pid, sec["id"]))
    for k, sec in enumerate(secs):
        bh = heights[k]
        content_h = len(secs) * SECTION + bh
        panel = scroll_panel(f"List_{short(pid)}_{short(sec['id'])}", False, content_h)
        lists[(pid, sec["id"])] = panel.parent
        # while a popover is open, a click anywhere else in the list only closes it (it covers the whole Content)
        catch = click("Catch", 0, 0, LIST_W, "f0", 40, f"{popup.name}_clear", pressed=False, visible=False,
                      dim=C_POPOVER_DIM)
        panel.add(catch)
        # popovers have to fit without the rows that are hidden by default, too
        hidden_h = sum(ROW for g in sec["groups"] for s in g["settings"] if hidden_by_default(s))
        menu.page, menu.page_catch, menu.content_h = panel, catch, max(content_h - hidden_h, LIST_H)
        later = []
        for j, other in enumerate(secs):
            if j == k:
                continue
            cont, c = section_header(other, j, j * SECTION + (bh if j > k else 0))
            panel.add(cont)
            openers.append((c, pid, other["id"]))
            if j > k:
                later.append(cont)
        top = k * SECTION
        cont, c = section_header(sec, k, top, bh)
        closers.append((c, pid))
        body = box("Body", 0, SECTION, LIST_W, bh, 1, PaintBackground=1, BGColor_Override=C_SECTION)
        body.add(grid_lines("Backdrop", 0, 0, LIST_W, bh, 0, "section", 72, right=4),
                 # the heading casts a soft shadow onto the settings (--sink), over every row, image rows' panels too
                 image("Sink", 0, 0, LIST_W, SINK, 90, IMG + "shadow_sink"),
                 # and its panels are set in on the left too (--sink-left), like the grid below the sections
                 image("SinkLeft", 0, 0, SINK_LEFT, bh, 90, IMG + "shadow_sink_left"))
        menu.origin = (0, top + SECTION)
        menu.section = (top, top + SECTION + bh - hidden_h)
        y = 0
        conditional = []
        for g in sec["groups"]:
            if g.get("title"):
                group_heading(body, y, LIST_W, g["title"], g.get("tags"))
                y += ROW
            if g.get("intro"):
                body.add(wrapped(f"Intro_{g['id']}", LABEL_X, y + 2, TEXT_W, g["intro"]))
                y += intro_height(g)
            for s in g["settings"]:
                broken = bool(sec.get("brokenOnLinux") or g.get("brokenOnLinux") or s.get("brokenOnLinux"))
                row, h = build_row(s["id"], s, LIST_W, y, broken)
                body.add(row)
                if s.get("shownWhen"):
                    conditional.append((s, row, y, h))
                y += h
            if g.get("info"):
                info, h = INFO[g["info"]](y)
                body.add(info)
                y += h
        assert y + 4 == bh, (sec["id"], y + 4, bh)
        cont.add(body)
        # one per section: two would move the same panels, by different amounts
        assert len(conditional) <= 1, f"{sec['id']}: more than one shownWhen row"
        for s, row, ry, rh in conditional:
            shown_when.append((s["shownWhen"], hide_row(s, row, ry, rh, body, cont, later, panel, content_h, top, bh)))
        if sec.get("hasPreset"):
            # SectionAccordion.svelte: a Reset beside the arrow, only while open
            menu.origin = (0, top)
            rw = text_width("Reset", "Medium", 13) + 12 + 2
            ctl, shadow = reset_control(menu, f"Reset_{sec['id']}", LIST_W - 20 - rw, 4, "Reset", f"Reset {sec['title']}?",
                                        "Every setting in this section will go back to JumpHUD's defaults. You can't undo "
                                        "this.", f"jh_m_reset_{short(sec['id'])}")
            # above the header's click (z 2), or its hover image covers it and takes its clicks
            ctl.keys["ZPos"], shadow.keys["ZPos"] = 6, 5
            cont.add(shadow, ctl)
        panel.add(cont)
        sections[(pid, sec["id"])] = dict(Body=body, sec=sec)
    menu.page = menu.page_catch = None


# ---------------------------------------------------------------------------------------------------------------------
# The view file: which page shows and which section is open (which scroll panel shows)
# ---------------------------------------------------------------------------------------------------------------------
assert (PREVIEW_W, PREVIEW_H) == (build_preview.PW, build_preview.PH)
preview = build_preview.build(preview_box, DATA, SETTINGS, spray_image)


def view_changes(pid, open_sid):
    first = DATA["pages"][0]["id"]
    ch = list(preview.view_changes(pid, open_sid))
    target = lists[(pid, open_sid)]
    if target is not lists[(first, None)]:
        ch += [(lists[(first, None)], "Visible", 0), (target, "Visible", 1)]
    for p in DATA["pages"]:
        shown = p["id"] == pid
        if shown != (p["id"] == first):
            t = tabs[p["id"]]
            ch += [(child(t, "On"), "Visible", int(shown)), (child(t, "Text"), "Visible", int(not shown))]
    if pid == "sprays":
        ch.append((legend, "Visible", 1))
    note = section_notes.get((pid, open_sid)) or section_notes.get((None, open_sid))
    if note:
        ch.append((note, "Visible", 1))
    return ch


ANIM_VIEWS = {("crosshair", "xhair")}   # build_preview's crosshair blink (scripts/animations/hudanimations_settings.txt)


def anim(pid, sid):
    return "alias jh_m_anim jh_m_anim_on" if (pid, sid) in ANIM_VIEWS else "alias jh_m_anim; jh_m_anim_stop"


page_alias = {}
for page in DATA["pages"]:
    pid = page["id"]
    page_alias[pid] = view.value(f"jh_m_view_{pid}", view_changes(pid, None))
    child(tabs[pid], "Click").keys["Command"] = f"engine {page_alias[pid]}; {popup.name}_clear; {anim(pid, None)}; {RELOAD}"
    for sec in page["sections"]:
        sections[(pid, sec["id"])]["open"] = view.value(f"jh_m_view_{short(pid)}_{short(sec['id'])}",
                                                         view_changes(pid, sec["id"]))
for c, pid, sid in openers:
    c.keys["Command"] = f"engine {sections[(pid, sid)]['open']}; {popup.name}_clear; {anim(pid, sid)}; {RELOAD}"
for c, pid in closers:
    c.keys["Command"] = f"engine {page_alias[pid]}; {popup.name}_clear; {anim(pid, None)}; {RELOAD}"

# ---------------------------------------------------------------------------------------------------------------------
# Speedo swatches show their owner's dynamic colours: each dynamic colour's file also recolours those stripes
# ---------------------------------------------------------------------------------------------------------------------
def find(panel, *names):
    for n in names:
        panel = child(panel, n)
    return panel


logs = {log.name: log for log in LogFile.all}
for (pid, sid), o in sections.items():
    for g in o["sec"]["groups"]:
        for s in g["settings"]:
            if s["type"] != "speedoColor":
                continue
            row = child(o["Body"], s["id"])
            pop = picker_of[s["id"]]
            for j, dyn in enumerate(s["dynamicIds"]):
                stripe = find(row, "Control", f"Stripe{j}")
                look = find(pop, "Box", "Item_Dynamic", "Swatch", f"Look{j}")
                log = logs[menu.alias(dyn)]
                for alias, changes in log.values.items():
                    value = next((c for c in COLORS if alias == menu.alias(dyn, c[:4].lower())), None)
                    if value and changes:
                        changes.append((stripe, "BGColor_Override", f"m0re{value}"))
                        if (look, "BGColor_Override", f"m0re{value}") not in changes:   # settings share a picker
                            changes.append((look, "BGColor_Override", f"m0re{value}"))

# ---------------------------------------------------------------------------------------------------------------------
# The preview: each option's log also changes the preview (build_preview.py), by what differs from the default's
# ---------------------------------------------------------------------------------------------------------------------
log_owner = {alias: log for log in LogFile.all for alias in log.values}
for sid, by_value in preview.rules.items():
    for value, changes in by_value.items():
        alias = PICKS.get((sid, value))
        assert alias, f"preview: no alias picks {value!r} for {sid}"
        if not changes:
            continue
        # the positions have no row, so theirs only change the preview
        assert log_owner[alias].values[alias] or sid in POSITIONS, f"preview: {sid} {value!r} is the default, but changes the preview"
        log_owner[alias].values[alias].extend(changes)

for v, changes in CLASS_NOTES.items():
    log_owner[PICKS[("barClass", v)]].values[PICKS[("barClass", v)]].extend(changes)
# shownWhen rows: every other value of the setting they follow hides them (hide_row). For a row that's hidden by default,
# the file has the hidden layout instead, and the value that shows it logs the full one.
for cond, changes in shown_when:
    if SETTINGS[cond["id"]]["default"] != cond["value"]:
        assert SETTINGS[cond["id"]]["type"] == "toggle", f"{cond}: a row hidden by default only follows a toggle so far"
        alias = PICKS[(cond["id"], cond["value"])]
        log_owner[alias].values[alias].extend([(p, k, p.keys[k]) for p, k, v in changes])
        for p, k, v in changes:
            p.keys[k] = v
        continue
    for v in SETTINGS[cond["id"]].get("options", [True, False]):
        if v != cond["value"]:
            log_owner[PICKS[(cond["id"], v)]].values[PICKS[(cond["id"], v)]].extend(changes)

# ---------------------------------------------------------------------------------------------------------------------
# Animations instead of reloads: a pick runs its event, then jh_m_refresh, which only reloads if events can't run. The HUD
# behind the menu gets its reload when the menu closes (jh_m_late). Popovers run jh_m_repaint, the same without that reload
# ---------------------------------------------------------------------------------------------------------------------
# (the positions are set in the game, not here)
anim_logs = {sid: logs[menu.alias(sid)] for sid in SETTINGS
             if menu.alias(sid) in logs and sid not in RELOAD_IDS and sid not in POSITIONS}
touched = menu_anims.index(LogFile.all)
for log in [*anim_logs.values(), psel, pending, restart, popup]:
    menu_anims.stack_all(log, touched)
events = menu_anims.Events(safemode, LogFile.all)
events.lines += ["// What a reload would show, for the picks and popovers that don't need one. Opening the menu runs JH_M_Probe: testhudanim",
                 "// needs sv_cheats 1, so jh_m_probed only runs if the events work (jh_m_refresh, cfg/jh/menu/settings_menu.cfg)",
                 "event JH_M_Probe", "{", "\tRunEventChild MainMenuOverride JH_M_Probed 0", "}",
                 "event JH_M_Probed", "{", '\tFireCommand 0 "engine jh_m_probed"', "}"]
for log in (pending, restart):
    for alias, changes in log.values.items():
        events.add(anim_event(alias), changes)
for sid, log in anim_logs.items():
    runs = ([] if sid in APPLIES_NOW else [anim_event("jh_m_pending_on")]) + ([anim_event("jh_m_restart_on")] if sid in RESTART_IDS else [])
    for alias in log.values:
        events.option(anim_event(alias), log, alias, runs)
# the colour pickers' picked tile: jh_m_psel is shared, but only one picker is open, so each event sets its own picker
for p in pickers.values():
    mine = [a for a in psel.values if a.startswith(f"jh_m_c{p['k']}l_")]
    for alias in mine:
        events.option(anim_event(alias), psel, alias, among=mine)
# popovers: opening one, and closing whichever is open, in a list or in the header (None)
closing = {}
for alias, changes in popup.values.items():
    events.add(anim_event(alias), changes)
    where = next((q.name for p, k, v in changes for q in p.path_panels() if q.name.startswith("List_")), None)
    closing.setdefault(where, []).extend((p, "Visible", 0) for p, k, v in changes if k == "Visible")
for where, changes in closing.items():
    events.add(f"JH_M_close_{where}", changes)
events.add("JH_M_close", [c for changes in closing.values() for c in changes])
coloured = {sid for sid, log in anim_logs.items() if any(k in menu_anims.COLOURS for c in log.values.values() for _, k, _ in c)}
assert coloured <= TINT_IDS | set(picker_of), f"add to TINT_IDS: {coloured - TINT_IDS - set(picker_of)}"
tint_lines, tint_of = [], {}        # a list's name -> its jh_m_tint alias
for (pid, sec_id), o in sections.items():
    mine = [f"jh_m_t_{short(s['id'])}" for g in o["sec"]["groups"] for s in g["settings"] if s["id"] in coloured]
    if mine:
        name = tint_of[lists[(pid, sec_id)].name] = f"jh_m_tint_{short(sec_id)}"
        tint_lines += [f'alias {n} ""' for n in mine] + chain(name, mine) + chain(f"{name}_no", [f"alias {n}" for n in mine])
# a reload shows the picks from their files, so nothing needs setting again (and after a Reset, nothing may be)
tint_lines += chain("jh_m_tint_none", [f"{n}_no" for n in tint_of.values()])
tiles = tuple(f"jh_m_c{p['k']}_" for p in pickers.values())
again = {f"jh_m_{short(sid)}_re" for sid in anim_logs} | {f"jh_m_ts_k{c}" for c in "hva"}     # aliases that run a pick
for p in menu_anims.subtree(safemode):
    cmd = p.keys.get("Command") or ""
    if not cmd.endswith((RELOAD, menu_kit.RELOAD)):
        continue
    runs = cmd.removeprefix("engine ").split("; ")[:-1]
    up = p.path_panels()
    inside = any(q.name.startswith("Pop_") for q in up)
    where = next((q.name for q in up if q.name.startswith("List_")), None)
    opened = next((r for r in runs if r in popup.values), None)
    if opened:
        runs += [f"testhudanim {anim_event(opened)}"] + (["jh_m_psel_show"] if any(r.startswith("jh_m_c") and "s_" in r for r in runs) else [])
        runs.append("jh_m_repaint")
    elif runs == [f"{popup.name}_clear"]:
        runs += [f"testhudanim JH_M_close_{where}" if inside or where else "testhudanim JH_M_close", "jh_m_repaint"]
    elif any(r.startswith("testhudanim JH_M_") or r in again for r in runs) or (len(runs) == 1 and runs[0].startswith(tiles)):
        runs += ([f"testhudanim JH_M_close_{where}"] if inside else []) + ["jh_m_refresh"]
    else:
        continue        # opens a section, resets, or is one of RELOAD_IDS
    if where in tint_of and runs[0] != f"{popup.name}_clear":     # not for closing a popover, which shows nothing new
        runs.insert(-1, tint_of[where])
    p.keys["Command"] = "engine " + "; ".join(runs)
screen_catch = child(safemode, "Catch")
screen_catch.keys["Command"] += "; testhudanim JH_M_close"

# ---------------------------------------------------------------------------------------------------------------------
# Reset All and section Resets
# ---------------------------------------------------------------------------------------------------------------------
setting_logs = [log for log in LogFile.all if log not in (popup, view, pending, restart, psel)]
log_of = {sid: logs[menu.alias(sid)] for sid in SETTINGS if menu.alias(sid) in logs}
reset_lines = []
# jh_customization_reset first (it also resets things the menu doesn't show), then every setting's default
reset_all = (["jh_customization_reset"] + [default_command(sid) for sid in SETTINGS if default_command(sid)]
             + [f"{log.name}_clear" for log in setting_logs] + [f"{f}_clear" for f in word_files.values()]
             + ["jh_m_pending_on"] + (["jh_m_restart_on"] if RESTART_IDS else [])
             # every material the settings change, the previews' included (mat_reloadmaterial: needs sv_cheats 1)
             + ["jh_reloadkeymaterials"])
reset_lines += chain("jh_m_reset_all", reset_all)
for (pid, sid), o in sections.items():
    if not o["sec"].get("hasPreset"):
        continue
    ids = [i for g in o["sec"]["groups"] for s in g["settings"] for i in s.get("sets", [s["id"]])]
    cmds = ([SA.SECTION_PRESETS[sid]] if sid in SA.SECTION_PRESETS else []) + \
           [default_command(i) for i in ids if default_command(i)] + \
           [f"{log_of[i].name}_clear" for i in ids if i in log_of] + \
           [f"{word_files[i]}_clear" for i in ids if i in word_files] + ["jh_m_pending_on"] + \
           (["jh_m_restart_on"] if RESTART_IDS.intersection(ids) else []) +            (["jh_m_speedo_reload"] if SPEEDO_RELOAD.intersection(ids) else [])
    reset_lines += chain(f"jh_m_reset_{short(sid)}", cmds)

# ---------------------------------------------------------------------------------------------------------------------
# Aliases the menu adds (settings_aliases.NEW_ALIASES)
# ---------------------------------------------------------------------------------------------------------------------
new_lines, new_files = [], []
for name, body in SA.NEW_ALIASES.items():
    if body.startswith("new:"):
        _, f, word = body.split(":")
        if f not in new_files:
            new_files.append(f)
        new_lines.append(f'alias {name} "{f}_clear; {f}_log; echo {word}; console_unlog"')
    elif body.startswith("rainbow:"):
        f = body[8:]
        if f not in new_files:
            new_files.append(f)
        new_lines.append(f'alias {name} "{f}_clear; {f}_log; echo x; echo {{; echo $enableRainbow; echo 1; echo }}; console_unlog"')
    elif body.startswith("clear:"):
        new_lines.append(f'alias {name} "{body[6:]}_clear"')
    else:
        new_lines.append(f'alias {name} "{body}"')
file_lines = []
for f in [*new_files, *word_files.values()]:
    file_lines += [f'alias {f}_clear "sixense_clear_bindings; sixense_write_bindings jumphud/{f}.txt"',
                   f'alias {f}_log "con_logfile cfg/jumphud/{f}.txt"']

# ---------------------------------------------------------------------------------------------------------------------
# Checks
# ---------------------------------------------------------------------------------------------------------------------
existing = set()
for f in (HUD / "cfg").rglob("*.cfg"):
    if f.name in ("settings_menu.cfg", "settings_menu_logs.cfg"):
        continue
    existing |= set(re.findall(r'(?m)^\s*alias\s+"?([\w.]+)"?', f.read_text(encoding="utf-8", errors="replace")))
clash = [n for n in SA.NEW_ALIASES if n in existing]
assert not clash, f"NEW_ALIASES already defined in cfg/: {clash}"
preview_lines = (["", "// The preview: reload the speedo previews' materials (substring: every material under those folders, and the bars'",
          "// real horizontal markers, which the preview uses and Precise moves), and the",
          "// crosshair section's blink (jh_m_anim runs after each reload; the crosshair section points it at jh_m_anim_on)",
          'alias jh_m_speedo_reload "mat_reloadmaterial logos/jh/custom/speedos; mat_reloadmaterial logos/jh/custom/barspeedos; mat_reloadmaterial speedo/bar/sweetspot_h"',
          'alias jh_m_anim ""', 'alias jh_m_anim_stop ""',
          'alias jh_m_anim_on "jh_m_anim_go; alias jh_m_anim_stop jh_m_anim_stop_on"',
          'alias jh_m_anim_stop_on "jh_m_anim_end; alias jh_m_anim_stop"',
          "// testhudanim is a cheat. At the main menu (no server) sv_cheats can be flipped: run it, toggle, run it, toggle",
          "// back, so one of the two runs whatever sv_cheats was, and it ends as it was. The blink then loops without",
          "// cheats. resource/gamemenu.res points jh_m_anim_go/_end at the _menu pair from the main menu's HUD Settings",
          "// button and at the plain pair from the in-game one (a server's sv_cheats is never touched).",
          'alias jh_m_anim_go_plain "testhudanim JH_PreviewHit_Start"',
          'alias jh_m_anim_end_plain "testhudanim JH_PreviewHit_Stop"',
          'alias jh_m_anim_go_menu "testhudanim JH_PreviewHit_Start; toggle sv_cheats; testhudanim JH_PreviewHit_Start; toggle sv_cheats"',
          'alias jh_m_anim_end_menu "testhudanim JH_PreviewHit_Stop; toggle sv_cheats; testhudanim JH_PreviewHit_Stop; toggle sv_cheats"',
          'alias jh_m_anim_go "jh_m_anim_go_plain"', 'alias jh_m_anim_end "jh_m_anim_end_plain"'])
preview_lines += ["", "// Showing a pick without a reload (menu_anims.py). Opening the menu runs jh_m_probe (resource/gamemenu.res): if",
                  "// testhudanim works (sv_cheats 1), jh_m_refresh does nothing but leave a reload for when the menu closes",
                  "// (jh_m_late), so the HUD gets the settings. If not, every pick reloads. jh_m_repaint is for popovers, which change",
                  "// nothing in the HUD. jh_m_psel_show moves a colour picker's picked tile, when it opens.",
                  'alias jh_m_probe "alias jh_m_refresh jh_m_refresh_reload; alias jh_m_repaint jh_m_refresh_reload; testhudanim JH_M_Probe"',
                  'alias jh_m_probed "alias jh_m_refresh jh_m_refresh_later; alias jh_m_repaint"',
                  f'alias jh_m_refresh_reload "{RELOAD}; jh_m_tint_none; jh_m_anim"',
                  'alias jh_m_refresh_later "alias jh_m_late jh_m_late_reload"',
                  f'alias jh_m_late_reload "alias jh_m_late; {RELOAD}; jh_m_tint_none"',
                  'alias jh_m_refresh "jh_m_refresh_reload"', 'alias jh_m_repaint "jh_m_refresh_reload"', 'alias jh_m_psel_show ""',
                  "// The colours picked since the last reload, set again after a click that may show something (menu_anims.AGAIN)",
                  *tint_lines, 'alias jh_m_late ""']
body_lines = new_lines + file_lines + color_lines + preview_lines + reset_lines
for log in LogFile.all:
    body_lines += aliases(log)
defined = existing | set(re.findall(r'(?m)^alias ([\w.]+)', "\n".join(body_lines)))
used = set()


def walk(p):
    yield p
    for c in p.children:
        yield from walk(c)


for p in walk(safemode):
    cmd = p.keys.get("Command")
    if cmd:
        cmd = cmd.replace("jh_reload_keepmenu", RELOAD)
        p.keys["Command"] = cmd
        used |= set(re.findall(r"(?<![/\w+])(jh_\w+)", cmd))   # not +jh_ binds that a command field prints
for line in (ln for ln in body_lines if ln.startswith("alias")):
    used |= set(re.findall(r"(?<![/\w])(jh_\w+)", line.split('"', 1)[1]))
unknown = sorted(u for u in used if u not in defined and not u.startswith("jumphud"))
assert not unknown, f"aliases used but not defined: {unknown}"

# ---------------------------------------------------------------------------------------------------------------------
# Fonts (the font list's fonts, from the old menu's showcase fonts, at the list's 10) and textures
# ---------------------------------------------------------------------------------------------------------------------
SHOWCASE = {"Coolvetica Italic": "Coolvetica_Italic", "Coolvetica Regular Bold": "Coolvetica_Rg_Bold", "Roboto": "Roboto",
            "Renogare": "Renogare", "Bahnschrift": "Bahnschrift", "Montserrat": "Montserrat", "HandelGothic": "Quake",
            "NK57": "NK57", "Poppins": "Poppins", "Surface": "Surface", "Steelfish": "Steelfish", "Square": "Square",
            "Eternal": "Eternal", "Minecraft": "Minecraft", "TF2": "TF", "Freeman": "Freeman", "Comfortaa": "Comfortaa",
            "Space Grotesk": "SpaceGrotesk", "Chivo Mono": "ChivoMono", "Kodchasan": "Kodchasan", "Comic Sans": "Comic",
            "IBM Plex Mono": "PlexMono", "Bebas Neue": "Bebas", "IBM Plex Sans Condensed": "PlexCond",
            "Inter Tight": "InterTight", "Roboto Condensed": "RobotoCond", "Sofia Sans Semi Condensed": "Sofia"}


def write_fonts():
    show = (HUD / "tools/font_list_fonts.res").read_text(encoding="utf-8")
    out = ["        // HUD Settings menu fonts (made by tools/build_settings_menu.py): the font list shows each font in",
           "        // itself, at the list's size (10, so tall 13), from tools/font_list_fonts.res."]
    out += ['        "Menu_Tab_Bold"\t// the current page tab (13)',
            "        {", '            "1"', "            {",
            '                "name"              "IBM Plex Sans Condensed Bold" [$WINDOWS]',
            '                "name"              "IBM Plex Sans Condensed" [$LINUX]',
            '                "weight"            "700" [$LINUX]   // Linux picks the Bold file by weight',
            '                "tall"          "17"', '                "weight"        "700"', '                "antialias"     "1"',
            "            }", "        }"]
    for font, key_ in SHOWCASE.items():
        m = re.search(r'"Showcase_%s"\s*\{(.*?)\n        \}' % key_, show, re.S)
        assert m, key_
        block = re.sub(r'("tall"\s+)"\d+"', r'\1"13"', m.group(1), flags=re.I)
        out += [f'        "{font_scheme_name(font)}"' + f"\t// {font}","        {" + block.rstrip(), "        }"]
    # laid out like the rest of the file (its formatter): keys at 16, values at 36
    out = [re.sub(r'^\s*("[^"]+")\s+(".*)$', lambda m: " " * 16 + f"{m.group(1):<20}{m.group(2)}", line)
           for line in "\n".join(out).splitlines()]
    p = HUD / "resource/scheme/fonts_scheme.res"
    t = p.read_bytes().decode("utf-8")
    nl = "\r\n" if "\r\n" in t else "\n"
    start, end = "        // >>> HUD Settings menu fonts", "        // <<< HUD Settings menu fonts"
    block = nl.join([start] + out + [end])
    if start in t:
        t = t[:t.index(start)] + block + t[t.index(end) + len(end):]
    else:  # before the Fonts block's closing brace, which is just before "BitmapFontFiles"
        fonts_close = t.rindex(nl + "    }", 0, t.index('"BitmapFontFiles"')) + len(nl)
        t = t[:fonts_close] + block + nl + t[fonts_close:]
    p.write_bytes(t.encode("utf-8"))


def write_step_slider():
    """The opacity slider's images (themes.css, .step-slider): a track cut into the panel, and a light thumb."""
    import math
    dark = lambda a: 1 - (1 - a) ** 2.2      # black at a, for TF2's linear light (make_menu_textures.LINEAR_LIGHT)   # noqa: E731
    th = 64
    rows = []
    for py in range(th):                     # 5 units: the 4 of the track, then a 1 px light line at 1080p
        u = (py + 0.5) / th * 5
        if u < 4:
            shade = 0.7 * 0.5 * (1 - math.erf((u - 1) / math.sqrt(2)))      # inset 0 1 2 black 70%
            rows.append(tuple(round(c * (1 - shade)) for c in lerp((15, 16, 12), (28, 29, 23), u / 4)) + (255,))
        else:
            rows.append((255, 255, 255, 8 if u < 4 + 1 / 2.25 else 0))
    texture("step_track", 4, th, [[r] * 4 for r in rows],
            "HUD Settings menu: a stepped slider's track (made by tools/build_settings_menu.py). In a 5-unit panel, scaled.")
    w_u, h_u, pad, px_u = 13, 21, 2.5, 1 / 2.25   # the 8 x 16 thumb at (2.5, 1), and room for its shadow (0 1.5 2 black 50%)
    w, h, n = 64, 64, 4
    face0, face1, edge = (243, 242, 230), (185, 184, 166), menu_kit.EDGE_RGB
    half = lambda p, a, b: 0.5 * (math.erf((p - a) / math.sqrt(2)) - math.erf((p - b) / math.sqrt(2)))   # noqa: E731

    def at(x, y):
        d = menu_kit.rounded_sdf(x, y, pad, 1, pad + 8, 17, 1.5)
        if d > 0:
            return (0, 0, 0), dark(0.5 * half(x, pad, pad + 8) * half(y, 2.5, 18.5))
        if d > -px_u:
            return edge, 1
        c = lerp(face0, face1, (y - 1) / 16)
        if x < pad + 2 * px_u or y < 1 + 2 * px_u:
            c = lerp(c, (255, 255, 255), 0.8)
        elif x > pad + 8 - 2 * px_u or y > 17 - px_u - 1:
            c = lerp(c, (0, 0, 0), 0.25)
        return c, 1
    rows = []
    for py in range(h):
        row = []
        for px in range(w):
            got = [at((px + (i + 0.5) / n) * w_u / w, (py + (j + 0.5) / n) * h_u / h) for i in range(n) for j in range(n)]
            a = sum(g[1] for g in got) / len(got)
            row.append(tuple(round(sum(g[0][k] * g[1] for g in got) / (a * len(got))) if a else 0 for k in range(3)) + (round(255 * a),))
        rows.append(row)
    texture("step_thumb", w, h, rows, "HUD Settings menu: a stepped slider's thumb and its shadow (made by "
            "tools/build_settings_menu.py). In a 13 x 21 panel, 2.5 left of and 1 above the thumb.")


def write_textures():
    # a tab's hover: the header's gradient lit green towards the bottom, and a dim lamp (themes.css .menu-tab:hover),
    # opaque since TF2 blends in linear light; drawn on the tab's 1080p pixel grid
    hp = hp_tab = int(HEADER * 2.25)
    top, bottom = (56, 58, 48, 255), (43, 44, 37, 255)   # the header's gradient
    green = (143, 195, 31)
    lamp = round(LAMP * 2.25)
    rows = []
    for py in range(hp):
        t = py / hp
        base = lerp(top, bottom, t)
        if py >= hp - 2 - lamp:              # the dim lamp, above the header's 2 px bottom edge
            rows.append(menu_kit.LAMP_DIM)
        else:
            a = 0.14 * t
            rows.append(tuple(round(b * (1 - a) + g * a) for b, g in zip(base[:3], green)) + (255,))
    th = 128
    texture("tab_hover", 4, th, [[rows[int((y + 0.5) * hp / th)]] * 4 for y in range(th)],
            "HUD Settings menu: a hovered page tab (made by tools/build_settings_menu.py).")
    # The current tab: darker at the top, lit green at the bottom, and its lamp in the same rows as the hover's. Both
    # images stretch over the same tab, so the lamps line up at any resolution; a whole-unit lamp panel didn't (at
    # 1440p it was 9 px against the hover image's 8)
    rows = [(*menu_kit.LAMP_ON_RGB[:3], 255) if py >= hp_tab - 2 - lamp else lerp((0, 0, 0, 64), (*green, 51), py / (hp_tab - 1))
            for py in range(hp_tab)]
    texture("tab_on", 4, th, [[rows[int((y + 0.5) * hp_tab / th)]] * 4 for y in range(th)],
            "HUD Settings menu: the current tab's glow and lamp (made by tools/build_settings_menu.py).")
    write_step_slider()
    # Apply Changes while lit and hovered: the brighter lit gradient, a 1 px highlight, a 1 px shadow line
    ap = 36 * 2.25
    hp = int(ap)
    rows = []
    for py in range(hp):
        if py == 2:
            c = (209, 228, 169, 255)            # white 40% over the gradient's top
        elif py == hp - 3:
            c = (99, 129, 41, 255)              # black 30% over its bottom
        else:
            c = lerp((178, 216, 95, 255), (141, 184, 58, 255), py / hp)
        rows.append(c)
    texture("lit_hover", 4, th, [[rows[int((y + 0.5) * hp / th)]] * 4 for y in range(th)],
            "HUD Settings menu: Apply Changes while lit and hovered (made by tools/build_settings_menu.py).")


# ---------------------------------------------------------------------------------------------------------------------
# Write
# ---------------------------------------------------------------------------------------------------------------------
# ---------------------------------------------------------------------------------------------------------------------
# Split files: a reload reads the whole menu, so each open section's list is in its own file in resource/ui/hudsettings/,
# with its popovers (so they can open with an animation), and the view file #bases only the one that shows. The main file
# keeps the frame, the header, the preview column, the closed lists, and a hidden stub for each split list.
# ---------------------------------------------------------------------------------------------------------------------
SPLIT_DIR = HUD / "resource/ui/hudsettings"
splits = []


def split(panel, file):
    splits.append(menu_kit.split_panel(panel, SPLIT_DIR / file, f"../../custom/{HUD.name}/resource/ui/hudsettings/{file}"))


for (pid, sid), lst in lists.items():
    if sid is not None:
        split(lst, f"{short(pid)}_{short(sid)}.res")     # with its popovers, so they can open without a reload



def restart_anim(panel):
    cmd = panel.keys.get("Command")
    if isinstance(cmd, str) and (cmd.rstrip("; ").endswith(RELOAD) or cmd.rstrip("; ").endswith("jh_reload_keepmenu")):
        panel.keys["Command"] = cmd.rstrip("; ") + "; jh_m_tint_none; jh_m_anim"
    for c in panel.children:
        restart_anim(c)


restart_anim(safemode)
for panel, _ in splits:
    restart_anim(panel)
write_previews()
build_preview.write_textures(DATA["repo"])
write_spray_textures()
write_textures()
write_fonts()
build_preview.write_fonts()
write_res(HUD / "resource/ui/mainmenu_settings.res", [safemode], [
    "HUD SETTINGS MENU, built from the jumphud-svelte mockup by tools/build_settings_menu.py.",
    "Tune values there or in tools/menu_kit.py, or note hand edits before regenerating.",
    "Loaded by mainmenuoverride.res after mainmenu_settings_state.res (its logged files). HUD SETTINGS opens it",
    "(cl_mainmenu_safemode 1 shows the SafeMode panel).",
])
SPLIT_DIR.mkdir(exist_ok=True)
for old in SPLIT_DIR.glob("*.res"):
    old.unlink()
for panel, path in splits:
    write_split(panel, path, [f"HUD SETTINGS MENU: {panel.name}, from mainmenu_settings.res, made by",
                              "tools/build_settings_menu.py. #base'd by a logged file (jh_m_view) while it shows."])
# jh_m_pop and jh_m_view last: jh_m_view #bases the split files, whose keys would otherwise outrank the settings' own logged
# files (the first value found wins). jh_m_pop before jh_m_view, so an open popover outranks its hidden default in the list's file.
write_state(HUD / "resource/ui/mainmenu_settings_state.res",
            [log for log in LogFile.all if log not in (popup, view)] + [popup, view], "../../../../cfg/jumphud/")
# two files: TF2 won't exec one over 1 MB ("file size larger than 1 MB!"), and then none of its aliases exist
CFG_MAX = 1024 * 1024
menu_header = [
    "=" * 100,
    "HUD SETTINGS MENU (resource/ui/mainmenu_settings.res). Made by tools/build_settings_menu.py.",
    "Exec'd by jh_setup.cfg. Don't edit: change tools/settings_aliases.py or the builder and rebuild.",
    "=" * 100,
]
menu_cfgs = {
    "settings_menu.cfg":
        ["// Aliases the menu adds: GAP ones over the HUD's own, NEW ones log files nothing reads yet (the feature isn't built)"]
        + new_lines + file_lines + ["", "// Colour pickers (shared_color)"] + color_lines
        + preview_lines
        + ["", "// Reset All and the sections' Resets"] + reset_lines
        + ["", "// What the Tempus speedo's position keys do: the default's, then the saved position's (position_aliases)"] + startup_lines,
    "settings_menu_logs.cfg":
        ["// The menu's logged files"] + [line for log in LogFile.all for line in aliases(log) + [""]],
}
for name, body in menu_cfgs.items():
    write_cfg(HUD / "cfg/jh/menu" / name, menu_header, body)
    size = (HUD / "cfg/jh/menu" / name).stat().st_size
    assert size < CFG_MAX, f"{name} is {size} bytes: TF2 won't exec more than {CFG_MAX}, split it further"
write_cfg(HUD / ANIM_FILE, ["=" * 100, "HUD SETTINGS MENU: shows a pick without a HUD reload. Made by tools/build_settings_menu.py (tools/menu_anims.py):",
                            "change it there. Loaded by scripts/hudanimations_manifest.txt.", "=" * 100], events.lines)
write_hover_textures()
print(f"{len(LogFile.all)} logged files, {len(_previews)} tile images")
