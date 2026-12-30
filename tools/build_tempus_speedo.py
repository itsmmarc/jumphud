# Writes cfg/jh/settings/tempusspeedo.cfg: the Tempus speedo's position, color, suffix, additive and background aliases
# (HUD Settings > Speedos > Tempus Speedo). Usage, from the HUD root: python tools/build_tempus_speedo.py
# build_settings_menu.py and build_preview.py import the positions from here.
import re
from pathlib import Path

HUD = Path(__file__).resolve().parent.parent
DEFAULT = 67                         # sm_speedo_yoff 0.67, the Tempus plugin's default, in hundredths
DEFAULT_X = 0.4555                   # sm_speedo_xoff's default: where the text's left edge is, across the screen
CENTER = "c"                         # sm_speedo_xoff -1, exactly centered: only the Speedo Position menu picks it
XS = [*range(101), CENTER]           # the horizontal positions, in hundredths
DEFAULT_COLOR = "255 50 50 255"      # the plugin's own color: only how the menu shows Default, never sent
BG_PAD = 2                           # how far the background starts before the text. At the default on 16:9, it's centered
BG_TALL = {1: 24, 2: 42, 3: 60}      # the background for 1, 2 or 3 speedos (resource/ui/tempusspeedobg_base.res)
OPACITIES = {"lightest": "TransparentLightestBlack", "light": "TransparentLightBlack",
             "medium": "TransparentMediumBlack", "dark": "TransparentBlack", "black": "Black"}
DEFAULT_OPACITY = "dark"
# Every set of speedos to enable on spawn (the mockup's letters, in order) -> its aliases' suffix
SPAWN = {s: s.lower() or "off" for s in ("", "H", "V", "A", "HV", "HA", "VA", "HVA")}
DEFAULT_SPAWN = "H"


def top(v):
    """The background's top for a position in hundredths, on a 480-tall screen: 319 at the default, 4.8 per 0.01."""
    return 319 + (v - DEFAULT) * 4.8


def bg_top(v, lines):
    """The same, kept on the screen as TF2 keeps the text, so it depends on the height near the bottom."""
    return round(min(max(top(v), 0), 480 - BG_TALL[lines]))


def bg_left(v):
    """The background's xpos for a horizontal position: BG_PAD left of the text. The plugin puts the text's left edge at a
    fraction of the screen's width, so this is one too: anything measured from the center only lines up at one aspect ratio.
    Near the right edge TF2 keeps the text on the screen. Where that starts depends on the width: from 0.88 at 4:3, 0.91 at
    16:9 and 0.93 at 21:9."""
    if v == CENTER:
        return "cs-0.5"
    if v == 0 or v >= 92:
        return "0" if v == 0 else "rs1"
    return f"p{v / 100:.2f}-{BG_PAD}"


def value(v):
    return "Center" if v == CENTER else f"{v / 100:.2f}"


def steps(v):
    """The positions that -.10, -.01, +.01 and +.10 go to. v: hundredths, or None for the horizontal default, whose first steps
    are 0.45 and 0.46. Center looks the same as the default, so it steps from there too."""
    low, high = (45, 46) if v in (None, CENTER) else (v, v)
    return [min(max(n, 0), 100) for n in (high - 10, high - 1, low + 1, low + 10)]


def colors():
    text = (HUD / "resource/scheme/colors_scheme.res").read_text(encoding="utf-8")
    return {n: rgb for n, rgb in re.findall(r'"m0re(\w+)"\s+"(\d+ \d+ \d+) 255"', text)}


