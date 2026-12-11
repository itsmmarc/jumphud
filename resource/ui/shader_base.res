Shader.res
{
    CustomShaderOverlay
    {
        "ControlName"   "ImagePanel"
        "xpos"          "0"
        "ypos"          "0"
        "zpos"          "-50"    // above TransparentViewmodelMask (-100), which draws the unshaded scene see-through
        "wide"          "f0"
        "tall"          "480"
        "scaleimage"    "1"
        "image"         "logos/jh/shaders/kitsune"
        "visible"       "0"
        "enabled"       "1"
    }
    // the pause menu's overlay (scripts/layouts/hudlayout_customization.res), set by the same logged files
    MainMenuOverride
    {
        CustomShaderOverlay
        {
            SubButton
            {
                "image"         "logos/jh/shaders/kitsune"
                "visible"       "0"
            }
        }
    }
}