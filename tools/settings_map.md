# HUD Settings map

Maps each setting in the jumphud-svelte mockup (`src/lib/mockups/settings.svelte.ts`) to the HUD alias that sets it and the file it logs to in `tf/cfg/jumphud/`. Used to build the new HUD Settings menu.

`alias_families.py` in this folder lists every alias family in `cfg/jh/settings/` and the file it logs to, which helps when updating this map. Run it from the HUD root: `python tools/alias_families.py cfg/jh/settings/*.cfg`.

`{a|b}` lists one alias per option, and `<color>` stands for the 20 standard colours. **Cvar** means a `CvarToggleCheckButton` or `CvarSlider` with no alias. Tags in the Notes column:

- **NEW**: the mockup has the option but the HUD doesn't. Gets a menu row, alias and log file, but nothing reads the log file yet.
- **GAP**: the feature exists but needs a small new alias.

## HUD page

| Mockup id | Options | Alias | Log file | Notes |
| --- | --- | --- | --- | --- |
| mainFont | 27 fonts | `jh_font_prim_{default\|cool_rgbold\|roboto\|...}` | `jh_font_primary.txt` (+ speedo, width, sourcescheme files) | Restart. Coolvetica Italic → `default` (the mockup merges `default` and `cool_italic`). HandelGothic → `quake`, TF2 → `tf`, Comic Sans → `comic`, IBM Plex Mono → `plexmono`, Bebas Neue → `bebas`, IBM Plex Sans Condensed → `plexcond`, Inter Tight → `intertight`, Roboto Condensed → `robotocond`, Sofia Sans Semi Condensed → `sofia`. |
| monoFont | same, NK57 first | `jh_font_mono_*` | `jh_font_mono_cs.txt`, `jh_font_mono_ss.txt` | Restart. |
| shadowStyle | Disabled, Offset, Blur (default) | `jh_shadow_style_{disabled\|offset\|blur}` | `jh_shadow_style.txt`, `jh_shadow_speedo.txt`, `jh_shadow_speedo_res.txt` | Restart. Files in `resource/ui/custom/shadow/`. Blur is the empty state: `clientscheme.res` #bases `blur.res` (`"blur" "2"` on the `<Font>_Shadow` fonts that `Main_Shadow`-coloured labels use; `tools/shadow_fonts.py` keeps the copies in sync) below `jh_shadow_style.txt`; the speedo digit shadows (`materials/speedo/*/s_l.vmt`, `s_r.vmt`) #base `jh_shadow_speedo.txt`, then the picked font's blurred digits (`jh_font_speedo_blur.txt`, logged by the font aliases; textures from `tools/speedo_shadow_blur.py`, with the 1-unit offset built in), then IBM Plex Sans Condensed's; `speedo_sol.res`, `speedo_demo.res` and `hudlayout.res` #base `speedo_blur.res` (their `Shadows_Container` at 0 0) below `jh_shadow_speedo_res.txt`. Offset logs `offset.res` (`"blur" "0"`), the sharp digits (`jh_font_speedo.txt`, then Plex) and `speedo_offset.res` (1 1) into those three files. Disabled logs `disabled.res` (zeroes the shadow colours). Other image shadows (icons) stay offset. |
| ammoStyle | Clip Only, Clip & Reserve | `jh_ammo_{minimal\|full}` | `jh_ammo_style.txt`, `jh_ammo_style_health.txt` | Showing or hiding ammo is the hotbar's Ammo key (`jh_ammo_toggle`: `jh_ammo_visible.txt`, `jh_ammo_cm_disable.txt`, state `jh_ammo_state.txt`), a separate file so the style stays. |
| stickyCount | toggle | `jh_pipes_{enable\|disable}` | `jh_pipes_disable.txt` | |
| stickyCountZero | toggle | `jh_pipes_zero_{on\|off}` | `jh_pipes_zero.txt` | Off by default (empty). A 0 while no stickies are out, in Casual too (`resource/ui/custom/demopipes/demopipes_zero.res`). Hidden with stickyCount off (jump mode only, like the count). Not in the preview |
| stickyZeroColor | colours | `jh_color_stickyzero_<color>` | `jh_color_stickyzero.txt` | The 0's color (`NoPipesLabel`), in Casual too. An empty file means White. Not in the preview |
| stickyArmColor | colours | `jh_color_stickycount_<color>` | `jh_color_stickycount.txt` | The sticky count while a sticky arms, white otherwise. Logs an animation event (loaded by `hudanimations_manifest.txt`); an empty file means Grey (`hudanimations_stickytimer.txt`) |
| stickyChargeBar | toggle | `jh_sticky_chargebar_{on\|off}` | `jh_stickycharge_bar.txt` | On by default (empty). Jump mode only: off moves the bar off the screen, with the markers pinned to it (`resource/ui/custom/stickycharge/stickycharge_off.res`), and `huddemomancharge_casual.res` puts it back |
| chargeMarkers | toggle | `jh_sticky_markers_{on\|off}` | `jh_stickycharge_markers.txt` | |
| inputSize | Small, Medium, Large | `jh_skeys_size_{small\|med\|large}` | `jh_skeys_size.txt` | |
| inputPosition | 4 corners | `jh_skeys_position_{tl\|tr\|bl\|br}` | `jh_skeys_position.txt` | |
| inputColor | colours | `jh_color_skeys_<color>` | `jh_color_skeys.txt` | |
| rocketTimer | toggle | `jh_rockettimer_{visible\|invisible}` | `jh_rockettimer_visible.txt` | Off by default (empty). Also switched per class by `jh_rockettimer_{on\|off}` in `cfg/jh/modes/jump.cfg`: both must be on. |
| rocketTimerStyle | Horizontal, Vertical | `jh_rockettimer_{horizontal\|vertical}` | `jh_rockettimer_style.txt` | An empty file means Horizontal. Vertical is `resource/ui/custom/rockettimer/vertical.res` |
| rocketTimerColor / rocketTimerFlash / rocketTimerOutline | colours | `jh_color_rtimer_{main\|flash\|line}_<color>` | `jh_color_rtimer_{main\|flash\|line}.txt` | The fill, its color for the last 0.15 seconds, and the lines at its ends |
| stickyTimer | toggle | `jh_stickytimer_{visible\|invisible}` | `jh_stickytimer_visible.txt` | Off by default (empty). Only shows for Demoman, as it's inside `HudDemomanPipes`. |
| stickyTimerStyle | Horizontal, Vertical | `jh_stickytimer_{horizontal\|vertical}` | `jh_stickytimer_style.txt` | An empty file means Horizontal. Vertical is `resource/ui/custom/stickytimer/vertical.res` |
| stickyTimerColor / stickyTimerFlash / stickyTimerOutline | colours | `jh_color_stimer_{main\|flash\|line}_<color>` | `jh_color_stimer_{main\|flash\|line}.txt` | The fill, its color for the last 0.15 seconds, and the lines at its ends |
| pipeTimer | toggle | `jh_pipetimer_{visible\|invisible}` | `jh_pipetimer_visible.txt` | Off by default (empty). On `#base`s `resource/ui/custom/pipetimer/visible.res`, the picked type, over `pipetimer_hidden.res` |
| pipeStyle | Crosshair Bar, Charge Bar, Separate Bar | `jh_pipetimer_type_{crosshair\|charge\|center}` | `jh_pipetimer_type.txt` | An empty file means Crosshair Bar (`pipetimer_base.res`). Charge Bar = `pipetimer_chargeslot.res`, Separate Bar = `pipetimer_center.res`, which hide it |
| pipeColor / pipeFlash / pipeOutline | colours | `jh_color_pipetimer_{main\|flsh\|line}_<color>` | `jh_color_pipetimer_{main\|flash\|line}.txt` | Outline (Crosshair Bar's end lines) only shows in the menu for Crosshair Bar |
| holdResetTime | 0.2s–1.0s | `jh_holdreset_t_{2…10}` | `jh_holdreset_time.txt` | Tenths of a second; an empty file means 0.6. The file holds `jh_holdreset_s_<n>`, which points `±jh_holdreset` at that time's events in `hudanimations_holdreset.txt`; `jh_state.cfg` execs it at startup |
| damageColor | Default, Rainbow, Disabled, colours | `jh_damage_i_{default\|rainbow\|none\|<color>}` | `jh_damageindicator_clr.txt` | |
| tempusPosition | 6 positions | `jh_tempus_sidepanel_{tl\|tr\|ml\|mr\|bl\|br}` | `jh_tempus_sidepanel_position.txt` | Middle Right is the default (`def`). |
| tempusBackground | toggle | `jh_tempusbg_{enable\|disable}` | `jh_tempusbg_scheme.txt`, `jh_tempusbg_panel.txt` | Restart |
| chatPosition | Top, Bottom | `jh_chat_position_{top\|bot}` | `jh_chat_position.txt` | |
| chatStyle | Default, Minimal | `jh_chat_style_{default\|minimal}` | `jh_chat_style.txt`, `jh_chat_scheme.txt` | Restart. Image tiles. The chat from before 3.0.0, in `resource/ui/custom/chatstyle/`. The first is loaded by `basechat.res`, the second by `chatscheme.res` |
| teamStyle | Large, Small | `jh_teamstatus_{large\|small}` | `jh_teamstatus.txt` | |
| scoreboardLayout | Stacked, Left to Right | `jh_scoreboard_{stacked\|split}` | `jh_scoreboard_stack.txt`, `jh_scoreboard_stack_c.txt`, `jh_scoreboard_stack_m.txt` | Empty files mean Left to Right. The second is for Casual, loaded by `scoreboard_casual.res`, and the third for MvM, loaded by `mvmscoreboard.res` |
| scoreboardDetails | toggle | `jh_scoreboard_details_{on\|off}` | `jh_scoreboard_simple.txt` | On by default (empty). Casual and MvM. Off logs `#base scoreboard_simple.res`, which makes `LocalPlayerStatsPanel` shorter. Its pins in `scoreboard_casual_base.res` and `scoreboard_stacked_casual.res` decide if it moves |
| classModels | toggle | `jh_classmodels_{on\|off}` | `jh_classmenu_models.txt`, `jh_classmenu_models_c.txt`, `jh_classmenu_models_off.txt` | On by default. The first two log `#base classselection_models.res` (Jump) and `classselection_models_casual.res`, so the weapon models are only loaded while on, and the base files have the class icons. Startup logs them (`jh_classmodels_state` in `state.cfg`), then execs the third, which clears them if it's off |
| scoreboardMouse | toggle | Cvar `tf_scoreboard_mouse_mode` | | |
| scoreboardPing | toggle | Cvar `tf_scoreboard_ping_as_text` | | |
| damageNumbers / healingNumbers / damageBatching | toggles | Cvars `hud_combattext`, `hud_combattext_healing`, `hud_combattext_batching` | | |
| damageNumberColor | Default, colours | `jh_color_dmgnum_{default\|<color>}` | | Sets TF2's cvars `hud_combattext_{red\|green\|blue}`, so it applies at once. TF2 takes the damage color only from these; `NegativeColor` in the `.res` does nothing. The menu can't read them, so it shows Default until a color is picked |
| healingColor | Default, colours | `jh_color_healnum_{default\|<color>}` | `jh_color_healnum.txt` | `PositiveColor`. `huddamageaccount.res` #bases it above `huddamageaccount_base.res` |
| damageSize | 12–36 by 4 | `jh_damagenum_size_N` | `jh_damagenum_size.txt` | Restart. `tall` of the `DamageFont` font; `clientscheme.res` #bases it above `jh_font_primary.txt`. An empty file means 20 |
| damageEdge | None, Outline, Shadow | `jh_damagenum_edge_{none\|outline\|shadow}` | `jh_damagenum_edge.txt` | Restart. Same method. An empty file means Shadow |
| ultrawide | toggle | `jh_ultrawide_{on\|off}` | `jh_uw_{left\|right\|hudlayout}.txt` | Off by default (empty). Moves side items to their 16:9 places (`c-422`, `cs-1+422`), one file per side in `resource/ui/custom/ultrawide/`, plus `hudlayout.res`. The input display's and Tempus panel's position files are wrappers: that side's log, then `<file>_base.res` |
| closedCaptions | toggle | Cvar `closecaption` | | |
| playerModel | toggle | Cvar `cl_hud_playerclass_use_playermodel` | | |
| friendsList | toggle | `jh_friends_{on\|off}` | `jh_friends.txt` | Off by default. Logs `#base resource/ui/custom/friends/friends.res`, the friends list in an Inset Well window mirrored on the right of the menu window, as tall as the in-game one, with 18-unit rows (`tools/build_menu_window.py`), so the list (which costs performance) is only loaded while on. Shows at the main menu and in-game (`FriendsList`, a `gamemenu.res` entry with no OnlyAtMenu/OnlyInGame). `mainmenu_window.res` keeps a hidden `FriendsWindow` stub, since TF2 keeps a panel it made after its block stops loading. `#base`d by `mainmenuoverride.res` and `scripts/hudlayout.res`, so it applies on `hud_reloadscheme`. |
| consoleLog | toggle | `jh_conlog_{on\|off}` | `jh_conlog_state.txt` | Off by default. Points `console_unlog` (`cfg/jh/core/aliases.cfg`), which every logging alias ends with, at `con_logfile console.log` or at `exec jh/core/console_nolog.cfg` (`con_logfile ""`, a file since quotes can't nest in an alias). Startup restores it through `jh_state.cfg`. |
| windowResolution | None (default), 2160p … 600p | `jh_resolution_reset` (None), `jh_resolution_{2160\|...\|600}` | `jh_frameborder.txt`, `jh_inventorybg.txt`, `jh_demoui.txt`, `jh_demoui2.txt`, `jh_chatframe.txt` | Restart (window borders, demo windows; the inventory background applies on reload). Sets three fixes. Demo windows: `#base resource/ui/custom/demoui/[demoui2_]<h>.res` moves demoui's and demoui2's content under the header lines (tools/build_demo_ui.py; empty = the stock layout). Window borders: `#base resource/ui/custom/frameborder/<h>.res` (1080p and below share 1080.res; empty = the plain top in sourcescheme_base.res). Inventory background: `LoadoutCustomBackground` YPos for the height (empty = -38, 1080p's), #base'd by inventorybackground.res. The first-run prompt sets it too (its keys log the menu's item numbers, which start at 1 after None). |

## World page

| Mockup id | Options | Alias | Log file | Notes |
| --- | --- | --- | --- | --- |
| shader | None, Mirror World, Exposure + 9 | `jh_shader_{none\|mirrorworld\|exposure\|celshade\|...\|redtint}` | `jh_shader.txt`, `jh_shader_visiblity.txt` | Mirror World is a tile (mockup e1b7a4f): `jh_shader_mirrorworld` logs `#base shader_mirrorworld.res` into `jh_shader.txt` and runs `jh_mirrorworld_on` (mouse, keys, main menu flip). Every other tile and None run `jh_shader_unmirror` first, which `jh_mirrorworld.cfg` points at `jh_mirrorworld_off` and `jh_mirrorworld_off.cfg` empties (both run at startup through `jh_mirrorworld_config.txt`). None turns visibility off. Each log also sets the pause menu's overlay (`MainMenuOverride > CustomShaderOverlay > SubButton`, in-game only), so every shader shows there; `hudlayout_customization.res` leaves its image and visible to `shader.res`. `jh_shader_mirrorworld.txt` and `jh_shader_mirrorworld_menu.txt` are no longer read. Exposure is the HUD's own shader (`shaders/fxc/exposure_ps20b.vcs`, source and build line in `tools/shadersrc/exposure/`); its tile image `shader-exposure.webp` was made by running the shader's maths on `shader-none.webp`. |
| luxels | Default, Glass, Clear | `jh_luxels_{default\|glass\|glassclear}` | `jh_luxels.txt` | An empty file means Glass |
| triggers | Default, Hex | `jh_triggers_{default\|hex}` | `jh_triggers.txt` | |
| tools | Default, Tile | `jh_toolsblack_*` + `jh_toolswhite_*` | `jh_toolsblack.txt`, `jh_toolswhite.txt` | **GAP**: needs one alias that sets both. |
| rocketColor | Default, Rainbow, colours | `jh_rocket_fire_{default\|rainbow\|<color>}` | `jh_rocketfiretrails.txt` | |
| rocketTrails | toggle | `jh_rocket_trails_{on\|off}` | `jh_rocketrails.txt` | |
| stickyColor | Default, Rainbow, colours | `jh_stickybomb_*` | `jh_stickybombs.txt` | The aliases exist; only the menu row is new. |
| stickyTrailColor | Default, Rainbow, colours | `jh_stickytrail_*` | `jh_stickytrails.txt` | Same as above. |
| drawFog | toggle | Cvar `fog_enable`, and `fog_override` as its opposite | | One click toggles both; the box shows `fog_enable`. Off is `fog_override 1`, `fog_enable 0` |
| drawBrushModels | toggle | Cvar `r_drawbrushmodels` | | |
| drawWater | toggle | Cvar `mat_drawwater` | | |
| drawWaterFog | toggle | Cvar `fog_enable_water_fog` | | |
| drawWaterParticles | toggle | `jh_water_particles_{on\|off}` | `jh_water_particles*.txt` | The in-game Visuals menu has it too, and reloads its materials straight away (`jh_slm_particles_*`) |
| drawStaticProps | toggle | Cvar `r_drawstaticprops` | | |
| drawDetailProps | toggle | Cvar `r_drawdetailprops` | | |
| drawOverlays | toggle | Cvar `r_renderoverlayfragment` | | |
| viewmodels | Opaque, Transparent | `jh_trans_vmodels_{off\|on}` | `jh_transparent_viewmodels.txt` | |
| showViewmodels | toggle | Cvar `r_drawviewmodel` | | |
| minViewmodels | toggle | Cvar `tf_use_min_viewmodels` | | |
| flipViewmodels | toggle | Cvar `cl_flipviewmodels` | | Has a note ("Only changes while spectating or not on a server"): a 48-tall row with a second label in `Menu_Note`. |
| viewmodelFov | 0–150 | Cvar `viewmodel_fov` | | |

## Sprays page

The page's sections are Spraypaint, Weapon Sprays and Spray Binds. The mockup dropped Spraypaint's Color setting, since each `+jh_spraypaint_<color>` bind has its own colour. `+jh_spraypaint` uses the color picked in the in-game Spraypaint menu (`jh_spraypaintmenu`, `tools/build_slot_menus.py`).

| Mockup id | Options | Alias | Log file | Notes |
| --- | --- | --- | --- | --- |
| spraySize | Small, Medium, Large | `jh_sprayp_size_{small\|default\|large}` | `jh_spraypaint_size.txt` | Medium → `default` (clears the file). |
| tempusSpray1-3 | Default, the 19 `cfg/jh/core/spraylist.cfg` names | `jh_tspray<n>_{default\|<name in lower case>}` | `jh_tspray<n>.txt` | Works on Linux (tested 2026-12-16). The Tempus plugin's three decals (1 `hud/obj_circle_blue.vmt`, 2 `tools/toolshint.vmt`, 3 `vgui/achievements/tf_soldier_crouch_rocket_jump.vmt`) are **patch** materials: they `#base` the log file, then `<name>_default.vmt`, whose `include` is `<name>_orig.vmt` (the game's original). Picking a spray logs `x { include materials/<Name>.vmt }`, so the spray's own shader is used (the FB and WH ones and WallhackLarge are UnlitGeneric; the WH ones add `$ignorez`). All but WallhackLarge and Golly are 4096 units across (texture width x `$decalscale`: 4 for the 1024 textures, 8 for the 512 dev ones), tiled at `scale` = 2 x `$decalscale`. Aliases in `cfg/jh/settings/jumpsettings.cfg`; applied by `jh_reloadkeymaterials` (tested on the main menu 2026-12-09 with ImagePanels showing the three materials). |

The Spraypaint section's bind list (`SprayBinds`) and the Spray Binds section (`SprayMenuBind`, `TempusSprayBinds`) have no settings. They're the mockup's group `info` blocks: the commands, as buttons that print them to the console and open it (`build_settings_menu.spray_binds`, `spray_menu_bind`, `tempus_spray_binds`).

## Speedos page

`s` = Soldier, `d` = Demoman, `b` = bars. Slot options use `h`, `v`, `a`, `heighto` and `none`.

| Mockup id | Options | Alias | Log file | Notes |
| --- | --- | --- | --- | --- |
| soldier1–4 | 5 speedos | `jh_slotN_s_select_{heighto\|h\|v\|a\|none}` | `jh_s_slot_N.txt` | Also writes `jh_custom_speedo_s_slot_N_selected.txt` for the old menu. Replace that with the new menu's state. |
| demoman1–3 | 4 speedos | `jh_slotN_d_select_{h\|v\|a\|none}` | `jh_d_slot_N.txt` | Same as above. |
| {soldier,demoman}Size | Small, Medium, Large | `jh_speedo_{s\|d}_size_*` | `jh_speedo_{s\|d}_size.txt` | |
| {soldier,demoman}Rounding | toggle | `jh_speedo_{s\|d}_round_{always\|never}` | `jh_speedo_{s\|d}_rounding.txt` | |
| {soldier,demoman}Shadows | toggle | `jh_speedo_{s\|d}_shadows_{on\|off}` | `jh_speedo_{s\|d}_shadows.txt` | |
| heightoUnits | Height, Velocity | `jh_heighto_mode_{height\|velocity}` | `jh_heighto_mode.txt` | |
| heightoReset | toggle | `jh_heighto_reset_{on\|off}` | `jh_heighto_reset.txt` | On (empty file): a rocket hit in the air restarts the height. Off sets `$h_perHit` 0 in `heighto/math.vmt`: the total since last standing, falls included |
| {owner}{H,V,A}Mode + Color | Dynamic, Rainbow, Static colour | `jh_color_speedos_{s\|d}_{h\|v\|a}_{dynamic\|<color>}`, `jh_color_bspeedo_{h\|v}_*` | `jh_color_speedos_*.txt`, `jh_color_bspeedo_*.txt` | **NEW**: per-speedo Rainbow. Today's Rainbow is the global `jh_speedorainbow` (`jh_speedorainbow.txt`). |
| soldierHeightoMode + Color | Dynamic, Rainbow, Static colour | `jh_color_heighto_{dynamic\|<color>}` | `jh_color_heighto.txt` | **NEW**: Rainbow |
| {owner}{Main,Close,Good} | colours | `jh_speedo_{s\|d}_dynclr_{main\|cl\|good}_<color>`, `jh_bspeedo_dynclr_*` | `jh_*_dynclr_{main\|close\|good}.txt` | The colour files are in lower-case folders (`speedo/colors/colormain/` etc.): on Linux a capital letter in a folder of a logged `#base` path doesn't load. |
| heighto{Main,Double,Triple,Max} | colours | `jh_heighto_dynclr_{main\|dbl\|trpl\|max}_<color>` | `jh_heighto_dynclr_*.txt` | The colour files are in lower-case folders (`speedo/colors/colormain/` etc.): on Linux a capital letter in a folder of a logged `#base` path doesn't load. |
| demomanPrecise | toggle | `jh_demo_hspeedo_range_{precise\|def}` | `jh_hspeedo_demo_range.txt` | `#base`d by `ranges/hspeedo_demo.vmt`. Empty is Precise (the default, also what reset sets); `_def` logs `hspeedo_demo_base.vmt`. Only Demoman's speedos: the bars have their own |
| barPrecise | toggle | `jh_bspeedo_precise_{on\|off}` | `jh_bspeedo_range.txt` | `#base`d by `ranges/hspeedo_bar.vmt` (the horizontal bar and its `sweetspot_h_*` markers). Empty is Precise; off logs `hspeedo_demo_base.vmt`. Hidden while Class is Soldier (the mockup's `shownWhen`, `hide_row` in the builder) |
| barClass | Demoman, Soldier | `jh_bspeedo_class_{demo\|sol}` | `jh_bspeedo_class.txt`, `jh_bspeedo_class_v.txt` | Soldier: `speedo_b/speedo_bars_soldier.res` (the horizontal fill is `speedo/bar/hspeedo_bar_sol`: Soldier's ranges, 1 / 4400 so 1100 is in the middle; one marker, `sweetspot_v_h_1`; no vertical markers) and `ranges/none.vmt` for `vspeedo_bar.vmt` (always Main, Compact's sideways bar too) |
| barHorizontal / barVertical | toggle | `jh_bspeedo_{h\|v}_{visible\|invisible}` | `jh_bspeedo_{h\|v}_visibility.txt` | |
| barCompact | toggle | `jh_bspeedo_compact_{on\|off}` | `jh_bspeedo_compact.txt` | `#base`s `speedo_b/speedo_bars_compact.res` (after the visibility files: `speedo_bars_h_off.res` moves the sideways bar to the bottom row). The fill is `speedo/bar/vspeedo_bar_h` (`vspeedo_bar` with `$rotate -90`, 1/4400 per speed: 1100 in the middle, 2200 at the right cap); the markers are `sweetspot_v_h_*`, the caps and outline reuse the horizontal bar's. |
| barTransparent | toggle | `jh_bspeedo_trans_{on\|opaque}` | `jh_barspeedo_transparency.txt` | |
| barMarkers | toggle | `jh_bspeedo_ss_{on\|off}` | `jh_barspeedo_sweetspots.txt` | |
| barBorders | Disabled, Minimal, Outlined | `jh_bspeedo_otype_{none\|min\|outline}` | `jh_barspeedo_otype.txt` | Exists already, despite the TODO in the mockup. |
| tempusSpeedoYoff | 0.00 to 1.00 in 0.01 steps | `jh_tspeedo_yp_<0-100>` | `jh_tspeedo_y.txt`, `jh_tspeedobg_y.txt` | The first file holds `jh_tspeedo_y_<n>`, which only runs `sm_speedo_yoff`, and `jh_tempusspeedo_apply` execs it (class configs, `#user/tempus_speedo.cfg`). The second moves the background. Empty is never picked: nothing is sent and the background is at 0.67. It has no row: the in-game Speedo Position menu sets it. Made by `tools/build_tempus_speedo.py`. |
| tempusSpeedoXoff | 0.00 to 1.00 in 0.01 steps, Center | `jh_tspeedo_xp_{0-100\|c}` | `jh_tspeedo_x.txt`, `jh_tspeedobg_x.txt` | The same with `sm_speedo_xoff`, whose default is 0.4555. The background's `xpos` is a fraction of the screen's width (`bg_left`), since the position is one too |
| tempusSpeedoColor | Default, Rainbow, colours | `jh_tspeedo_cp_{default\|rainbow\|<color>}` | `jh_tspeedo_c.txt` | Holds `jh_tspeedo_c_<color>`. Empty is Default, which sends no colour on spawn; picking it runs `sm_speedored` twice to go back to the plugin default. Rainbow runs `sm_speedocustom` first, as `sm_speedorainbow` only toggles |
| tempusSpeedoAdditive | toggle | `jh_tspeedo_additive_{on\|off}` | `jh_tspeedo_additive.txt` | `additive` on the `CenterPrintText` font, `#base`d in `clientscheme.res` above the font files, which all set it to 1 (the default), so only off is logged. Needs a restart |
| tempusSpeedoSuffix | toggle | `jh_tspeedo_suffix_{on\|off}` | `jh_tspeedo_suffix.txt` | Holds `jh_tspeedo_suffix_{1\|0}`, which runs `sm_speedosuffix`. `jh_tempusspeedo_apply` execs it. Empty is never picked: nothing is sent on spawn. Reset empties it and sends 1 once (`jh_tspeedo_suffix_reset`) |
| tempusSpeedoAuto | toggle | `jh_tspeedo_auto_{on\|off}` | `jh_tspeedo_auto.txt` | Holds `jh_tspeedo_s_go`, which sends the picked speedos. `jh_tempusspeedo_spawn` execs it, in the class configs only: with the hotbar's speedo keys it would undo them. Empty is off: nothing is sent |
| tempusSpeedoSpawn | any of H, V, A | `jh_tspeedo_sp_{off\|h\|v\|a\|hv\|ha\|va\|hva}` | `jh_tspeedo_spawn.txt` | Holds `jh_tspeedo_sw_<speedos>`, which points `jh_tspeedo_s_go` at `jh_tspeedo_s_<speedos>` (`sm_hspeedo`, `sm_vspeedo` and `sm_aspeedo`, each 1 or 0). Empty is H |
| tempusSpeedoBg | toggle | `jh_tempusspeedobg_{on\|off}` | `jh_tempusspeedobg.txt` | Shows `tempusspeedobg_base.res`, which `scripts/hudlayout.res` always loads |
| tempusSpeedoLines | 1, 2, 3 Speedos | `jh_tspeedobg_lines_{1\|2\|3}` | `jh_tspeedobg_lines.txt` | A panel per height (`Lines1` to `Lines3`), since how low each can go depends on its height |
| tempusSpeedoRounded | toggle | `jh_tspeedobg_round_{on\|off}` | `jh_tspeedobg_round.txt` | `PaintBackgroundType` |
| tempusSpeedoOpacity | 5 blacks | `jh_tspeedobg_alpha_{lightest\|light\|medium\|dark\|black}` | `jh_tspeedobg_alpha.txt` | `bgcolor_override`. Empty is `TransparentBlack` |
| Section Reset | | `jh_speedos_s_preset_jumphud`, `jh_speedos_d_preset_jumphud`, `jh_bspeedos_preset_jumphud` | | |

## Crosshair page

| Mockup id | Options | Alias | Log file | Notes |
| --- | --- | --- | --- | --- |
| xhairVisible | toggle | `jh_xhair_{visible\|invisible}` | `jh_crosshair_visibility.txt` | |
| xhairStyle | 88 glyphs | `jh_xhair_style_N` | `jh_crosshair_style.txt` | N = position in the mockup list + 1 (checked: 1 `!`, 2 `#`, 3 `$`, 88 `~`). |
| xhairSize / hitSize | 4–32, even | `jh_{xhair\|hitmarker}_size_N` | `jh_{crosshair\|hitmarker}_size.txt` | |
| xhairEdge | None, Outline, Shadow | `jh_xhair_{outline\|shadow}`; None → `jh_xhair_edge_clear` | `jh_crosshair_edge.txt` | Restart. **GAP**: no `jh_xhair_edge_none` alias. |
| xhairColor / flashColor / hitColor | colours | `jh_color_{xhair\|xhair_flash\|hitmarker}_<color>` | `jh_color_{crosshair\|crosshair_flash\|hitmarker}.txt` | |
| flashVisible / hitVisible | on, off | `jh_xhair_animation_{on\|off}`, `jh_hitmarker_{visible\|invisible}` | `jh_crosshair_onhit.txt`, `jh_hitmarker_onhit.txt` | Both can be on: each logs its own event (`DamagedPlayerFlash`, `DamagedPlayerHitmarker`), which `DamagedPlayer` in `scripts/animations/hudanimations_crosshairs.txt` runs. |
| hitStyle | 88 glyphs | `jh_hitmarker_style_N` | `jh_hitmarker_style.txt` | The crosshair's list, same numbering as `jh_xhair_style_N` (1 `!`, 22 `8`, 88 `~`). |
| tfXhairVisible | toggle | Cvar `crosshair` | | |
| tfXhairStyle | Default, 1–7 | `engine cl_crosshair_file crosshairN`; Default → `engine exec tf2_crosshair_default` | | One button per style, as in the old menu. The menu can't show which one is selected, because it can't read cvars. |
| tfXhairSize | 10–50 | Cvar `cl_crosshair_scale` | | |
| tfXhairRed / Green / Blue | 0–255 | Cvar `cl_crosshair_{red\|green\|blue}` | | |

## Menu-wide

| Mockup feature | HUD | Notes |
| --- | --- | --- |
| Reset All | `jh_customization_reset` | Covers every alias-based setting (checked 2026-12-16) except consoleLog, which it leaves alone. Cvar settings are not reset. |
| Apply Changes | `jh_reloadkeymaterials` + `hud_reloadscheme` | Plus a new *pending* log file. |
| Old menu state | `jh_custom_*`, `jh_font_*_sel_*`, `jh_slotN_*_select_menu_*`, `jh_custom_confirm_*` | They write into the old `SafeMode` paths. Replace them with the new menu's state, then delete them at cutover. |
