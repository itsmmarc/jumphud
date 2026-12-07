// Jump Mode's values for the panels mainmenuoverride_casual.res changes, with all their top-level keys
// (copied from mainmenuoverride_base.res and matchmakingdashboard_base.res; keep them in step).
// #based from scripts/hudlayout.res after jh_mmoverride_casual.txt, so switching back to Jump Mode with hud_reloadscheme undoes Casual Mode.
"Resource/UI/mainmenuoverride_jump.res"
{
    "MainMenuOverride"
    {
        "CasualToggle_Jump"
        {
            "XPos"                          "0"
            "YPos"                          "5+1"
            "ZPos"                          "10"
            "Wide"                          "25"
            "Tall"                          "25"
            "Pin_To_Sibling"                "Version"
            "pin_corner_to_sibling"         "PIN_TOPRIGHT"
            "pin_to_sibling_corner"         "PIN_TOPLEFT"
        }
        "CasualToggle_Casual"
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
        "Vote"
        {
            "XPos"                  "10"
            "YPos"                  "1"
            "ZPos"                  "15"
            "Wide"                  "0"
            "Tall"                  "0"
            "Visible"               "0"
            "Pin_To_Sibling"        "MainMenuAnchor"
        }
        "Mute"
        {
            "XPos"                  "2"
            "YPos"                  "0"
            "ZPos"                  "15"
            "Wide"                  "20"
            "Tall"                  "17"
            "Visible"               "1"
            "Pin_To_Sibling"                "MainMenuAnchor"
            "Pin_Corner_To_Sibling"         "PIN_TOPLEFT"     // base sets no corners, which defaults to these
            "Pin_To_Sibling_Corner"         "PIN_TOPLEFT"
        }
        "MMDashboard"
        {
            "Visible"                       "0"
            "Enabled"                       "0"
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
