"Resource/GameMenu.res"
{
    "CustomShaderOverlay"
    {
        "label"             "."
        "Command"           "engine"
        "OnlyInGame"        "1"
    }
    // ====================================================================================================================================================
    // MAIN MENU BUTTONS: laid out in the pause menu window (resource/ui/mainmenu_window.res, tools/build_menu_window.py),
    // which draws their labels and icons itself (each button's own text is hidden under its hover image)
    // ====================================================================================================================================================
    "Window_InGame"	// the in-game layout of the window (with the tool row): a panel the game shows or hides
    {
        "label"             "."
        "Command"           "engine"
        "OnlyInGame"        "1"
    }
    "Window_AtMenu"	// the main menu layout: shorter, with copies of the rows below
    {
        "label"             "."
        "Command"           "engine"
        "OnlyAtMenu"        "1"
    }
    "FriendsList"	// the friends list window, at the main menu and in-game (shown by its setting, jh_friends.txt)
    {
        "label"             "."
        "Command"           "engine"
    }
    "CasualToggle_Jump"
    {
        "label"             " "
        "Command"           "engine jh_mode_casual; jh_reload_keepmenu"
        "tooltip"           "Enable Casual Mode"
        "OnlyInGame"        "1"
    }
    "CasualToggle_Casual"
    {
        "label"             "0"
        "Command"           "engine jh_mode_jump; jh_reload_keepmenu"
        "tooltip"           "Enable Jump Mode"
        "OnlyInGame"        "1"
    }
    "Servers"
    {
        "label"             "Servers"
        "Command"           "OpenServerBrowser"
        "OnlyInGame"        "1"
    }
    "Create"
    {
        "label"             "+"
        "Command"           "OpenCreateMultiplayerGameDialog"
        "OnlyInGame"        "1"
    }
    "Items"
    {
        "label"             "Items"
        "Command"           "engine open_charinfo"
        "OnlyInGame"        "1"
    }
    "Settings"
    {
        "label"             "Settings"
        "Command"           "OpenOptionsDialog"
        "OnlyInGame"        "1"
    }
    "Advanced"
    {
        "label"             "Adv. Settings"
        "Command"           "opentf2options"
        "OnlyInGame"        "1"
    }
    "HUDSettings"
    {
        "label"             "HUD Settings"
        "Command"           "engine alias jh_m_anim_go jh_m_anim_go_plain; alias jh_m_anim_end jh_m_anim_end_plain; jh_m_probe; cl_mainmenu_safemode 1; mat_queue_mode 0; gameui_preventescape"
        "OnlyInGame"        "1"
    }
    "Quit"
    {
        "label"             "Quit"
        "Command"           "quit"
        "OnlyAtMenu"        "1"
    }
    // the main menu layout's copies (Window_AtMenu), with Quit above
    "CasualToggle_Jump_AtMenu"
    {
        "label"             " "
        "Command"           "engine jh_mode_casual; jh_reload_keepmenu"
        "tooltip"           "Enable Casual Mode"
        "OnlyAtMenu"        "1"
    }
    "CasualToggle_Casual_AtMenu"
    {
        "label"             "0"
        "Command"           "engine jh_mode_jump; jh_reload_keepmenu"
        "tooltip"           "Enable Jump Mode"
        "OnlyAtMenu"        "1"
    }
    "Servers_AtMenu"
    {
        "label"             "Servers"
        "Command"           "OpenServerBrowser"
        "OnlyAtMenu"        "1"
    }
    "Create_AtMenu"
    {
        "label"             "+"
        "Command"           "OpenCreateMultiplayerGameDialog"
        "OnlyAtMenu"        "1"
    }
    "Items_AtMenu"
    {
        "label"             "Items"
        "Command"           "engine open_charinfo"
        "OnlyAtMenu"        "1"
    }
    "Settings_AtMenu"
    {
        "label"             "Settings"
        "Command"           "OpenOptionsDialog"
        "OnlyAtMenu"        "1"
    }
    "Advanced_AtMenu"
    {
        "label"             "Adv. Settings"
        "Command"           "opentf2options"
        "OnlyAtMenu"        "1"
    }
    "HUDSettings_AtMenu"
    {
        "label"             "HUD Settings"
        "Command"           "engine alias jh_m_anim_go jh_m_anim_go_menu; alias jh_m_anim_end jh_m_anim_end_menu; jh_m_probe; cl_mainmenu_safemode 1; mat_queue_mode 0; gameui_preventescape"   // the preview blink may flip sv_cheats here (jh/menu/settings_menu.cfg)
        "OnlyAtMenu"        "1"
    }
    // ====================================================================================================================================================
    // IN GAME BUTTONS
    // ====================================================================================================================================================
    "TransparentBackground"
    {
        "label"             "."
        "Command"           "engine"
        "OnlyInGame"        "1"
    }
    "Disconnect"
    {
        "label"             "Disconnect"
        "Command"           "engine disconnect"
        "OnlyInGame"        "1"
    }
    "QuitGame"
    {
        "label"             "Quit"
        "Command"           "quit"
        "OnlyInGame"        "1"
    }
    "Vote"
    {
        "label"             "M"
        "Command"           "callvote"
        "tooltip"           "Call a Vote"
        "OnlyInGame"        "1"
    }
    "Mute"
    {
        "label"             "L"
        "Command"           "OpenMutePlayerDialog"
        "tooltip"           "Mute a Player"
        "OnlyInGame"        "1"
    }
    "Achievements"
    {
        "label"             "J"
        "Command"           "OpenAchievementsDialog"
        "tooltip"           "Achievements"
        "OnlyInGame"        "1"
    }
    // ====================================================================================================================================================
    // JUMP BUTTONS
    // ====================================================================================================================================================
    // Main menu hotbar (resource/ui/mainmenu_hotbar.res)
    "Hotbar"
    {
        "label"             ""
        "Command"           "engine"
        "tooltip"           ""
        "OnlyInGame"        "1"
    }
    "TempusHud_Click"
    {
        "label"             "'"
        "Command"           "engine sm_hud"
        "tooltip"           "Toggle Tempus HUD"
        "OnlyInGame"        "1"
    }
    "MapText_Click"
    {
        "label"             "E"
        "Command"           "engine jh_hudmessage_toggle; jh_reload_keepmenu"
        "tooltip"           "Show Map Text Pop-Ups"
        "OnlyInGame"        "1"	// TEMP: test the hotbar at the main menu
    }
    "Health_Click"
    {
        "label"             "g"
        "Command"           "engine jh_health_toggle; jh_reload_keepmenu"
        "tooltip"           "Show Health Value"
        "OnlyInGame"        "1"	// TEMP: test the hotbar at the main menu
    }
    "Inputs_Click"
    {
        "label"             "0"
        "Command"           "engine jh_skeys_toggle; jh_reload_keepmenu"
        "tooltip"           "Show Input Display"
        "OnlyInGame"        "1"	// TEMP: test the hotbar at the main menu
    }
    "Ammo_Click"
    {
        "label"             "#"
        "Command"           "engine jh_ammo_toggle; jh_reload_keepmenu"
        "tooltip"           "Show Ammo"
        "OnlyInGame"        "1"	// TEMP: test the hotbar at the main menu
    }
    "Luxels_Click"
    {
        "label"             "L"
        "Command"           "engine toggle mat_luxels"
        "tooltip"           "Enable Luxels"
        "OnlyInGame"        "1"	// TEMP: test the hotbar at the main menu
    }
    "Triggers_Click"
    {
        "label"             "@"
        "Command"           "engine jh_showtriggers"
        "tooltip"           "Toggle Show Triggers"
        "OnlyInGame"        "1"	// TEMP: test the hotbar at the main menu
    }
    "Clips_Click"
    {
        "label"             "B"
        "Command"           "engine toggle r_drawclipbrushes 0 2"
        "tooltip"           "Draw Clip Brushes"
        "OnlyInGame"        "1"	// TEMP: test the hotbar at the main menu
    }
    "Fullbright_Click"
    {
        "label"             "F"
        "Command"           "engine toggle mat_fullbright"
        "tooltip"           "Enable Full Bright"
        "OnlyInGame"        "1"	// TEMP: test the hotbar at the main menu
    }
    "Sprays_Click"
    {
        "label"             "E"
        "Command"           "engine r_cleardecals permanent"
        "tooltip"           "Clear Sprays"
        "OnlyInGame"        "1"	// TEMP: test the hotbar at the main menu
    }
    // Main menu hotbar: speedos and saves
    "Soldier_Click"
    {
        "label"             "N"
        "Command"           "engine jh_speedo_s_toggle; jh_reload_keepmenu"
        "tooltip"           "Show Soldier Speedos"
        "OnlyInGame"        "1"	// TEMP: test the hotbar at the main menu
    }
    "Demo_Click"
    {
        "label"             "R"
        "Command"           "engine jh_speedo_d_toggle; jh_reload_keepmenu"
        "tooltip"           "Show Demo Speedos"
        "OnlyInGame"        "1"	// TEMP: test the hotbar at the main menu
    }
    "Bars_Click"
    {
        "label"             "F"
        "Command"           "engine jh_bspeedos_toggle; jh_reload_keepmenu"
        "tooltip"           "Show Bar Speedos"
        "OnlyInGame"        "1"	// TEMP: test the hotbar at the main menu
    }
    "HudOff_Click"
    {
        "label"             "2"
        "Command"           "engine jh_speedos_off; jh_reload_keepmenu"
        "tooltip"           "Disable HUD Speedos"
        "OnlyInGame"        "1"	// TEMP: test the hotbar at the main menu
    }
    "HSpeedo_Click"
    {
        "label"             "H"
        "Command"           "engine toggle_tempus_hspeedo"
        "tooltip"           "Toggle Horizontal Speedo"
        "OnlyInGame"        "1"	// TEMP: test the hotbar at the main menu
    }
    "VSpeedo_Click"
    {
        "label"             "V"
        "Command"           "engine toggle_tempus_vspeedo"
        "tooltip"           "Toggle Vertical Speedo"
        "OnlyInGame"        "1"	// TEMP: test the hotbar at the main menu
    }
    "ASpeedo_Click"
    {
        "label"             "A"
        "Command"           "engine toggle_tempus_aspeedo"
        "tooltip"           "Toggle Absolute Speedo"
        "OnlyInGame"        "1"	// TEMP: test the hotbar at the main menu
    }
    "TempusOff_Click"
    {
        "label"             "2"
        "Command"           "engine sm_speedo off"
        "tooltip"           "Disable Tempus Speedos"
        "OnlyInGame"        "1"	// TEMP: test the hotbar at the main menu
    }
    "Save_Click"
    {
        "label"             "a"
        "Command"           "engine jh_saveloc"
        "tooltip"           "Save Current Location"
        "OnlyInGame"        "1"	// TEMP: test the hotbar at the main menu
    }
    "Tele_Click"
    {
        "label"             "e"
        "Command"           "engine jh_tele"
        "tooltip"           "Teleport to Saved Location"
        "OnlyInGame"        "1"	// TEMP: test the hotbar at the main menu
    }
    "SaveSlot_Click"
    {
        "label"             ""
        "Command"           "engine jh_hotbar_savemenu; jh_reload_keepmenu"
        "tooltip"           "Select Save Slot"
        "OnlyInGame"        "1"	// TEMP: test the hotbar at the main menu
    }
    "TeleSlot_Click"
    {
        "label"             ""
        "Command"           "engine jh_hotbar_telemenu; jh_reload_keepmenu"
        "tooltip"           "Select Teleport Slot"
        "OnlyInGame"        "1"	// TEMP: test the hotbar at the main menu
    }
    // Large saveloc bar (resource/ui/mainmenu_largesaves.res, HUD Settings > Jump > Hotbar > Use Large Saveloc Hotbar)
    "LargeSaves"
    {
        "label"             ""
        "Command"           "engine"
        "tooltip"           ""
        "OnlyInGame"        "1"
    }
    "LS0_Click"
    {
        "label"             "0"
        "Command"           "engine jh_save_0; jh_reload_keepmenu"
        "tooltip"           "Select Save 0"
        "OnlyInGame"        "1"
    }
    "LS1_Click"
    {
        "label"             "1"
        "Command"           "engine jh_save_1; jh_reload_keepmenu"
        "tooltip"           "Select Save 1"
        "OnlyInGame"        "1"
    }
    "LS2_Click"
    {
        "label"             "2"
        "Command"           "engine jh_save_2; jh_reload_keepmenu"
        "tooltip"           "Select Save 2"
        "OnlyInGame"        "1"
    }
    "LS3_Click"
    {
        "label"             "3"
        "Command"           "engine jh_save_3; jh_reload_keepmenu"
        "tooltip"           "Select Save 3"
        "OnlyInGame"        "1"
    }
    "LS4_Click"
    {
        "label"             "4"
        "Command"           "engine jh_save_4; jh_reload_keepmenu"
        "tooltip"           "Select Save 4"
        "OnlyInGame"        "1"
    }
    "LS5_Click"
    {
        "label"             "5"
        "Command"           "engine jh_save_5; jh_reload_keepmenu"
        "tooltip"           "Select Save 5"
        "OnlyInGame"        "1"
    }
    "LS6_Click"
    {
        "label"             "6"
        "Command"           "engine jh_save_6; jh_reload_keepmenu"
        "tooltip"           "Select Save 6"
        "OnlyInGame"        "1"
    }
    "LS7_Click"
    {
        "label"             "7"
        "Command"           "engine jh_save_7; jh_reload_keepmenu"
        "tooltip"           "Select Save 7"
        "OnlyInGame"        "1"
    }
    "LS8_Click"
    {
        "label"             "8"
        "Command"           "engine jh_save_8; jh_reload_keepmenu"
        "tooltip"           "Select Save 8"
        "OnlyInGame"        "1"
    }
    "LS9_Click"
    {
        "label"             "9"
        "Command"           "engine jh_save_9; jh_reload_keepmenu"
        "tooltip"           "Select Save 9"
        "OnlyInGame"        "1"
    }
    "LS10_Click"
    {
        "label"             "10"
        "Command"           "engine jh_save_10; jh_reload_keepmenu"
        "tooltip"           "Select Save 10"
        "OnlyInGame"        "1"
    }
    "LSave_Click"
    {
        "label"             "a"
        "Command"           "engine jh_saveloc"
        "tooltip"           "Save Current Location"
        "OnlyInGame"        "1"
    }
    "LT0_Click"
    {
        "label"             "0"
        "Command"           "engine jh_tele_0; jh_reload_keepmenu"
        "tooltip"           "Select Teleport 0"
        "OnlyInGame"        "1"
    }
    "LT1_Click"
    {
        "label"             "1"
        "Command"           "engine jh_tele_1; jh_reload_keepmenu"
        "tooltip"           "Select Teleport 1"
        "OnlyInGame"        "1"
    }
    "LT2_Click"
    {
        "label"             "2"
        "Command"           "engine jh_tele_2; jh_reload_keepmenu"
        "tooltip"           "Select Teleport 2"
        "OnlyInGame"        "1"
    }
    "LT3_Click"
    {
        "label"             "3"
        "Command"           "engine jh_tele_3; jh_reload_keepmenu"
        "tooltip"           "Select Teleport 3"
        "OnlyInGame"        "1"
    }
    "LT4_Click"
    {
        "label"             "4"
        "Command"           "engine jh_tele_4; jh_reload_keepmenu"
        "tooltip"           "Select Teleport 4"
        "OnlyInGame"        "1"
    }
    "LT5_Click"
    {
        "label"             "5"
        "Command"           "engine jh_tele_5; jh_reload_keepmenu"
        "tooltip"           "Select Teleport 5"
        "OnlyInGame"        "1"
    }
    "LT6_Click"
    {
        "label"             "6"
        "Command"           "engine jh_tele_6; jh_reload_keepmenu"
        "tooltip"           "Select Teleport 6"
        "OnlyInGame"        "1"
    }
    "LT7_Click"
    {
        "label"             "7"
        "Command"           "engine jh_tele_7; jh_reload_keepmenu"
        "tooltip"           "Select Teleport 7"
        "OnlyInGame"        "1"
    }
    "LT8_Click"
    {
        "label"             "8"
        "Command"           "engine jh_tele_8; jh_reload_keepmenu"
        "tooltip"           "Select Teleport 8"
        "OnlyInGame"        "1"
    }
    "LT9_Click"
    {
        "label"             "9"
        "Command"           "engine jh_tele_9; jh_reload_keepmenu"
        "tooltip"           "Select Teleport 9"
        "OnlyInGame"        "1"
    }
    "LT10_Click"
    {
        "label"             "10"
        "Command"           "engine jh_tele_10; jh_reload_keepmenu"
        "tooltip"           "Select Teleport 10"
        "OnlyInGame"        "1"
    }
    "LTele_Click"
    {
        "label"             "e"
        "Command"           "engine jh_tele"
        "tooltip"           "Teleport to Saved Location"
        "OnlyInGame"        "1"
    }
    // ====================================================================================================================================================
    // TOOLS BAR - from m0rehud 6.5 classic
    // ====================================================================================================================================================
    "Fix_Visual_Glitches"
    {
        "label"             "D"
        "command"           "engine stop; ds_record"
        "tooltip"           "Fix Visual Glitches"
        "OnlyInGame"        "1"
    }
    "HUD_Sound_Reload"
    {
        "label"             "%"
        "Command"           "engine hud_reloadscheme; snd_restart"
        "tooltip"           "Reload HUD and Sound"
        "OnlyInGame"        "1"
    }
}