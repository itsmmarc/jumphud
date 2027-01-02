# What each HUD Settings menu option runs: the HUD's own aliases (cfg/jh/settings/), a cvar, or an alias this menu
# adds (NEW_ALIASES). Keyed by the mockup's setting ids (tools/mockup_settings.json). tools/settings_map.md explains the
# choices; build_settings_menu.py checks every alias named here exists.
#
# A spec per setting:
#   {"Option": "command", ...}           a choice: the command for each option
#   toggle("on command", "off command")  a logged toggle
#   cvar("name")                         a CvarToggleCheckButton or CvarSlider: no alias
#   cvar("name", opposite="other")       a toggle whose click also toggles other, which holds the opposite value
#   color("prefix_", extras)             a colour: prefix + the colour's name (jh_color_skeys_white), extras for Default...
#   speedo("prefix_", rainbow)           a speedo's colour: prefix + dynamic or a colour name; rainbow: Rainbow's alias
# A command can be "" (the option only changes the menu, like a default with nothing to clear) or several commands.

import build_tempus_speedo as TS
from build_tempus_speedo import OPACITIES, SPAWN

COLOR_NAMES = ["White", "Tan", "Grey", "Black", "Maroon", "Red", "Salmon", "Orange", "Yellow", "Olive", "Green", "Forest",
               "Teal", "Cyan", "Blue", "Navy", "Purple", "Violet", "Pink", "Magenta"]


def toggle(on, off):
    return {"kind": "toggle", True: on, False: off}


def cvar(name, opposite=None):
    return {"kind": "cvar", "cvar": name, "opposite": opposite}


def color(prefix, **extras):
    spec = {"kind": "color", **{c: prefix + c.lower() for c in COLOR_NAMES}}
    spec.update(extras)
    return spec


def speedo(prefix, rainbow):
    """Dynamic, Rainbow or a static colour. Rainbow logs the speedo's own jh_rainbow_<k>.txt (#based by its material), and picking Dynamic
    or a colour clears it."""
    clear = f"{rainbow}_clear"
    spec = {"kind": "color", "Dynamic": f"{prefix}dynamic; {clear}", "Rainbow": rainbow}
    spec.update({c: f"{prefix}{c.lower()}; {clear}" for c in COLOR_NAMES})
    return spec


def choices(options, aliases):
    return dict(zip(options, aliases))


FONT_KEYS = {  # font name: the suffix of jh_font_prim_* and jh_font_mono_*
    "Coolvetica Italic": "cool_italic", "Coolvetica Regular Bold": "cool_rgbold", "Roboto": "roboto",
    "Renogare": "renogare", "Bahnschrift": "bahnschrift", "Montserrat": "montserrat", "HandelGothic": "quake",
    "NK57": "nk57", "Poppins": "poppins", "Surface": "surface", "Steelfish": "steelfish", "Square": "square",
    "Eternal": "eternal", "Minecraft": "minecraft", "TF2": "tf", "Freeman": "freeman", "Comfortaa": "comfortaa",
    "Space Grotesk": "spacegrotesk", "Chivo Mono": "chivomono", "Kodchasan": "kodchasan", "Comic Sans": "comic",
    "IBM Plex Mono": "plexmono", "Bebas Neue": "bebas", "IBM Plex Sans Condensed": "plexcond", "Inter Tight": "intertight",
    "Roboto Condensed": "robotocond", "Sofia Sans Semi Condensed": "sofia",
}


DEFAULT_FONTS = {"prim": "IBM Plex Sans Condensed", "mono": "IBM Plex Mono"}  # empty font files (cfg/jh/settings/fonts.cfg)


def fonts(kind, names):
    # The default font clears the font files; every other font logs its own
    return {n: f"jh_font_{kind}_default" if n == DEFAULT_FONTS[kind] else f"jh_font_{kind}_{FONT_KEYS[n]}" for n in names}


