// Shadow Style: Offset, for the speedos and the map time. jh_shadow_style_offset #bases this into
// cfg/jumphud/jh_shadow_speedo_res.txt, above the default speedo_blur.res, so the sharp digit shadows sit 1 unit down and right
// again (the values in speedo/slot_*_base.res and resource/ui/currenttime.res).
"Resource/UI/speedo_offset.res"
{
    "speedos"
    {
        "slot_1_container"
        {
            "Shadows_Container"
            {
                "xpos"                          "1"
                "ypos"                          "1"
            }
        }
        "slot_2_container"
        {
            "Shadows_Container"
            {
                "xpos"                          "1"
                "ypos"                          "1"
            }
        }
        "slot_3_container"
        {
            "Shadows_Container"
            {
                "xpos"                          "1"
                "ypos"                          "1"
            }
        }
        "slot_4_container"
        {
            "Shadows_Container"
            {
                "xpos"                          "1"
                "ypos"                          "1"
            }
        }
    }
    "CurrentTime"
    {
        "Time"
        {
            "Shadows_Container"
            {
                "xpos"                          "1"
                "ypos"                          "1"
            }
        }
    }
}
