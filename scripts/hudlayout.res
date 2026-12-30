// #base fullscreencolor.res
// =========================================================
// CROSSHAIR
// =========================================================
"#base"         "../resource/ui/custom/crosshair/crosshair.res"
// =========================================================
// CASUAL MAIN MENU
// =========================================================
// casual buttons, dashboard and the hotbar with only its HUD speedo keys, so the logo toggle only needs hud_reloadscheme. Before the menus below so
// it beats mainmenu_hotbar.res (as in mainmenuoverride.res); mainmenuoverride_jump.res, the jump fallback, is under JUMP/CASUAL
"#base"         "../../../cfg/jumphud/jh_mmoverride_casual.txt"
// =========================================================
// MAIN MENU: the hotbar, the pause menu window, the HUD Settings menu
// =========================================================
"#base"         "../../../cfg/jumphud/jh_saveloc_selected.txt"
"#base"         "../../../cfg/jumphud/jh_teleloc_selected.txt"
"#base"         "../../../cfg/jumphud/jh_largesaves.txt"     // Use Large Saveloc Hotbar: sizes the large bar and trims the hotbar, so before both
"#base"         "../../../cfg/jumphud/jh_lsave_sel.txt"     // the large bar's selected slots
"#base"         "../../../cfg/jumphud/jh_ltele_sel.txt"
"#base"         "../../../cfg/jumphud/jh_hotbar_soldier.txt"     // Main menu hotbar: which logged toggles show as on
"#base"         "../../../cfg/jumphud/jh_hotbar_demo.txt"
"#base"         "../../../cfg/jumphud/jh_hotbar_bars.txt"
"#base"         "../../../cfg/jumphud/jh_hotbar_maptext.txt"
"#base"         "../../../cfg/jumphud/jh_hotbar_inputs.txt"
"#base"         "../../../cfg/jumphud/jh_hotbar_health.txt"
"#base"         "../../../cfg/jumphud/jh_hotbar_ammo.txt"
"#base"         "../../../cfg/jumphud/jh_customization_submenu.txt"
"#base"         "../resource/ui/mainmenu_settings_test_state.res"     // HUD Settings control test bed (temporary): its logged files, then its panels
"#base"         "../resource/ui/mainmenu_settings_test.res"
"#base"         "../resource/ui/mainmenu_settings_state.res"     // the HUD Settings menu: its logged files, then its panels (hud_reloadscheme rereads this file, not mainmenuoverride.res)
"#base"         "../resource/ui/mainmenu_settings.res"
"#base"         "../resource/ui/mainmenu_hotbar.res"     // the complete hotbar, after its logged files and jh_customization_submenu.txt so they win
"#base"         "../resource/ui/mainmenu_largesaves.res"     // the large saveloc bar (hidden unless jh_largesaves.txt sizes it)
"#base"         "../../../cfg/jumphud/jh_friends.txt"     // Friends List: shows the friends window in mainmenu_window.res
"#base"         "../resource/ui/mainmenu_window.res"     // the pause menu window, after jh_mmoverride_casual.txt so Casual Mode can change it
"#base"         "../../../cfg/jumphud/jh_resprompt.txt"     // the first-run resolution prompt: its logged file, then the prompt (hidden by default)
"#base"         "../resource/ui/mainmenu_resolution_prompt.res"
"#base"         "layouts/hudlayout_customization.res"
// =========================================================
// CUSTOMIZATIONS
// =========================================================
// hud message toggle (ingame pop-up text)
"#base"         "../../../cfg/jumphud/jh_hudmessage.txt"
"#base"         "../resource/ui/hudmessage_on.res"
// tempus side panel position
"#base"         "../../../cfg/jumphud/jh_tempus_sidepanel_position.txt"
// Move HUD Inward (jh_ultrawide_on): the side panel's default position (Middle Right; the others load their own side), then the rest
"#base"         "../../../cfg/jumphud/jh_uw_right.txt"
"#base"         "../../../cfg/jumphud/jh_uw_hudlayout.txt"
// active shader
"#base"         "../resource/ui/shader.res"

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
// TEMPUS SPEEDO BG
// =========================================================
// after casual, which hides it: its position, height, corners and opacity, whether it shows, then the background itself
"#base"         "../../../cfg/jumphud/jh_tspeedobg_y.txt"
"#base"         "../../../cfg/jumphud/jh_tspeedobg_x.txt"
"#base"         "../../../cfg/jumphud/jh_tspeedobg_lines.txt"
"#base"         "../../../cfg/jumphud/jh_tspeedobg_round.txt"
"#base"         "../../../cfg/jumphud/jh_tspeedobg_alpha.txt"
"#base"         "../../../cfg/jumphud/jh_tempusspeedobg.txt"
"#base"         "../resource/ui/tempusspeedobg_base.res"
// =========================================================
// SLOT KEY MENUS
// =========================================================
// saveloc, visuals, spray, timer and speedo position. Here so they also show while spectating
"#base"         "../resource/ui/slotmenus.res"
// =========================================================
// TRANSPARENT VIEWMODELS
// =========================================================
"#base"         "../../../cfg/jumphud/jh_transparent_viewmodels.txt"
// =========================================================
// SPEEDOS
// =========================================================
"#base"         "../resource/ui/speedo.res"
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