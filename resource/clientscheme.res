// =========================================================
// COLORS SCHEME
// =========================================================
"#base"         "../../../cfg/jumphud/jh_tempusbg_scheme.txt"
// Shadow Style (resource/ui/custom/shadow/): Disabled clears the shadow colours, Offset takes the blur off the <Font>_Shadow
// fonts the shadow labels use (tools/shadow_fonts.py). Above colors_scheme.res so its colours win.
"#base"         "../../../cfg/jumphud/jh_shadow_style.txt"
"#base"         "ui/custom/shadow/blur.res"     // default: Blur (an empty jh_shadow_style.txt)
"#base"         "scheme/colors_scheme.res"
// =========================================================
// FONTS SCHEME
// =========================================================
"#base"         "scheme/font_paths.res"
// Tempus Speedo > Additive Color: off logs "additive" "0" on CenterPrintText. Above the font files, which set it to 1
"#base"         "../../../cfg/jumphud/jh_tspeedo_additive.txt"
// Damage Numbers > Size and Edge: "tall", "outline" and "dropshadow" on DamageFont. Above the font files, which set them too
"#base"         "../../../cfg/jumphud/jh_damagenum_size.txt"
"#base"         "../../../cfg/jumphud/jh_damagenum_edge.txt"
"#base"         "../../../cfg/jumphud/jh_font_primary.txt"
"#base"         "../../../cfg/jumphud/jh_font_secondary.txt"
"#base"         "../../../cfg/jumphud/jh_font_mono_cs.txt"
// The default fonts, IBM Plex Sans Condensed and IBM Plex Mono: what an empty jh_font_primary.txt and jh_font_mono_cs.txt
// mean. After the logged files so a picked font wins; every other font file sets the same keys (cfg/customization/jh_fonts.cfg).
"#base"         "ui/custom/fonts/font_prim_plexcond.res"
"#base"         "ui/custom/fonts/font_mono_cs_plexmono.res"
"#base"         "scheme/fonts_scheme.res"
// =========================================================
// BORDERS SCHEME
// =========================================================
"#base"         "scheme/borders_scheme.res"
// =========================================================
// CROSSHAIRS SCHEME
// =========================================================
"#base"         "../../../cfg/jumphud/jh_crosshair_edge.txt"
"#base"         "scheme/crosshairs_scheme.res"