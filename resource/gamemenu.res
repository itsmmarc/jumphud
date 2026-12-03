"Resource/GameMenu.res"
{
    "CustomShaderOverlay"
    {
        "label"             "."
        "Command"           "engine"
        "OnlyInGame"        "1"
    }
    // ====================================================================================================================================================
    // MAIN MENU BUTTONS
    // ====================================================================================================================================================
    "Version"
    {
        "label"             "JUMPHUD v2.6.4"
        "Command"           "engine showconsole; jh_version"
        "OnlyAtMenu"        "1"
    }
    "CasualToggle_Jump"
    {
        "label"             " "
        "Command"           "engine jh_mode_casual; fullhudreload;"
        "tooltip"           "Enable Casual Mode"
    }
    "CasualToggle_Casual"
    {
        "label"             "0"
        "Command"           "engine jh_mode_jump; fullhudreload;"
        "tooltip"           "Enable Jump Mode"
    }
    "Servers"
    {
        "label"             "Servers"
        "Command"           "OpenServerBrowser"
    }
    "Create"
    {
        "label"             "+"
        "Command"           "OpenCreateMultiplayerGameDialog"
    }
    "Items"
    {
        "label"             "Items"
        "Command"           "engine open_charinfo"
    }
    "Store"
    {
        "label"             "Store"
        "Command"           "engine open_store"
    }
    "Settings"
    {
        "label"             "Settings"
        "Command"           "OpenOptionsDialog"
    }
    "Advanced"
    {
        "label"             "Adv. Settings"
        "Command"           "opentf2options"
    }
    "HUDSettings"
    {
        "label"             "HUD Settings"
        "Command"           "engine cl_mainmenu_safemode 1; mat_queue_mode 0; gameui_preventescape"
    }
    "Workshop"
    {
        "label"             "Workshop"
        "Command"           "engine OpenSteamWorkshopDialog"
    }
    "DemoUI"
    {
        "label"             "DemoUI"
        "Command"           "engine demoui"
    }
    "Contracker"
    {
        "label"             "Contracker"
        "Command"           "questlog"
    }
    "Quit"
    {
        "label"             "Quit"
        "Command"           "quit"
        "OnlyAtMenu"        "1"
    }
    "Friends"
    {
        "label"             "k"
        "Command"           "motd_show"
        "tooltip"           "Friends List"
    }
    "Quickplay"
    {
        "label"             "n"
        "Command"           "engine replay_reloadbrowser"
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
    // Saveloc
    "SavelocContainer"
    {
        "label"             ""
        "Command"           "engine"
        "tooltip"           ""
        "OnlyInGame"        "1"
    }
    "TransparentBG_Saveloc"
    {
        "label"             ""
        "Command"           "engine"
        "tooltip"           ""
        "OnlyInGame"        "1"
    }
    "TitleLabel_Saveloc"
    {
        "label"             ""
        "Command"           "engine"
        "tooltip"           ""
        "OnlyInGame"        "1"
    }
    "DropDownIcon_Saveloc"
    {
        "label"             "u"
        "Command"           "engine"
        "tooltip"           ""
        "OnlyInGame"        "1"
    }
    "SaveLocation"
    {
        "label"             "a"
        "Command"           "engine jh_saveloc"
        "tooltip"           "Save Current Location"
        "OnlyInGame"        "1"
    }
    "LoadLocation"
    {
        "label"             "e"
        "Command"           "engine jh_tele"
        "tooltip"           "Teleport to Saved Location"
        "OnlyInGame"        "1"
    }
    "Save_0"
    {
        "label"             "0"
        "Command"           "engine jh_Save_0; jh_reload_keepmenu"
        "tooltip"           "Select Save 0"
        "OnlyInGame"        "1"
    }
    "Save_1"
    {
        "label"             "1"
        "Command"           "engine jh_Save_1; jh_reload_keepmenu"
        "tooltip"           "Select Save 1"
        "OnlyInGame"        "1"
    }
    "Save_2"
    {
        "label"             "2"
        "Command"           "engine jh_Save_2; jh_reload_keepmenu"
        "tooltip"           "Select Save 2"
        "OnlyInGame"        "1"
    }
    "Save_3"
    {
        "label"             "3"
        "Command"           "engine jh_Save_3; jh_reload_keepmenu"
        "tooltip"           "Select Save 3"
        "OnlyInGame"        "1"
    }
    "Save_4"
    {
        "label"             "4"
        "Command"           "engine jh_Save_4; jh_reload_keepmenu"
        "tooltip"           "Select Save 4"
        "OnlyInGame"        "1"
    }
    "Save_5"
    {
        "label"             "5"
        "Command"           "engine jh_Save_5; jh_reload_keepmenu"
        "tooltip"           "Select Save 5"
        "OnlyInGame"        "1"
    }
    "Save_6"
    {
        "label"             "6"
        "Command"           "engine jh_Save_6; jh_reload_keepmenu"
        "tooltip"           "Select Save 6"
        "OnlyInGame"        "1"
    }
    "Save_7"
    {
        "label"             "7"
        "Command"           "engine jh_Save_7; jh_reload_keepmenu"
        "tooltip"           "Select Save 7"
        "OnlyInGame"        "1"
    }
    "Save_8"
    {
        "label"             "8"
        "Command"           "engine jh_Save_8; jh_reload_keepmenu"
        "tooltip"           "Select Save 8"
        "OnlyInGame"        "1"
    }
    "Save_9"
    {
        "label"             "9"
        "Command"           "engine jh_Save_9; jh_reload_keepmenu"
        "tooltip"           "Select Save 9"
        "OnlyInGame"        "1"
    }
    "Save_10"
    {
        "label"             "10"
        "Command"           "engine jh_Save_10; jh_reload_keepmenu"
        "tooltip"           "Select Save 10"
        "OnlyInGame"        "1"
    }
    "Load_0"
    {
        "label"             "0"
        "Command"           "engine jh_Tele_0; jh_reload_keepmenu"
        "tooltip"           "Select Tele 0"
        "OnlyInGame"        "1"
    }
    "Load_1"
    {
        "label"             "1"
        "Command"           "engine jh_Tele_1; jh_reload_keepmenu"
        "tooltip"           "Select Tele 1"
        "OnlyInGame"        "1"
    }
    "Load_2"
    {
        "label"             "2"
        "Command"           "engine jh_Tele_2; jh_reload_keepmenu"
        "tooltip"           "Select Tele 2"
        "OnlyInGame"        "1"
    }
    "Load_3"
    {
        "label"             "3"
        "Command"           "engine jh_Tele_3; jh_reload_keepmenu"
        "tooltip"           "Select Tele 3"
        "OnlyInGame"        "1"
    }
    "Load_4"
    {
        "label"             "4"
        "Command"           "engine jh_Tele_4; jh_reload_keepmenu"
        "tooltip"           "Select Tele 4"
        "OnlyInGame"        "1"
    }
    "Load_5"
    {
        "label"             "5"
        "Command"           "engine jh_Tele_5; jh_reload_keepmenu"
        "tooltip"           "Select Tele 5"
        "OnlyInGame"        "1"
    }
    "Load_6"
    {
        "label"             "6"
        "Command"           "engine jh_Tele_6; jh_reload_keepmenu"
        "tooltip"           "Select Tele 6"
        "OnlyInGame"        "1"
    }
    "Load_7"
    {
        "label"             "7"
        "Command"           "engine jh_Tele_7; jh_reload_keepmenu"
        "tooltip"           "Select Tele 7"
        "OnlyInGame"        "1"
    }
    "Load_8"
    {
        "label"             "8"
        "Command"           "engine jh_Tele_8; jh_reload_keepmenu"
        "tooltip"           "Select Tele 8"
        "OnlyInGame"        "1"
    }
    "Load_9"
    {
        "label"             "9"
        "Command"           "engine jh_Tele_9; jh_reload_keepmenu"
        "tooltip"           "Select Tele 9"
        "OnlyInGame"        "1"
    }
    "Load_10"
    {
        "label"             "10"
        "Command"           "engine jh_Tele_10; jh_reload_keepmenu"
        "tooltip"           "Select Tele 10"
        "OnlyInGame"        "1"
    }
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
        "Command"           "engine sm_hud; jh_reload_keepmenu"
        "tooltip"           "Toggle Tempus HUD"
        "OnlyInGame"        "1"
    }
    "MapText_Click"
    {
        "label"             "E"
        "Command"           "engine jh_hudmessage_toggle; jh_reload_keepmenu"
        "tooltip"           "Toggle Map Text Pop-Ups"
        "OnlyInGame"        "1"
    }
    "Health_Click"
    {
        "label"             "g"
        "Command"           "engine gameui_preventescape; toggle cl_hud_minmode; wait 10; gameui_allowescape"
        "tooltip"           "Toggle Health Value"
        "OnlyInGame"        "1"
    }
    "Inputs_Click"
    {
        "label"             "0"
        "Command"           "engine jh_skeys_toggle; jh_reload_keepmenu"
        "tooltip"           "Toggle Input Display"
        "OnlyInGame"        "1"
    }
    "MapTime_Click"
    {
        "label"             "-"
        "Command"           "engine jh_ctime_toggle; jh_reload_keepmenu"
        "tooltip"           "Toggle Server Map Time"
        "OnlyInGame"        "1"
    }
    "Luxels_Click"
    {
        "label"             "L"
        "Command"           "engine gameui_preventescape; toggle mat_luxels; jh_reload_keepmenu"
        "tooltip"           "Toggle Luxels"
        "OnlyInGame"        "1"
    }
    "Triggers_Click"
    {
        "label"             "@"
        "Command"           "engine jh_showtriggers; jh_reload_keepmenu"
        "tooltip"           "Toggle Show Triggers"
        "OnlyInGame"        "1"
    }
    "Clips_Click"
    {
        "label"             "B"
        "Command"           "engine gameui_preventescape; toggle r_drawclipbrushes 0 2; jh_reload_keepmenu"
        "tooltip"           "Toggle Clip Brushes"
        "OnlyInGame"        "1"
    }
    "Fullbright_Click"
    {
        "label"             "F"
        "Command"           "engine gameui_preventescape; toggle mat_fullbright; jh_reload_keepmenu"
        "tooltip"           "Toggle Full Bright"
        "OnlyInGame"        "1"
    }
    "Sprays_Click"
    {
        "label"             "E"
        "Command"           "engine r_cleardecals permanent; jh_reload_keepmenu"
        "tooltip"           "Clear Sprays"
        "OnlyInGame"        "1"
    }
    // Main menu hotbar: speedos and saves
    "Soldier_Click"
    {
        "label"             "N"
        "Command"           "engine jh_speedo_s_toggle; jh_reload_keepmenu"
        "tooltip"           "Toggle Soldier Speedos"
        "OnlyInGame"        "1"
    }
    "Demo_Click"
    {
        "label"             "R"
        "Command"           "engine jh_speedo_d_toggle; jh_reload_keepmenu"
        "tooltip"           "Toggle Demo Speedos"
        "OnlyInGame"        "1"
    }
    "Bars_Click"
    {
        "label"             "F"
        "Command"           "engine jh_bspeedos_toggle; jh_reload_keepmenu"
        "tooltip"           "Toggle Bar Speedos"
        "OnlyInGame"        "1"
    }
    "HudOff_Click"
    {
        "label"             "2"
        "Command"           "engine jh_speedos_off; jh_reload_keepmenu"
        "tooltip"           "Disable HUD Speedos"
        "OnlyInGame"        "1"
    }
    "HSpeedo_Click"
    {
        "label"             "H"
        "Command"           "engine toggle_tempus_hspeedo"
        "tooltip"           "Toggle Horizontal Speedo"
        "OnlyInGame"        "1"
    }
    "VSpeedo_Click"
    {
        "label"             "V"
        "Command"           "engine toggle_tempus_vspeedo"
        "tooltip"           "Toggle Vertical Speedo"
        "OnlyInGame"        "1"
    }
    "ASpeedo_Click"
    {
        "label"             "A"
        "Command"           "engine toggle_tempus_aspeedo"
        "tooltip"           "Toggle Absolute Speedo"
        "OnlyInGame"        "1"
    }
    "TempusOff_Click"
    {
        "label"             "2"
        "Command"           "engine sm_speedo off"
        "tooltip"           "Disable Tempus Speedos"
        "OnlyInGame"        "1"
    }
    "Save_Click"
    {
        "label"             "a"
        "Command"           "engine jh_saveloc"
        "tooltip"           "Save Current Location"
        "OnlyInGame"        "1"
    }
    "Tele_Click"
    {
        "label"             "e"
        "Command"           "engine jh_tele"
        "tooltip"           "Teleport to Saved Location"
        "OnlyInGame"        "1"
    }
    "SaveSlot_Click"
    {
        "label"             ""
        "Command"           "engine jh_hotbar_savemenu; jh_reload_keepmenu"
        "tooltip"           "Select Save Slot"
        "OnlyInGame"        "1"
    }
    "TeleSlot_Click"
    {
        "label"             ""
        "Command"           "engine jh_hotbar_telemenu; jh_reload_keepmenu"
        "tooltip"           "Select Teleport Slot"
        "OnlyInGame"        "1"
    }
    // Speedos
    "SpeedoContainer"
    {
        "label"             ""
        "Command"           "engine"
        "tooltip"           ""
        "OnlyInGame"        "1"
    }
    "TransparentBG_Speedos"
    {
        "label"             ""
        "Command"           "engine"
        "tooltip"           ""
        "OnlyInGame"        "1"
    }
    "TitleLabel_Speedos"
    {
        "label"             ""
        "Command"           "engine"
        "tooltip"           ""
        "OnlyInGame"        "1"
    }
    "DropDownIcon_Speedos"
    {
        "label"             "u"
        "Command"           "engine"
        "tooltip"           ""
        "OnlyInGame"        "1"
    }
    "SoldierSpeedo"
    {
        "label"             "N"
        "Command"           "engine jh_speedo_s_toggle; hud_reloadscheme"
        "tooltip"           "Toggle Soldier Speedos"
        "OnlyInGame"        "1"
    }
    "DemoSpeedo"
    {
        "label"             "R"
        "Command"           "engine jh_speedo_d_toggle; hud_reloadscheme"
        "tooltip"           "Toggle Demo Speedos"
        "OnlyInGame"        "1"
    }
    "BarSpeedos"
    {
        "label"             "F"
        "Command"           "engine jh_bspeedos_toggle; hud_reloadscheme"
        "tooltip"           "Toggle Bar Speedos"
        "OnlyInGame"        "1"
    }
    "SpeedosOff"
    {
        "label"             "2"
        "Command"           "engine jh_speedos_off; hud_reloadscheme"
        "tooltip"           "Disable HUD Speedos"
        "OnlyInGame"        "1"
    }
    // tempus speedos
    "HSpeedo"
    {
        "label"             "H"
        "Command"           "engine toggle_tempus_hspeedo"
        "tooltip"           "Toggle Horizontal Speedo"
        "OnlyInGame"        "1"
    }
    "VSpeedo"
    {
        "label"             "V"
        "Command"           "engine toggle_tempus_vspeedo"
        "tooltip"           "Toggle Vertical Speedo"
        "OnlyInGame"        "1"
    }
    "ASpeedo"
    {
        "label"             "A"
        "Command"           "engine toggle_tempus_aspeedo"
        "tooltip"           "Toggle Absolute Speedo"
        "OnlyInGame"        "1"
    }
    "TempusSpeedosOff"
    {
        "label"             "2"
        "Command"           "engine sm_speedo off"
        "tooltip"           "Disable Tempus Speedos"
        "OnlyInGame"        "1"
    }
    // Utilities
    "UtilityContainer"
    {
        "label"             ""
        "Command"           "engine"
        "tooltip"           ""
        "OnlyInGame"        "1"
    }
    "TransparentBG_Util"
    {
        "label"             ""
        "Command"           "engine"
        "tooltip"           ""
        "OnlyInGame"        "1"
    }
    "TitleLabel_Util"
    {
        "label"             ""
        "Command"           "engine"
        "tooltip"           ""
        "OnlyInGame"        "1"
    }
    "DropDownIcon_Util"
    {
        "label"             "u"
        "Command"           "engine"
        "tooltip"           ""
        "OnlyInGame"        "1"
    }
    "ToggleMinmode"
    {
        "label"             "g"
        "Command"           "engine toggle cl_hud_minmode"
        "tooltip"           "Toggle Health Value"
        "OnlyInGame"        "1"
    }
    "ShowKeys"
    {
        "label"             "0"
        "Command"           "engine jh_skeys_toggle; hud_reloadscheme"
        "tooltip"           "Toggle Input Display"
        "OnlyInGame"        "1"
    }
    "CurrentTime"
    {
        "label"             "-"
        "Command"           "engine jh_ctime_toggle; hud_reloadscheme"
        "tooltip"           "Toggle Server Map Time"
        "OnlyInGame"        "1"
    }
    "Toggle_HUDMessage"
    {
        "label"             "E"
        "Command"           "engine jh_hudmessage_toggle; hud_reloadscheme"
        "tooltip"           "Toggle Map Text Pop-Ups"
        "OnlyInGame"        "1"
    }
    "Luxels"
    {
        "label"             "L"
        "Command"           "engine toggle mat_luxels"
        "tooltip"           "Toggle Luxels"
        "OnlyInGame"        "1"
    }
    "ShowTriggers"
    {
        "label"             "@"
        "Command"           "engine jh_showtriggers"
        "tooltip"           "Toggle Show Triggers"
        "OnlyInGame"        "1"
    }
    "DrawClipBrushes"
    {
        "label"             "B"
        "Command"           "engine toggle r_drawclipbrushes 0 2"
        "tooltip"           "Toggle Clip Brushes"
        "OnlyInGame"        "1"
    }
    "FullBright"
    {
        "label"             "F"
        "Command"           "engine toggle mat_fullbright"
        "tooltip"           "Toggle Full Bright"
        "OnlyInGame"        "1"
    }
    "Clear_Sprays"
    {
        "label"             "E"
        "command"           "engine r_cleardecals permanent"
        "tooltip"           "Clear Sprays"
        "OnlyInGame"        "1"
    }
    "TempusHud"
    {
        "label"             "'"
        "Command"           "engine sm_hud"
        "tooltip"           "Toggle Tempus HUD"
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
    // ====================================================================================================================================================
    // MENU BG
    // ====================================================================================================================================================
    "Custom_Background"
    {
        "label"             ""
        "Command"           "engine"
        "OnlyAtMenu"        "1"
    }
}