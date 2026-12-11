"Shader.res"
{
    "CustomShaderOverlay"
    {
        "ControlName"           "ImagePanel"
        "xpos"                  "0"
        "ypos"                  "0"
        "zpos"                  "-50"    // above TransparentViewmodelMask (-100)
        "wide"                  "f0"
        "tall"                  "480"
        "scaleimage"            "1"
        "image"                 "logos/jh/shaders/flipy"
        "visible"               "1"
        "enabled"               "1"
    }
    // the pause menu's overlay too
    "MainMenuOverride"
    {
        "CustomShaderOverlay"
        {
            "SubButton"
            {
                "image"                 "logos/jh/shaders/flipy"
                "visible"               "1"
            }
        }
    }
}
