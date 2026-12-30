// Casual Mode's main menu and matchmaking dashboard. #based (through jh_mmoverride_casual.txt) by mainmenuoverride.res and scripts/hudlayout.res.
// mainmenuoverride_jump.res puts these keys back in Jump Mode.
// - MenuWindow and the hotbar: only the keys that differ, as the complete files are #based after this one.
// - MMDashboard: every top-level key, since hudlayout's pass doesn't load matchmakingdashboard_base.res
// and a missing Pin_To_Sibling unpins the panel.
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
        "Hotbar"	// only the HUD speedo keys and the input display key, so 30 shorter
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
