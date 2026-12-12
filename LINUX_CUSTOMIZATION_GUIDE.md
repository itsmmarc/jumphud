# Linux Customization

Some HUD Settings options don't work on Linux. The menu marks them with a thin stripe at the left of the row and shows "Marked settings may be broken on Linux." under the preview. You can still click them, but the change may not show.

Many of these options can be turned on by hand instead. For each file listed below, uncomment the option you want (remove the `//` from the start of its line), then click **Apply Changes** in HUD Settings to reload the textures. Uncomment only one option per file.

Before you start, install the fonts in `jumphud/resource/scheme/fonts/`.

# Luxels

jumphud/materials/debug/debugluxels.vmt

# Triggers

jumphud/materials/tools/toolstrigger.vmt

# ToolsBlack

jumphud/materials/tools/toolsblack.vmt
jumphud/materials/test/color009.vmt

# ToolsWhite

jumphud/materials/lights/blue001.vmt
jumphud/materials/lights/blue002.vmt
jumphud/materials/lights/blue003.vmt
jumphud/materials/lights/blue004.vmt
jumphud/materials/lights/white_fill.vmt
jumphud/materials/lights/white001.vmt
jumphud/materials/lights/white001_nochop.vmt
jumphud/materials/lights/white002.vmt
jumphud/materials/lights/white002_nochop.vmt
jumphud/materials/lights/white003.vmt
jumphud/materials/lights/white003_nochop.vmt
jumphud/materials/lights/white007.vmt
jumphud/materials/lights/white008.vmt

# Spraypaint Size

jumphud/materials/sprays/spraypaint.vmt

# Weapon Sprays

The menu doesn't mark these as broken on Linux, but they haven't been tested there. If picking a spray has no effect, uncomment one `"include"` line in each file.

jumphud/materials/hud/obj_circle_blue.vmt (primary)
jumphud/materials/tools/toolshint.vmt (secondary)
jumphud/materials/vgui/achievements/tf_soldier_crouch_rocket_jump.vmt (melee)

# Damage Indicator

jumphud/materials/vgui/damageindicator.vmt

# Rocket Fire Color

jumphud/materials/effects/brightglow_y_nomodel_rtrail.vmt
jumphud/materials/effects/sc_brightglow_y_nomodel_rtrail.vmt

# Stickybomb Color

jumphud/materials/models/weapons/w_stickybomb/w_stickybomb_blue.vmt
jumphud/materials/models/weapons/w_stickybomb/w_stickybomb_red.vmt

# Sticky Trail Color

jumphud/materials/effects/circle2_stickypulse_blue.vmt
jumphud/materials/effects/circle2_stickypulse_red.vmt
jumphud/materials/effects/sc_softglow_stickytrail_blue.vmt
jumphud/materials/effects/sc_softglow_stickytrail_red.vmt

# Options with no manual fallback

These marked options don't have lines to uncomment yet:

- Speedo colors: the Colors and Dynamic Colors sections of every speedo page
- Speedo Bars > Transparent
- Rockets > Smoke Trail
- Visibility > Draw Water Particles