SPEEDO_KEYS = {"None": "none", "Horizontal Speedo": "h", "Vertical Speedo": "v", "Absolute Speedo": "a",
               "Heighto": "heighto"}
SIZES = ["Small", "Medium", "Large"]


def slot(cls, n, options):
    return {o: f"jh_slot{n}_{cls}_select_{SPEEDO_KEYS[o]}" for o in options}


def tempus_spray_key(name):
    """A Tempus spray's alias suffix: its sm_spray name in lower case (jh_tspray1_massiveconcretefb)."""
    return name.lower()


def tempus_spray(n, names):
    """A Weapon Sprays slot (the Tempus plugin's decal n): jh_tspray<n>_<spray> in cfg/jh/settings/jumpsettings.cfg
    logs the spray's VMT as the include of the decal's patch material, and Default clears it (the game's own decal)."""
    return {"Default": f"jh_tspray{n}_default", **{s: f"jh_tspray{n}_{tempus_spray_key(s)}" for s in names}}


def apply_specs(mono_fonts, main_fonts, spray_names=()):
    soldier = ["None", "Horizontal Speedo", "Vertical Speedo", "Absolute Speedo", "Heighto"]
    demo = soldier[:4]
    S = {
        # ------------------------------------------------------------------ HUD
        "mainFont": fonts("prim", main_fonts),
        "monoFont": fonts("mono", mono_fonts),
        "shadowStyle": choices(["Disabled", "Offset", "Blur"],
                               ["jh_shadow_style_disabled", "jh_shadow_style_offset", "jh_shadow_style_blur"]),
        "ammoStyle": choices(["Clip Only", "Clip & Reserve"], ["jh_ammo_minimal", "jh_ammo_full"]),   # hiding ammo is the hotbar's Ammo key
        "stickyCount": toggle("jh_pipes_enable", "jh_pipes_disable"),
        "stickyCountZero": toggle("jh_pipes_zero_on", "jh_pipes_zero_off"),
        "stickyZeroColor": color("jh_color_stickyzero_"),
        "stickyArmColor": color("jh_color_stickycount_"),
        "stickyChargeBar": toggle("jh_sticky_chargebar_on", "jh_sticky_chargebar_off"),   # jump mode only
        "chargeMarkers": toggle("jh_sticky_markers_on", "jh_sticky_markers_off"),
        "inputSize": choices(SIZES, ["jh_skeys_size_small", "jh_skeys_size_med", "jh_skeys_size_large"]),
        "inputPosition": choices(["Top Left", "Top Right", "Bottom Left", "Bottom Right"],
                                 [f"jh_skeys_position_{p}" for p in ("tl", "tr", "bl", "br")]),
        "inputColor": color("jh_color_skeys_"),
        "rocketTimer": toggle("jh_rockettimer_visible", "jh_rockettimer_invisible"),
        "rocketTimerStyle": choices(["Horizontal", "Vertical"], ["jh_rockettimer_horizontal", "jh_rockettimer_vertical"]),
        "rocketTimerColor": color("jh_color_rtimer_main_"),
        "rocketTimerFlash": color("jh_color_rtimer_flash_"),
        "rocketTimerOutline": color("jh_color_rtimer_line_"),
        "stickyTimer": toggle("jh_stickytimer_visible", "jh_stickytimer_invisible"),
        "stickyTimerStyle": choices(["Horizontal", "Vertical"], ["jh_stickytimer_horizontal", "jh_stickytimer_vertical"]),
        "stickyTimerColor": color("jh_color_stimer_main_"),
        "stickyTimerFlash": color("jh_color_stimer_flash_"),
        "stickyTimerOutline": color("jh_color_stimer_line_"),
        "pipeTimer": toggle("jh_pipetimer_visible", "jh_pipetimer_invisible"),
        "pipeStyle": choices(["Crosshair Bar", "Charge Bar", "Separate Bar"],
                             ["jh_pipetimer_type_crosshair", "jh_pipetimer_type_charge", "jh_pipetimer_type_center"]),
        "largeSaveloc": toggle("jh_largesaves_on", "jh_largesaves_off"),   # the large saveloc bar (resource/ui/mainmenu_largesaves.res)
        "pipeColor": color("jh_color_pipetimer_main_"),
        "pipeFlash": color("jh_color_pipetimer_flsh_"),
        "pipeOutline": color("jh_color_pipetimer_line_"),
        "damageColor": color("jh_damage_i_", Default="jh_damage_i_default", Rainbow="jh_damage_i_rainbow",
                             Disabled="jh_damage_i_none"),
        "holdResetTime": {f"{n / 10:.1f}s": f"jh_holdreset_t_{n}" for n in range(2, 11)},
        "tempusPosition": choices(["Top Left", "Top Right", "Middle Left", "Middle Right", "Bottom Left", "Bottom Right"],
                                  [f"jh_tempus_sidepanel_{p}" for p in ("tl", "tr", "ml", "def", "bl", "br")]),
        "tempusBackground": toggle("jh_tempusbg_enable", "jh_tempusbg_disable"),
        "tempusSpeedoBg": toggle("jh_tempusspeedobg_on", "jh_tempusspeedobg_off"),
        # the Tempus plugin's own speedo (cfg/jh/settings/tempusspeedo.cfg, tools/build_tempus_speedo.py)
        "tempusSpeedoYoff": {f"{v / 100:.2f}": f"jh_tspeedo_yp_{v}" for v in range(101)},
        "tempusSpeedoXoff": {TS.value(v): f"jh_tspeedo_xp_{v}" for v in TS.XS},
        "tempusSpeedoColor": color("jh_tspeedo_cp_", Default="jh_tspeedo_cp_default", Rainbow="jh_tspeedo_cp_rainbow"),
        "tempusSpeedoAdditive": toggle("jh_tspeedo_additive_on", "jh_tspeedo_additive_off"),
        "tempusSpeedoSuffix": toggle("jh_tspeedo_suffix_on", "jh_tspeedo_suffix_off"),
        "tempusSpeedoAuto": toggle("jh_tspeedo_auto_on", "jh_tspeedo_auto_off"),
        "tempusSpeedoSpawn": {s: f"jh_tspeedo_sp_{n}" for s, n in SPAWN.items()},
        "tempusSpeedoLines": choices(["1 Speedo", "2 Speedos", "3 Speedos"], [f"jh_tspeedobg_lines_{n}" for n in (1, 2, 3)]),
        "tempusSpeedoRounded": toggle("jh_tspeedobg_round_on", "jh_tspeedobg_round_off"),
        "tempusSpeedoOpacity": {c: f"jh_tspeedobg_alpha_{k}" for k, c in OPACITIES.items()},
        "chatPosition": choices(["Top", "Bottom"], ["jh_chat_position_top", "jh_chat_position_bot"]),
        "chatStyle": choices(["Default", "Minimal"], ["jh_chat_style_default", "jh_chat_style_minimal"]),
        "teamStyle": choices(["Large", "Small"], ["jh_teamstatus_large", "jh_teamstatus_small"]),
        "scoreboardLayout": choices(["Stacked", "Left to Right"], ["jh_scoreboard_stacked", "jh_scoreboard_split"]),
        "scoreboardDetails": toggle("jh_scoreboard_details_on", "jh_scoreboard_details_off"),
        "classModels": toggle("jh_classmodels_on", "jh_classmodels_off"),
        "scoreboardMouse": cvar("tf_scoreboard_mouse_mode"),
        "scoreboardPing": cvar("tf_scoreboard_ping_as_text"),
        # TF2's own cvars, but for the font's size and edge and the healing color (cfg/jh/settings/damagenumbers.cfg)
        "damageNumbers": cvar("hud_combattext"),
        "healingNumbers": cvar("hud_combattext_healing"),
        "damageBatching": cvar("hud_combattext_batching"),
        "damageSize": {str(n): f"jh_damagenum_size_{n}" for n in range(12, 40, 4)},
        "damageEdge": choices(["None", "Outline", "Shadow"], [f"jh_damagenum_edge_{e}" for e in ("none", "outline", "shadow")]),
        "damageNumberColor": color("jh_color_dmgnum_", Default="jh_color_dmgnum_default"),   # sets TF2's cvars
        "healingColor": color("jh_color_healnum_", Default="jh_color_healnum_default"),
        "ultrawide": toggle("jh_ultrawide_on", "jh_ultrawide_off"),   # resource/ui/custom/ultrawide/
        "closedCaptions": cvar("closecaption"),
        "playerModel": cvar("cl_hud_playerclass_use_playermodel"),
        "friendsList": toggle("jh_friends_on", "jh_friends_off"),
        "consoleLog": toggle("jh_conlog_on", "jh_conlog_off"),
        "windowResolution": {"None": "jh_resolution_reset",     # no header lines: what the HUD has before the first-run prompt
                             **{r: f"jh_resolution_{r[:-1]}" for r in
                                ["2160p", "1440p", "1200p", "1080p", "1024p", "900p", "768p", "720p", "664p", "600p"]}},
        # ------------------------------------------------------------------ World
        # Mirror World is a shader tile; every other tile and None undo it through jh_shader_unmirror (cfg/jh/settings/shaders.cfg)
        "shader": {"None": "jh_shader_none", "Mirror World": "jh_shader_mirrorworld", "Exposure": "jh_shader_exposure", "Celshade": "jh_shader_celshade",
                   "Oilpaint": "jh_shader_oilpaint", "PSX": "jh_shader_psx", "Fullbright": "jh_shader_fullbright",
                   "Nightmode": "jh_shader_nightmode", "Rain": "jh_shader_rain", "Kitsune": "jh_shader_kitsune",
                   "Red Tint": "jh_shader_redtint", "Notebook": "jh_shader_notebook"},
        "luxels": choices(["Default", "Glass", "Clear"], ["jh_luxels_default", "jh_luxels_glass", "jh_luxels_glassclear"]),
        "triggers": choices(["Default", "Hex"], ["jh_triggers_default", "jh_triggers_hex"]),
        "tools": choices(["Default", "Tile"], ["jh_tools_default", "jh_tools_tile"]),   # GAP (NEW_ALIASES)
        "rocketColor": color("jh_rocket_fire_", Default="jh_rocket_fire_default", Rainbow="jh_rocket_fire_rainbow"),
        "rocketTrails": toggle("jh_rocket_trails_on", "jh_rocket_trails_off"),
        "stickyColor": color("jh_stickybomb_", Default="jh_stickybomb_default", Rainbow="jh_stickybomb_rainbow"),
        "stickyTrailColor": color("jh_stickytrail_", Default="jh_stickytrail_default", Rainbow="jh_stickytrail_rainbow"),
        # fog_enable does nothing without fog_override. TF2's defaults are fog_enable 1 and fog_override 0 (the map's fog)
        "drawFog": cvar("fog_enable", opposite="fog_override"),
        "drawBrushModels": cvar("r_drawbrushmodels"),
        "drawWater": cvar("mat_drawwater"),
        "drawWaterFog": cvar("fog_enable_water_fog"),
        "drawWaterParticles": toggle("jh_water_particles_on", "jh_water_particles_off"),
        "drawStaticProps": cvar("r_drawstaticprops"),
        "drawDetailProps": cvar("r_drawdetailprops"),
        "drawOverlays": cvar("r_renderoverlayfragment"),
        "viewmodels": choices(["Opaque", "Transparent"], ["jh_trans_vmodels_off", "jh_trans_vmodels_on"]),
        "showViewmodels": cvar("r_drawviewmodel"),
        "minViewmodels": cvar("tf_use_min_viewmodels"),
        "flipViewmodels": cvar("cl_flipviewmodels"),
        "viewmodelFov": cvar("viewmodel_fov"),
        # ------------------------------------------------------------------ Sprays
        # The mockup dropped Spraypaint's Color: each +jh_spraypaint_<colour> bind has its own (the Spray Binds list)
        "spraySize": choices(SIZES, ["jh_sprayp_size_small", "jh_sprayp_size_default", "jh_sprayp_size_large"]),
        **{f"tempusSpray{n}": tempus_spray(n, spray_names) for n in range(1, 4)},
        # ------------------------------------------------------------------ Speedos
        **{f"soldier{n}": slot("s", n, soldier) for n in range(1, 5)},
        **{f"demoman{n}": slot("d", n, demo) for n in range(1, 4)},
        "soldierSize": choices(SIZES, ["jh_speedo_s_size_small", "jh_speedo_s_size_medium", "jh_speedo_s_size_large"]),
        "demomanSize": choices(SIZES, ["jh_speedo_d_size_small", "jh_speedo_d_size_medium", "jh_speedo_d_size_large"]),
        "soldierRounding": toggle("jh_speedo_s_round_always", "jh_speedo_s_round_never"),
        "demomanRounding": toggle("jh_speedo_d_round_always", "jh_speedo_d_round_never"),
        "soldierShadows": toggle("jh_speedo_s_shadows_on", "jh_speedo_s_shadows_off"),
        "demomanShadows": toggle("jh_speedo_d_shadows_on", "jh_speedo_d_shadows_off"),
        "heightoUnits": choices(["Height", "Velocity"], ["jh_heighto_mode_height", "jh_heighto_mode_velocity"]),
        "heightoReset": toggle("jh_heighto_reset_on", "jh_heighto_reset_off"),
        "demomanPrecise": toggle("jh_demo_hspeedo_range_precise", "jh_demo_hspeedo_range_def"),
        "barPrecise": toggle("jh_bspeedo_precise_on", "jh_bspeedo_precise_off"),
        "barClass": choices(["Demoman", "Soldier"], ["jh_bspeedo_class_demo", "jh_bspeedo_class_sol"]),
        "barHorizontal": toggle("jh_bspeedo_h_visible", "jh_bspeedo_h_invisible"),
        "barVertical": toggle("jh_bspeedo_v_visible", "jh_bspeedo_v_invisible"),
        "barCompact": toggle("jh_bspeedo_compact_on", "jh_bspeedo_compact_off"),
        "barTransparent": toggle("jh_bspeedo_trans_on", "jh_bspeedo_trans_opaque"),
        "barMarkers": toggle("jh_bspeedo_ss_on", "jh_bspeedo_ss_off"),
        "barBorders": choices(["Disabled", "Minimal", "Outlined"],
                              ["jh_bspeedo_otype_none", "jh_bspeedo_otype_min", "jh_bspeedo_otype_outline"]),
        **{f"{o}{s}Mode": speedo(f"jh_color_speedos_{o[0]}_{s[0].lower()}_", f"jh_rainbow_{o[0]}_{s[0].lower()}")
           for o in ("soldier", "demoman") for s in ("Horizontal", "Vertical", "Absolute")},
        "soldierHeightoMode": speedo("jh_color_heighto_", "jh_rainbow_heighto"),
        **{f"bar{s}Mode": speedo(f"jh_color_bspeedo_{s[0].lower()}_", f"jh_rainbow_b_{s[0].lower()}")
           for s in ("Horizontal", "Vertical")},
        **{f"{o}{k}": color(f"{p}_dynclr_{a}_") for o, p in (("soldier", "jh_speedo_s"), ("demoman", "jh_speedo_d"),
                                                             ("bar", "jh_bspeedo"))
           for k, a in (("Main", "main"), ("Close", "cl"), ("Good", "good"))},
        **{f"heighto{k}": color(f"jh_heighto_dynclr_{a}_") for k, a in
           (("Main", "main"), ("Double", "dbl"), ("Triple", "trpl"), ("Max", "max"))},
        # ------------------------------------------------------------------ Crosshair
        "xhairVisible": toggle("jh_xhair_visible", "jh_xhair_invisible"),
        "xhairStyle": "glyph:jh_xhair_style_",       # + its 1-based position in the list
        "xhairSize": {str(n): f"jh_xhair_size_{n}" for n in range(4, 34, 2)},
        "xhairEdge": choices(["None", "Outline", "Shadow"], ["jh_xhair_edge_none", "jh_xhair_outline", "jh_xhair_shadow"]),
        "xhairColor": color("jh_color_xhair_"),
        # Both can be on: each logs its own event, which scripts/animations/hudanimations_crosshairs.txt's
        # DamagedPlayer runs
        "flashVisible": toggle("jh_xhair_animation_on", "jh_xhair_animation_off"),
        "flashColor": color("jh_color_xhair_flash_"),
        "hitVisible": toggle("jh_hitmarker_visible", "jh_hitmarker_invisible"),
        "hitStyle": "glyph:jh_hitmarker_style_",
        "hitSize": {str(n): f"jh_hitmarker_size_{n}" for n in range(4, 34, 2)},
        "hitColor": color("jh_color_hitmarker_"),
        "tfXhairVisible": cvar("crosshair"),
        # The menu shows the style picked here; it can't read the cvar
        "tfXhairStyle": {"Default": "exec tf2_crosshair_default",
                         **{str(n): f"cl_crosshair_file crosshair{n}" for n in range(1, 8)}},
        "tfXhairSize": cvar("cl_crosshair_scale"),
        "tfXhairRed": cvar("cl_crosshair_red"),
        "tfXhairGreen": cvar("cl_crosshair_green"),
        "tfXhairBlue": cvar("cl_crosshair_blue"),
    }
    return S


