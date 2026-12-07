// Casual Mode's main menu buttons and matchmaking dashboard. #based (through jh_mmoverride_casual.txt) from mainmenuoverride.res and from scripts/hudlayout.res,
// nested under MainMenuOverride so hud_reloadscheme reapplies it (like mainmenu_hotbar.res). mainmenuoverride_jump.res puts these keys back in Jump Mode.
// Each panel has all its top-level keys (from mainmenuoverride_base.res / matchmakingdashboard_base.res): hudlayout's pass doesn't load the base files,
// and keys left out aren't kept, e.g. a missing Pin_To_Sibling unpins the panel.
"Resource/UI/mainmenuoverride_casual.res"
{
    "MainMenuOverride"
    {
        "CasualToggle_Jump"
        {
            "XPos"                          "0"
            "YPos"                          "5+1"
            "ZPos"                          "10"
            "Wide"                          "0"
            "Tall"                          "0"
            "Pin_To_Sibling"                "Version"
            "pin_corner_to_sibling"         "PIN_TOPRIGHT"
            "pin_to_sibling_corner"         "PIN_TOPLEFT"
        }
        "CasualToggle_Casual"
        {
            "XPos"                          "0"
            "YPos"                          "5+1"
            "ZPos"                          "10"
            "Wide"                          "25"
            "Tall"                          "25"
            "Pin_To_Sibling"                "Version"
            "pin_corner_to_sibling"         "PIN_TOPRIGHT"
            "pin_to_sibling_corner"         "PIN_TOPLEFT"
            "SubButton"	// starts 0x0 with its parent; its f0 size is only worked out when settings are applied, so reapply it at the new size
            {
                "XPos"                              "0"
                "YPos"                              "0"
                "Wide"                              "f0"
                "Tall"                              "f0"
                "Visible"                           "1"
                "Enabled"                           "1"
                "ProportionalToParent"              "1"
                "Use_Proportional_Insets"           "1"
                "TextInsetX"                        "0"
                "Font"                              "Symbols28"
                "TextAlignment"                     "center"
                "Sound_Depressed"                   "UI/buttonclick.wav"
                "PaintBackground"                   "0"
                "PaintBorder"                       "0"
                "DefaultFGColor_Override"           "White"
                "ArmedFGColor_Override"             "Menu_Accent"
                "DepressedFGColor_Override"         "Menu_Accent"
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
        "Vote"
        {
            "XPos"                  "10"
            "YPos"                  "1"
            "ZPos"                  "15"
            "Wide"                  "20"
            "Tall"                  "17"
            "Visible"               "1"
            "Pin_To_Sibling"        "MainMenuAnchor"
            "SubButton"	// same as CasualToggle_Casual's
            {
                "XPos"                              "0"
                "YPos"                              "0"
                "Wide"                              "f0"
                "Tall"                              "f0"
                "Visible"                           "1"
                "Enabled"                           "1"
                "ProportionalToParent"              "1"
                "Use_Proportional_Insets"           "1"
                "TextInsetX"                        "0"
                "Font"                              "Symbols18"
                "TextAlignment"                     "center"
                "Sound_Depressed"                   "UI/buttonclick.wav"
                "PaintBackground"                   "0"
                "PaintBorder"                       "0"
                "DefaultFGColor_Override"           "White"
                "ArmedFGColor_Override"             "Menu_Accent"
                "DepressedFGColor_Override"         "Menu_Accent"
            }
        }
        "Mute"
        {
            "XPos"                          "2"
            "YPos"                          "0"
            "ZPos"                          "15"
            "Wide"                          "20"
            "Tall"                          "17"
            "Visible"                       "1"
            "Pin_To_Sibling"                "Vote"
            "Pin_Corner_To_Sibling"         "PIN_TOPLEFT"
            "Pin_To_Sibling_Corner"         "PIN_TOPRIGHT"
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