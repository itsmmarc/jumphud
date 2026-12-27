# Writes cfg/customization/jh_tempusspeedo.cfg: the Tempus speedo's position, color and background aliases
# (HUD Settings > Speedos > Tempus Speedo). Usage, from the HUD root: python tools/build_tempus_speedo.py
# build_settings_menu.py and build_preview.py import the positions from here.
import re
from pathlib import Path

HUD = Path(__file__).resolve().parent.parent
DEFAULT = 67                         # sm_speedo_yoff 0.67, the Tempus plugin's default, in hundredths
BG_TALL = {1: 24, 2: 42, 3: 60}      # the background for 1, 2 or 3 speedos (resource/ui/tempusspeedobg_base.res)
OPACITIES = {"lightest": "TransparentLightestBlack", "light": "TransparentLightBlack",
             "medium": "TransparentMediumBlack", "dark": "TransparentBlack", "black": "Black"}
DEFAULT_OPACITY = "dark"


def top(v):
    """The background's top for a position in hundredths, on a 480-tall screen: 319 at the default, 4.8 per 0.01."""
    return 319 + (v - DEFAULT) * 4.8


def bg_top(v, lines):
    """The same, kept on the screen as TF2 keeps the text, so it depends on the height near the bottom."""
    return round(min(max(top(v), 0), 480 - BG_TALL[lines]))


def value(v):
    return f"{v / 100:.2f}"


def colors():
    text = (HUD / "resource/scheme/colors_scheme.res").read_text(encoding="utf-8")
    return {n: rgb for n, rgb in re.findall(r'"m0re(\w+)"\s+"(\d+ \d+ \d+) 255"', text)}


def main():
    from settings_aliases import COLOR_NAMES
    rgb = colors()
    rule = "//" + "=" * 118
    out = [rule, "// TEMPUS SPEEDO (HUD Settings > Speedos > Tempus Speedo). Made by tools/build_tempus_speedo.py: change it there.",
           "// jh_tspeedo_y_<n> and jh_tspeedo_c_<color> only run the Tempus command. jh_tspeedo_yp_<n> and jh_tspeedo_cp_<color> also save",
           "// it (the menu runs these). The saved files hold one alias name and are exec'd, so an empty file means the default.",
           "// jh_tempusspeedo_apply runs the saved position and color: on class switch (#jump_class_config/) and with the hotbar's Tempus",
           "// speedo buttons (#tempus_speedo_config.cfg).", rule]

    def files(*names):
        for n in names:
            out.append(f'alias {n}_clear "sixense_clear_bindings; sixense_write_bindings jumphud/{n}.txt"')
            out.append(f'alias {n}_log "con_logfile cfg/jumphud/{n}.txt"')

    files("jh_tspeedo_y", "jh_tspeedo_c", "jh_tspeedobg_y", "jh_tspeedobg_lines", "jh_tspeedobg_round", "jh_tspeedobg_alpha")
    out += ["", f'alias jh_tempusspeedo_apply "jh_tspeedo_y_{DEFAULT}; exec jumphud/jh_tspeedo_y.txt; jh_tspeedo_c_white; '
                'exec jumphud/jh_tspeedo_c.txt"',
            "// back to the defaults (jh_customization_reset). It doesn't send anything to the server",
            'alias jh_tempusspeedo_reset "jh_tspeedo_y_clear; jh_tspeedo_c_clear; jh_tspeedobg_y_clear; jh_tspeedobg_lines_clear; '
            'jh_tspeedobg_round_clear; jh_tspeedobg_alpha_clear"']

    out += ["", "// COLOR. sm_speedorainbow only toggles and sm_speedocustom turns it off, so running both always ends with rainbow on"]
    for c in COLOR_NAMES:
        out.append(f'alias jh_tspeedo_c_{c.lower()} "sm_speedocustom {rgb[c]}"')
    out.append('alias jh_tspeedo_c_rainbow "sm_speedocustom 255 255 255; sm_speedorainbow"')
    for c in [*COLOR_NAMES, "Rainbow"]:
        n = c.lower()
        save = "" if c == "White" else f" jh_tspeedo_c_log; echo jh_tspeedo_c_{n}; console_unlog;"
        out.append(f'alias jh_tspeedo_cp_{n} "jh_tspeedo_c_clear;{save} jh_tspeedo_c_{n}"')

    out += ["", "// BACKGROUND (resource/ui/tempusspeedobg_base.res has a panel per height; jh_tempusspeedobg_on/off is in jh_jumpsettings.cfg)",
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

    out += ["", "// POSITION, 0 (top) to 1 (bottom). Saving one also moves the background's panels"]
    for v in range(101):
        out.append(f'alias jh_tspeedo_y_{v} "sm_speedo_yoff {value(v)}"')
    for v in range(101):
        save = "" if v == DEFAULT else (
            f" jh_tspeedo_y_log; echo jh_tspeedo_y_{v}; console_unlog; jh_tspeedobg_y_log; echo X{{TempusSpeedoBG{{Lines1{{ypos; "
            f"echo {bg_top(v, 1)}}}Lines2{{ypos; echo {bg_top(v, 2)}}}Lines3{{ypos; echo {bg_top(v, 3)}}}}}}}; console_unlog;")
        out.append(f'alias jh_tspeedo_yp_{v} "jh_tspeedo_y_clear; jh_tspeedobg_y_clear;{save} jh_tspeedo_y_{v}"')
    for line in out:
        if line.startswith("alias"):
            assert len(line) <= 500 and len(line.split()[1]) <= 31, line
    (HUD / "cfg/customization/jh_tempusspeedo.cfg").write_bytes(("\r\n".join(out) + "\r\n").encode("utf-8"))


if __name__ == "__main__":
    main()
