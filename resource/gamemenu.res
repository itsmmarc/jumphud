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
    // Main menu hotbar (resource/ui/mainmenu_hotbar.res)
    "Hotbar"
    {
        "label"             ""
        "Command"           "engine"
        "tooltip"           ""
        "OnlyInGame"        "0"     // TEMP: test the hotbar at the main menu
    }
    "TempusHud_Click"
    {
        "label"             "'"
        "Command"           "engine sm_hud; jh_reload_keepmenu"
        "tooltip"           "Toggle Tempus HUD"
        "OnlyInGame"        "0"     // TEMP: test the hotbar at the main menu
    }
    "MapText_Click"
    {
        "label"             "E"
        "Command"           "engine jh_hudmessage_toggle; jh_reload_keepmenu"
        "tooltip"           "Toggle Map Text Pop-Ups"
        "OnlyInGame"        "0"     // TEMP: test the hotbar at the main menu
    }
    "Health_Click"
    {
        "label"             "g"
        "Command"           "engine gameui_preventescape; toggle cl_hud_minmode; wait 10; gameui_allowescape"
        "tooltip"           "Toggle Health Value"
        "OnlyInGame"        "0"     // TEMP: test the hotbar at the main menu
    }
    "Inputs_Click"
    {
        "label"             "0"
        "Command"           "engine jh_skeys_toggle; jh_reload_keepmenu"
        "tooltip"           "Toggle Input Display"
        "OnlyInGame"        "0"     // TEMP: test the hotbar at the main menu
    }
    "MapTime_Click"
    {
        "label"             "-"
        "Command"           "engine jh_ctime_toggle; jh_reload_keepmenu"
        "tooltip"           "Toggle Server Map Time"
        "OnlyInGame"        "0"     // TEMP: test the hotbar at the main menu
    }
    "Luxels_Click"
    {
        "label"             "L"
        "Command"           "engine gameui_preventescape; toggle mat_luxels; jh_reload_keepmenu"
        "tooltip"           "Toggle Luxels"
        "OnlyInGame"        "0"     // TEMP: test the hotbar at the main menu
    }
    "Triggers_Click"
    {
        "label"             "@"
        "Command"           "engine jh_showtriggers; jh_reload_keepmenu"
        "tooltip"           "Toggle Show Triggers"
        "OnlyInGame"        "0"     // TEMP: test the hotbar at the main menu
    }
    "Clips_Click"
    {
        "label"             "B"
        "Command"           "engine gameui_preventescape; toggle r_drawclipbrushes 0 2; jh_reload_keepmenu"
        "tooltip"           "Toggle Clip Brushes"
        "OnlyInGame"        "0"     // TEMP: test the hotbar at the main menu
    }
    "Fullbright_Click"
    {
        "label"             "F"
        "Command"           "engine gameui_preventescape; toggle mat_fullbright; jh_reload_keepmenu"
        "tooltip"           "Toggle Full Bright"
        "OnlyInGame"        "0"     // TEMP: test the hotbar at the main menu
    }
    "Sprays_Click"
    {
        "label"             "E"
        "Command"           "engine r_cleardecals permanent; jh_reload_keepmenu"
        "tooltip"           "Clear Sprays"
        "OnlyInGame"        "0"     // TEMP: test the hotbar at the main menu
    }
    // Main menu hotbar: speedos and saves
    "Soldier_Click"
    {
        "label"             "N"
        "Command"           "engine jh_speedo_s_toggle; jh_reload_keepmenu"
        "tooltip"           "Toggle Soldier Speedos"
        "OnlyInGame"        "0"     // TEMP: test the hotbar at the main menu
    }
    "Demo_Click"
    {
        "label"             "R"
        "Command"           "engine jh_speedo_d_toggle; jh_reload_keepmenu"
        "tooltip"           "Toggle Demo Speedos"
        "OnlyInGame"        "0"     // TEMP: test the hotbar at the main menu
    }
    "Bars_Click"
    {
        "label"             "F"
        "Command"           "engine jh_bspeedos_toggle; jh_reload_keepmenu"
        "tooltip"           "Toggle Bar Speedos"
        "OnlyInGame"        "0"     // TEMP: test the hotbar at the main menu
    }
    "HudOff_Click"
    {
        "label"             "2"
        "Command"           "engine jh_speedos_off; jh_reload_keepmenu"
        "tooltip"           "Disable HUD Speedos"
        "OnlyInGame"        "0"     // TEMP: test the hotbar at the main menu
    }
    "HSpeedo_Click"
    {
        "label"             "H"
        "Command"           "engine toggle_tempus_hspeedo"
        "tooltip"           "Toggle Horizontal Speedo"
        "OnlyInGame"        "0"     // TEMP: test the hotbar at the main menu
    }
    "VSpeedo_Click"
    {
        "label"             "V"
        "Command"           "engine toggle_tempus_vspeedo"
        "tooltip"           "Toggle Vertical Speedo"
        "OnlyInGame"        "0"     // TEMP: test the hotbar at the main menu
    }
    "ASpeedo_Click"
    {
        "label"             "A"
        "Command"           "engine toggle_tempus_aspeedo"
        "tooltip"           "Toggle Absolute Speedo"
        "OnlyInGame"        "0"     // TEMP: test the hotbar at the main menu
    }
    "TempusOff_Click"
    {
        "label"             "2"
        "Command"           "engine sm_speedo off"
        "tooltip"           "Disable Tempus Speedos"
        "OnlyInGame"        "0"     // TEMP: test the hotbar at the main menu
    }
    "Save_Click"
    {
        "label"             "a"
        "Command"           "engine jh_saveloc"
        "tooltip"           "Save Current Location"
        "OnlyInGame"        "0"     // TEMP: test the hotbar at the main menu
    }
    "Tele_Click"
    {
        "label"             "e"
        "Command"           "engine jh_tele"
        "tooltip"           "Teleport to Saved Location"
        "OnlyInGame"        "0"     // TEMP: test the hotbar at the main menu
    }
    "SaveSlot_Click"
    {
        "label"             ""
        "Command"           "engine jh_hotbar_savemenu; jh_reload_keepmenu"
        "tooltip"           "Select Save Slot"
        "OnlyInGame"        "0"     // TEMP: test the hotbar at the main menu
    }
    "TeleSlot_Click"
    {
        "label"             ""
        "Command"           "engine jh_hotbar_telemenu; jh_reload_keepmenu"
        "tooltip"           "Select Teleport Slot"
        "OnlyInGame"        "0"     // TEMP: test the hotbar at the main menu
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