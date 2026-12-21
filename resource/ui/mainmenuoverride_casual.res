// Casual Mode's main menu and matchmaking dashboard. #based (through jh_mmoverride_casual.txt) from mainmenuoverride.res and from scripts/hudlayout.res,
// nested under MainMenuOverride so hud_reloadscheme reapplies it (like mainmenu_hotbar.res). mainmenuoverride_jump.res puts these keys back in Jump Mode.
// - MenuWindow: only the keys that differ, in both of its layouts (Window_InGame, Window_AtMenu). mainmenu_window.res, the complete window, is #based after this file in both chains, so the rest merges in.
// - Hotbar, MMDashboard: every top-level key (from matchmakingdashboard_base.res for MMDashboard), since hudlayout's pass doesn't load the base
//   files and keys left out aren't kept, e.g. a missing Pin_To_Sibling unpins the panel.
"Resource/UI/mainmenuoverride_casual.res"
{
    "MainMenuOverride"
    {
        "MenuWindow"	// the pause menu window: the logo switches back to Jump Mode, and Vote shows (both 0 x 0 in Jump Mode)
        {
            "Window_InGame"
            {
                "Header"
                {
                    "CasualToggle_Jump"
                    {
                        "Wide"      "0"
                        "Tall"      "0"
                    }
                    "CasualToggle_Casual"
                    {
                        "Wide"      "24"
                        "Tall"      "24"
                    }
                }
                "Vote"
                {
                    "Wide"      "20"
                    "Tall"      "20"
                }
            }
            "Window_AtMenu"	// the main menu layout: its own copies of the logo (it has no tool row)
            {
                "Header"
                {
                    "CasualToggle_Jump_AtMenu"
                    {
                        "Wide"      "0"
                        "Tall"      "0"
                    }
                    "CasualToggle_Casual_AtMenu"
                    {
                        "Wide"      "24"
                        "Tall"      "24"
                    }
                }
            }
        }
        "Hotbar"
        {
            "Visible"           "0"
            "enabled"           "0"
            "xpos"              "99999"
            "ypos"              "99999"
            "wide"              "0"
            "tall"              "0"
        }
        "LargeSaves"	// the large saveloc bar: a gamemenu entry, so the game sets its Visible
        {
            "xpos"              "99999"
            "wide"              "0"
            "tall"              "0"
        }
        "MMDashboard"	// a child of MainMenuOverride, so it can be reached here (its own matchmakingdashboard.res isn't reread by hud_reloadscheme)
        {
            "Visible"                       "1"
            "Enabled"                       "1"
            "XPos"                          "0"
            "YPos"                          "0"
            "ZPos"                          "10001"
            "Wide"                          "f0"
            "Tall"                          "26"
            "KeyboardInputEnabled"          "0"
            "Collapsed_Height"              "0"
            "Expanded_Height"               "26"
            "Resize_Time"                   "0"
        }
    }
}
