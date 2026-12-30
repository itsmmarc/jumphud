// Casual Mode's main menu and matchmaking dashboard. #based (through jh_mmoverride_casual.txt) from mainmenuoverride.res and from scripts/hudlayout.res,
// nested under MainMenuOverride so hud_reloadscheme reapplies it (like mainmenu_hotbar.res). mainmenuoverride_jump.res puts these keys back in Jump Mode.
// - MenuWindow: only the keys that differ, in both of its layouts (Window_InGame, Window_AtMenu). mainmenu_window.res, the complete window, is #based after this file in both chains, so the rest merges in.
// - Hotbar: only the keys that differ, like MenuWindow: mainmenu_hotbar.res, the complete hotbar, is also #based after this file. These win over the
//   large saveloc option's (largesaves_on.res), which is #based after this file too.
// - MMDashboard: every top-level key (from matchmakingdashboard_base.res), since hudlayout's pass doesn't load the base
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
        "Hotbar"	// only the HUD speedo keys and the input display key: one row, so 30 shorter, and ending 6 after the input display key (148 + 31 + 6 = 185). Its bottom stays put
        {
            "ypos"              "412"
            "wide"              "185"
            "tall"              "57"
            "Shade"
            {
                "wide"              "185"
                "tall"              "57"
            }
            "Rim"
            {
                "wide"              "185"
                "tall"              "57"
            }
            "Well"
            {
                "wide"              "179"
                "tall"              "51"
            }
            "Divider1"
            {
                "tall"              "45"
            }
            "Divider2"
            {
                "Visible"           "0"
                "Wide"              "0"
            }
            "UtilitiesHeading"
            {
                "wide"              "37"
            }
            "SavesHeading"
            {
                "Visible"           "0"
                "Wide"              "0"
            }
            "Utilities"	// only the input display key, moved to the first column
            {
                "wide"              "31"
                "tall"              "31"
                "GridRound"
                {
                    "wide"              "31"
                    "tall"              "31"
                }
                "GridEdgeR"
                {
                    "xpos"              "30"
                    "tall"              "31"
                }
                "GridEdgeB"
                {
                    "ypos"              "30"
                    "wide"              "31"
                }
                "Inputs"
                {
                    "xpos"              "0"
                }
                "MapText"
                {
                    "Visible"           "0"
                    "Wide"              "0"
                }
                "Health"
                {
                    "Visible"           "0"
                    "Wide"              "0"
                }
                "Ammo"
                {
                    "Visible"           "0"
                    "Wide"              "0"
                }
                "TempusHud"
                {
                    "Visible"           "0"
                    "Wide"              "0"
                }
                "Luxels"
                {
                    "Visible"           "0"
                    "Wide"              "0"
                }
                "Fullbright"
                {
                    "Visible"           "0"
                    "Wide"              "0"
                }
                "Clips"
                {
                    "Visible"           "0"
                    "Wide"              "0"
                }
                "Triggers"
                {
                    "Visible"           "0"
                    "Wide"              "0"
                }
                "Sprays"
                {
                    "Visible"           "0"
                    "Wide"              "0"
                }
            }
            "Saves"
            {
                "Visible"           "0"
                "Wide"              "0"
            }
            "Speedos"
            {
                "tall"              "31"
                "GridRound"
                {
                    "tall"              "31"
                }
                "GridEdgeR"
                {
                    "tall"              "31"
                }
                "GridEdgeB"
                {
                    "ypos"              "30"
                }
                "HSpeedo"
                {
                    "Visible"           "0"
                    "Wide"              "0"
                }
                "VSpeedo"
                {
                    "Visible"           "0"
                    "Wide"              "0"
                }
                "ASpeedo"
                {
                    "Visible"           "0"
                    "Wide"              "0"
                }
                "TempusOff"
                {
                    "Visible"           "0"
                    "Wide"              "0"
                }
            }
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
            "Tall"                          "29"
            "KeyboardInputEnabled"          "0"
            "Collapsed_Height"              "0"
            "Expanded_Height"               "29"
            "Resize_Time"                   "0"
        }
    }
}