def main():
    from settings_aliases import COLOR_NAMES
    rgb = colors()
    rule = "//" + "=" * 118
    out = [rule, "// TEMPUS SPEEDO (HUD Settings > Speedos > Tempus Speedo). Made by tools/build_tempus_speedo.py: change it there.",
           "// jh_tspeedo_y_<n>, jh_tspeedo_x_<n> and jh_tspeedo_c_<color> only run the Tempus command. The ones with a p (yp, xp, cp) also save",
           "// it (HUD Settings and the Speedo Position menu run these). The saved files hold one alias name and are exec'd. An empty file (Default, or a position that",
           "// was never picked) sends nothing, so the player's own configs aren't overridden.",
           "// jh_tempusspeedo_apply runs the saved position, color and suffix: on class switch, when switching to Jump Mode and with the hotbar's Tempus speedo buttons, all",
           "// through jh_tempusspeedo_load, which then runs the player's own color or position (#user/tempus_speedo.cfg).",
           "// jh_tempusspeedo_spawn turns on the speedos picked for Auto enable speedos on spawn, on class switch and when switching to Jump Mode: with the hotbar's",
           "// buttons it would undo them.", rule]

    def files(*names):
        for n in names:
            out.append(f'alias {n}_clear "sixense_clear_bindings; sixense_write_bindings jumphud/{n}.txt"')
            out.append(f'alias {n}_log "con_logfile cfg/jumphud/{n}.txt"')

    files("jh_tspeedo_y", "jh_tspeedo_x", "jh_tspeedo_c", "jh_tspeedo_suffix", "jh_tspeedo_additive", "jh_tspeedobg_y", "jh_tspeedobg_x", "jh_tspeedobg_lines", "jh_tspeedobg_round", "jh_tspeedobg_alpha",
          "jh_tspeedo_spawn", "jh_tspeedo_auto")
    out += ["", 'alias jh_tempusspeedo_apply "exec jumphud/jh_tspeedo_y.txt; exec jumphud/jh_tspeedo_x.txt; exec jumphud/jh_tspeedo_c.txt; exec jumphud/jh_tspeedo_suffix.txt"',
            "// a position and color set in the player's file replace the ones picked in the menu",
            'alias jh_tempusspeedo_load "jh_tempusspeedo_apply; exec #user/tempus_speedo.cfg"',
            "// back to the defaults (jh_customization_reset). Only the color and suffix are sent to the server",
            'alias jh_tempusspeedo_reset "jh_tspeedo_yp_reset; jh_tspeedo_xp_reset; jh_tspeedo_cp_default; jh_tspeedo_suffix_reset; jh_tspeedo_additive_on; jh_tspeedobg_lines_clear; '
            'jh_tspeedobg_round_clear; jh_tspeedobg_alpha_clear; jh_tspeedo_auto_clear; jh_tspeedo_spawn_clear"']

    out += ["", "// AUTO ENABLE ON SPAWN. jh_tspeedo_s_<speedos> sets all three, so the ones that aren't picked turn off. jh_tspeedo_spawn.txt holds",
            "// the picked jh_tspeedo_sw_<speedos>, which points jh_tspeedo_s_go at them (empty: H), and jh_tspeedo_auto.txt runs",
            "// jh_tspeedo_s_go while it's on (empty: off, sends nothing)",
            f'alias jh_tempusspeedo_spawn "jh_tspeedo_sw_{SPAWN[DEFAULT_SPAWN]}; exec jumphud/jh_tspeedo_spawn.txt; exec jumphud/jh_tspeedo_auto.txt"',
            'alias jh_tspeedo_auto_on "jh_tspeedo_auto_clear; jh_tspeedo_auto_log; echo jh_tspeedo_s_go; console_unlog"',
            'alias jh_tspeedo_auto_off "jh_tspeedo_auto_clear"',
            f'alias jh_tspeedo_s_go "jh_tspeedo_s_{SPAWN[DEFAULT_SPAWN]}"']
    for s, n in SPAWN.items():
        out.append(f'alias jh_tspeedo_s_{n} "' + "; ".join(f"sm_{c.lower()}speedo {int(c in s)}" for c in "HVA") + '"')
        out.append(f'alias jh_tspeedo_sw_{n} "alias jh_tspeedo_s_go jh_tspeedo_s_{n}"')
        save = "" if s == DEFAULT_SPAWN else f"; jh_tspeedo_spawn_log; echo jh_tspeedo_sw_{n}; console_unlog"
        out.append(f'alias jh_tspeedo_sp_{n} "jh_tspeedo_spawn_clear{save}"')

    out += ["", "// COLOR. sm_speedorainbow only toggles and sm_speedocustom turns it off, so running both always ends with rainbow on"]
    for c in COLOR_NAMES:
        out.append(f'alias jh_tspeedo_c_{c.lower()} "sm_speedocustom {rgb[c]}"')
    out.append('alias jh_tspeedo_c_rainbow "sm_speedocustom 255 255 255; sm_speedorainbow"')
    for c in [*COLOR_NAMES, "Rainbow"]:
        n = c.lower()
        out.append(f'alias jh_tspeedo_cp_{n} "jh_tspeedo_c_clear; jh_tspeedo_c_log; echo jh_tspeedo_c_{n}; console_unlog; jh_tspeedo_c_{n}"')
    out.append('alias jh_tspeedo_cp_default "jh_tspeedo_c_clear; sm_speedored; sm_speedored"    // the saved file stays empty, so spawning sends no color. The second sm_speedored goes back to the plugin default')

    out += ["", "// SUFFIX: the u/s after each speed, on by default. Picking either saves it, so an empty file (never picked, or Reset) sends nothing on spawn"]
    for n, state in ((1, "on"), (0, "off")):
        out.append(f'alias jh_tspeedo_suffix_{n} "sm_speedosuffix {n}"')
        out.append(f'alias jh_tspeedo_suffix_{state} "jh_tspeedo_suffix_clear; jh_tspeedo_suffix_log; echo jh_tspeedo_suffix_{n}; console_unlog; jh_tspeedo_suffix_{n}"')
    out.append('alias jh_tspeedo_suffix_reset "jh_tspeedo_suffix_clear; jh_tspeedo_suffix_1"    // the saved file stays empty, like Default color')

    out += ["", "// ADDITIVE COLOR: \"additive\" on the CenterPrintText font (resource/clientscheme.res), 1 by default. Only changes after a restart",
            'alias jh_tspeedo_additive_on "jh_tspeedo_additive_clear"',
            'alias jh_tspeedo_additive_off "jh_tspeedo_additive_clear; jh_tspeedo_additive_log; '
            'echo X{Fonts{CenterPrintText{1{additive; echo 0}}}}; console_unlog"']

    out += ["", "// BACKGROUND (resource/ui/tempusspeedobg_base.res has a panel per height; jh_tempusspeedobg_on/off is in jumpsettings.cfg)",
            'alias jh_tspeedobg_lines_1 "jh_tspeedobg_lines_clear"']
    for n in (2, 3):
        out.append(f'alias jh_tspeedobg_lines_{n} "jh_tspeedobg_lines_clear; jh_tspeedobg_lines_log; '
                   f'echo X{{TempusSpeedoBG{{Lines1{{visible; echo 0}}Lines{n}{{visible; echo 1}}}}}}; console_unlog"')
    each = lambda key, v: ("echo X{TempusSpeedoBG{Lines1{" + key + f"; echo {v}}}Lines2{{{key}; echo {v}}}Lines3{{{key}; echo {v}}}}}}}")   # noqa: E731
    out.append('alias jh_tspeedobg_round_on "jh_tspeedobg_round_clear"')
    out.append(f'alias jh_tspeedobg_round_off "jh_tspeedobg_round_clear; jh_tspeedobg_round_log; {each("PaintBackgroundType", 0)}; console_unlog"')
    for k, color in OPACITIES.items():
        save = "" if k == DEFAULT_OPACITY else f'; jh_tspeedobg_alpha_log; {each("bgcolor_override", color)}; console_unlog'
        out.append(f'alias jh_tspeedobg_alpha_{k} "jh_tspeedobg_alpha_clear{save}"')

    out += ["", "// VERTICAL POSITION, 0 (top) to 1 (bottom). Saving one also moves the background's panels"]
    for v in range(101):
        out.append(f'alias jh_tspeedo_y_{v} "sm_speedo_yoff {value(v)}"')
    for v in range(101):
        save = f" jh_tspeedo_y_log; echo jh_tspeedo_y_{v}; console_unlog;"
        if v != DEFAULT:    # the background is already there
            save += (
            f" jh_tspeedobg_y_log; echo X{{TempusSpeedoBG{{Lines1{{ypos; "
            f"echo {bg_top(v, 1)}}}Lines2{{ypos; echo {bg_top(v, 2)}}}Lines3{{ypos; echo {bg_top(v, 3)}}}}}}}; console_unlog;")
        out.append(f'alias jh_tspeedo_yp_{v} "jh_tspeedo_y_clear; jh_tspeedobg_y_clear;{save} jh_tspeedo_y_{v}"')
    out.append('alias jh_tspeedo_yp_reset "jh_tspeedo_y_clear; jh_tspeedobg_y_clear"    // sends no position')

    out += ["", "// HORIZONTAL POSITION, 0 (left) to 1 (right), or c for exactly centered. Saving one also moves the background's panels"]
    for v in XS:
        out.append(f'alias jh_tspeedo_x_{v} "sm_speedo_xoff {-1 if v == CENTER else value(v)}"')
    for v in XS:
        out.append(f'alias jh_tspeedo_xp_{v} "jh_tspeedo_x_clear; jh_tspeedobg_x_clear; jh_tspeedo_x_log; echo jh_tspeedo_x_{v}; console_unlog; '
                   f'jh_tspeedobg_x_log; {each("xpos", bg_left(v))}; console_unlog; jh_tspeedo_x_{v}"')
    out.append('alias jh_tspeedo_xp_reset "jh_tspeedo_x_clear; jh_tspeedobg_x_clear"    // sends no position')
    out += ["", "// Puts the plugin's own position back: the Speedo Position menu's Reset",
            f'alias jh_tspeedo_defaults "sm_speedo_yoff {value(DEFAULT)}; sm_speedo_xoff {DEFAULT_X}"']
    for line in out:
        if line.startswith("alias"):
            assert len(line) <= 500 and len(line.split()[1]) <= 31, line
    (HUD / "cfg/jh/settings/tempusspeedo.cfg").write_bytes(("\r\n".join(out) + "\r\n").encode("utf-8"))


if __name__ == "__main__":
    main()