# Aliases the menu adds. GAP: a small alias over existing ones. NEW: a log file nothing reads yet (the feature isn't
# built); "new:<file>:<word>" writes <word> to cfg/jumphud/<file>.txt, "clear:<file>" empties it.
NEW_ALIASES = {
    "jh_tools_default": "jh_toolsblack_default; jh_toolswhite_default",
    "jh_tools_tile": "jh_toolsblack_tile; jh_toolswhite_tile",
    "jh_xhair_edge_none": "jh_xhair_edge_clear",
    # Rainbow logs $enableRainbow 1 into the speedo's own file, #based by its HUD material (materials/speedo/*/main.vmt,
    # bar/*speedo_bar.vmt) and by the menu's preview
    **{f"jh_rainbow_{k}": f"rainbow:jh_rainbow_{k}" for k in
       ("s_h", "s_v", "s_a", "heighto", "d_h", "d_v", "d_a", "b_h", "b_v")},
}



# Tiles' images: the mockup's previews (src/lib/assets/previews/<id>-<option>.webp), made into textures by the builder
UNCOMPRESSED = {"scoreboardLayout", "chatStyle"}   # DXT1 would smudge their text and edges
CONTAIN = {"viewmodels", "tfXhairStyle"}
ALIGN_RIGHT = {"viewmodels"}     # the launcher runs off the image's right edge, so it has to touch the tile's
ALIGN_LEFT = set()   # of (setting, option)

# Section Reset buttons (hasPreset): the HUD's presets, run before the section's settings go back to their defaults
SECTION_PRESETS = {"soldier": "jh_speedos_s_preset_jumphud", "demoman": "jh_speedos_d_preset_jumphud",
                   "bars": "jh_bspeedos_preset_jumphud"}
