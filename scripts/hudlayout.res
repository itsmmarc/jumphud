// #base fullscreencolor.res
// =========================================================
// CROSSHAIR
// =========================================================
"#base"         "../resource/ui/custom/crosshair/crosshair.res"
// =========================================================
// CASUAL MAIN MENU
// =========================================================
// casual buttons, dashboard and hidden hotbar, so the logo toggle only needs hud_reloadscheme. Before the menus below so
// it beats mainmenu_hotbar.res (as in mainmenuoverride.res); mainmenuoverride_jump.res, the jump fallback, is under JUMP/CASUAL
"#base"         "../../../cfg/jumphud/jh_mmoverride_casual.txt"
// =========================================================
// CUSTOMIZATIONS MENU
// =========================================================
"#base"         "../../../cfg/jumphud/jh_custom_speedo_s_slot_1_selected.txt"
"#base"         "../../../cfg/jumphud/jh_custom_speedo_s_slot_2_selected.txt"
"#base"         "../../../cfg/jumphud/jh_custom_speedo_s_slot_3_selected.txt"
"#base"         "../../../cfg/jumphud/jh_custom_speedo_s_slot_4_selected.txt"
"#base"         "../../../cfg/jumphud/jh_custom_speedo_d_slot_1_selected.txt"
"#base"         "../../../cfg/jumphud/jh_custom_speedo_d_slot_2_selected.txt"
"#base"         "../../../cfg/jumphud/jh_custom_speedo_d_slot_3_selected.txt"
"#base"         "../../../cfg/jumphud/jh_water_particles_check.txt"
"#base"         "../../../cfg/jumphud/jh_rocket_trails_check.txt"
"#base"         "../../../cfg/jumphud/jh_mirrorworld_check.txt"
"#base"         "../../../cfg/jumphud/jh_shader_mirrorworld_menu.txt"
"#base"         "../../../cfg/jumphud/jh_font_prim_selected.txt"
"#base"         "../../../cfg/jumphud/jh_font_mono_selected.txt"
"#base"         "../../../cfg/jumphud/jh_saveloc_selected.txt"
"#base"         "../../../cfg/jumphud/jh_teleloc_selected.txt"
"#base"         "../../../cfg/jumphud/jh_hotbar_soldier.txt"     // Main menu hotbar: which logged toggles show as on
"#base"         "../../../cfg/jumphud/jh_hotbar_demo.txt"
"#base"         "../../../cfg/jumphud/jh_hotbar_bars.txt"
"#base"         "../../../cfg/jumphud/jh_hotbar_maptext.txt"
"#base"         "../../../cfg/jumphud/jh_hotbar_inputs.txt"
"#base"         "../../../cfg/jumphud/jh_hotbar_health.txt"
"#base"         "../../../cfg/jumphud/jh_hotbar_maptime.txt"
"#base"         "../../../cfg/jumphud/jh_customization_submenu.txt"
"#base"         "../../../cfg/jumphud/jh_customization_menu.txt"
"#base"         "../resource/ui/mainmenu_settings_test_state.res"     // HUD Settings control test bed (temporary): its logged files, then its panels
"#base"         "../resource/ui/mainmenu_settings_test.res"
"#base"         "../resource/ui/mainmenu_settings_state.res"     // the HUD Settings menu: its logged files, then its panels (hud_reloadscheme rereads this file, not mainmenuoverride.res)
"#base"         "../resource/ui/mainmenu_settings.res"
"#base"         "../resource/ui/mainmenu_hotbar.res"     // the complete hotbar, after its logged files and jh_customization_submenu.txt so they win
"#base"         "../resource/ui/mainmenu_window.res"     // the pause menu window, after jh_mmoverride_casual.txt so Casual Mode can change it
"#base"         "layouts/hudlayout_customization.res"
// =========================================================
// CUSTOMIZATIONS
// =========================================================
// hud message toggle (ingame pop-up text)
"#base"         "../../../cfg/jumphud/jh_hudmessage.txt"
"#base"         "../resource/ui/hudmessage_on.res"
// tempus side panel position
"#base"         "../../../cfg/jumphud/jh_tempus_sidepanel_position.txt"
// active shader
"#base"         "../resource/ui/shader.res"
// tempus speedo bg
"#base"         "../../../cfg/jumphud/jh_tempusspeedobg.txt"

// =========================================================
// JUMP/CASUAL
// =========================================================
"#base"         "../../../cfg/jumphud/jh_hudlayout_casual.txt"
// main menu's jump values, the fallback for jh_mmoverride_casual.txt (loaded above the customizations menu)
"#base"         "../resource/ui/mainmenuoverride_jump.res"
// health shown in jump mode (jh_health_toggle); after casual so casual wins
"#base"         "../../../cfg/jumphud/jh_health_hudlayout.txt"
// =========================================================
// TEMPUS SIDEPANEL BG
// =========================================================
"#base"         "../../../cfg/jumphud/jh_tempusbg_panel.txt"
// =========================================================
// TRANSPARENT VIEWMODELS
// =========================================================
"#base"         "../../../cfg/jumphud/jh_transparent_viewmodels.txt"
// =========================================================
// CURRENT TIME
// =========================================================
"#base"         "../../../cfg/jumphud/jh_currenttime.txt"
"#base"         "../../../cfg/jumphud/jh_shadow_speedo_res.txt"     // Shadow style: Offset logs speedo_offset.res here
"#base"         "../resource/ui/custom/shadow/speedo_blur.res"      // default Blur: the map time's shadow panel at 0 0
"#base"         "../resource/ui/currenttime.res"
// =========================================================
// MAIN FONT ALIGNMENT
// =========================================================
// Centred for every main font but Coolvetica Italic, which logs hudlayout_font_prim_unalign.res. Below casual and health,
// so their positions still win over Coolvetica's offsets.
"#base"         "../../../cfg/jumphud/jh_font_prim_align_hudlayout.txt"
"#base"         "layouts/hudlayout_font_prim_align.res"
// =========================================================
// MAIN LAYOUT
// =========================================================
"#base"         "layouts/hudlayout_main.res"