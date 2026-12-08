// Shadow Style: Blur, for the speedos and the map time. jh_shadow_style_blur #bases this into cfg/jumphud/jh_shadow_speedo_res.txt,
// which speedo/speedo_sol.res, speedo/speedo_demo.res and scripts/hudlayout.res (for currenttime.res) #base above their panels.
// The blurred digit textures already hold the shadow's 1-unit offset (tools/speedo_shadow_blur.py), so their shadow panels sit
// at 0 0: the texture's edges are then the slot's, which clips them, and the blur isn't cut short inside it.
"Resource/UI/speedo_blur.res"
{
    "speedos"
    {
        "slot_1_container"
        {
            "Shadows_Container"
            {
                "xpos"                          "0"
                "ypos"                          "0"
            }
        }
        "slot_2_container"
        {
            "Shadows_Container"
            {
                "xpos"                          "0"
                "ypos"                          "0"
            }
        }
        "slot_3_container"
        {
            "Shadows_Container"
            {
                "xpos"                          "0"
                "ypos"                          "0"
            }
        }
        "slot_4_container"
        {
            "Shadows_Container"
            {
                "xpos"                          "0"
                "ypos"                          "0"
            }
        }
    }
    "CurrentTime"
    {
        "Time"
        {
            "Shadows_Container"
            {
                "xpos"                          "0"
                "ypos"                          "0"
            }
        }
    }
}
