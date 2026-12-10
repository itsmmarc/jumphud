"Scripts/Layouts/HudLayout_Customization.res"
{
    // ==================================================================================================================================================
    // HUD CUSTOMIZATION
    // ==================================================================================================================================================
    "MainMenuOverride"
    {
        "ControlName"           "CHudMainMenuOverride"
        "Enabled"               "1"
        "CustomShaderOverlay"
        {
            "ControlName"                   "EditablePanel"
            "FieldName"                     "CustomShaderOverlay"
            "xpos"                          "0"
            "ypos"                          "0"
            "zpos"                          "-10000"
            "wide"                          "f0"
            "tall"                          "480"
            "proportionaltoparent"          "1"
            "Visible"                       "1"
            "MouseInputEnabled"             "0"
            "SubButton"
            {
                "FieldName"             "SubButton"
                "ControlName"           "ImagePanel"
                "xpos"                  "0"
                "ypos"                  "0"
                "zpos"                  "-10000"
                "wide"                  "f0"
                "tall"                  "480"
                "scaleimage"            "1"
                // image and visible come from resource/ui/shader.res (the active shader), #based after this file
                "enabled"               "1"
            }
        }
        "SafeMode"
        {
            // 2 = leave visibility unchanged on hud_reloadscheme, cl_mainmenu_safemode controls it
            // without this key it defaults to 1 and every reload opens the HUD settings menu, 0 would close the menu on every reload
            "Visible"           "2"
        }
    }
}