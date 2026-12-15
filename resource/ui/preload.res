// Preloads the HUD's own VMTs that sit outside materials/vgui/logos/ and vgui/replay/thumbnails/. On sv_pure servers
// (Valve casual) such a VMT only works if it was loaded before joining; loaded for the first time on the server, it
// draws as the missing texture (tested 2026-12-14 with a grid of test materials). A panel that exists from startup
// (hudlayout) counts as loaded, so this lists what can first load later: options that swap speedos and bars in
// (every variant), and panels that don't load their images before joining (the scoreboard's map time).
// Also the HUD Settings menu's spray thumbnails whose textures are the HUD's own VTFs in materials/ (concrete, golly,
// GooseGang): the menu needs them preloaded (user-tested). Concrete's FB and WH thumbnails share its texture.
// Not here: other VMTs in exempt folders (they always load). Stock icons the HUD overrides are in
// ../dev/texture_preload.res.
"Resource/UI/MainMenuOverride.res"
{
    "JumpHUDPreloadPanel"
    {
        "ControlName"           "EditablePanel"
        "fieldName"             "JumpHUDPreloadPanel"
        "xpos"                  "0"
        "ypos"                  "0"
        "zpos"                  "0"
        "wide"                  "0"
        "tall"                  "0"
        "visible"               "1"
        "enabled"               "1"
        "Hspeedo_Sol"
        {
            "ControlName"           "EditablePanel"
            "fieldName"             "Hspeedo_Sol"
            "xpos"                  "0"
            "ypos"                  "0"
            "zpos"                  "0"
            "wide"                  "0"
            "tall"                  "0"
            "visible"               "1"
            "enabled"               "1"
            "d_l"
            {
                "ControlName"           "ImagePanel"
                "fieldName"             "d_l"
                "xpos"                  "9999"
                "visible"               "1"
                "enabled"               "1"
                "image"                 "../speedo/h_sol/d_l"
            }
            "d_r"
            {
                "ControlName"           "ImagePanel"
                "fieldName"             "d_r"
                "xpos"                  "9999"
                "visible"               "1"
                "enabled"               "1"
                "image"                 "../speedo/h_sol/d_r"
            }
            "s_l"     // the shadows' materials (Shadows_Container), blurred with the Blur shadow style
            {
                "ControlName"           "ImagePanel"
                "fieldName"             "s_l"
                "xpos"                  "9999"
                "visible"               "1"
                "enabled"               "1"
                "image"                 "../speedo/h_sol/s_l"
            }
            "s_r"
            {
                "ControlName"           "ImagePanel"
                "fieldName"             "s_r"
                "xpos"                  "9999"
                "visible"               "1"
                "enabled"               "1"
                "image"                 "../speedo/h_sol/s_r"
            }
        }
        "Vspeedo_Sol"
        {
            "ControlName"           "EditablePanel"
            "fieldName"             "Vspeedo_Sol"
            "xpos"                  "0"
            "ypos"                  "0"
            "zpos"                  "0"
            "wide"                  "0"
            "tall"                  "0"
            "visible"               "1"
            "enabled"               "1"
            "d_l"
            {
                "ControlName"           "ImagePanel"
                "fieldName"             "d_l"
                "xpos"                  "9999"
                "visible"               "1"
                "enabled"               "1"
                "image"                 "../speedo/v_sol/d_l"
            }
            "d_r"
            {
                "ControlName"           "ImagePanel"
                "fieldName"             "d_r"
                "xpos"                  "9999"
                "visible"               "1"
                "enabled"               "1"
                "image"                 "../speedo/v_sol/d_r"
            }
            "s_l"     // the shadows' materials (Shadows_Container), blurred with the Blur shadow style
            {
                "ControlName"           "ImagePanel"
                "fieldName"             "s_l"
                "xpos"                  "9999"
                "visible"               "1"
                "enabled"               "1"
                "image"                 "../speedo/v_sol/s_l"
            }
            "s_r"
            {
                "ControlName"           "ImagePanel"
                "fieldName"             "s_r"
                "xpos"                  "9999"
                "visible"               "1"
                "enabled"               "1"
                "image"                 "../speedo/v_sol/s_r"
            }
        }
        "Aspeedo_Sol"
        {
            "ControlName"           "EditablePanel"
            "fieldName"             "Aspeedo_Sol"
            "xpos"                  "0"
            "ypos"                  "0"
            "zpos"                  "0"
            "wide"                  "0"
            "tall"                  "0"
            "visible"               "1"
            "enabled"               "1"
            "d_l"
            {
                "ControlName"           "ImagePanel"
                "fieldName"             "d_l"
                "xpos"                  "9999"
                "visible"               "1"
                "enabled"               "1"
                "image"                 "../speedo/a_sol/d_l"
            }
            "d_r"
            {
                "ControlName"           "ImagePanel"
                "fieldName"             "d_r"
                "xpos"                  "9999"
                "visible"               "1"
                "enabled"               "1"
                "image"                 "../speedo/a_sol/d_r"
            }
            "s_l"     // the shadows' materials (Shadows_Container), blurred with the Blur shadow style
            {
                "ControlName"           "ImagePanel"
                "fieldName"             "s_l"
                "xpos"                  "9999"
                "visible"               "1"
                "enabled"               "1"
                "image"                 "../speedo/a_sol/s_l"
            }
            "s_r"
            {
                "ControlName"           "ImagePanel"
                "fieldName"             "s_r"
                "xpos"                  "9999"
                "visible"               "1"
                "enabled"               "1"
                "image"                 "../speedo/a_sol/s_r"
            }
        }
        "Heighto"
        {
            "ControlName"           "EditablePanel"
            "fieldName"             "Heighto"
            "xpos"                  "0"
            "ypos"                  "0"
            "zpos"                  "0"
            "wide"                  "0"
            "tall"                  "0"
            "visible"               "1"
            "enabled"               "1"
            "d_l"
            {
                "ControlName"           "ImagePanel"
                "fieldName"             "d_l"
                "xpos"                  "9999"
                "visible"               "1"
                "enabled"               "1"
                "image"                 "../speedo/heighto/d_l"
            }
            "d_r"
            {
                "ControlName"           "ImagePanel"
                "fieldName"             "d_r"
                "xpos"                  "9999"
                "visible"               "1"
                "enabled"               "1"
                "image"                 "../speedo/heighto/d_r"
            }
            "s_l"     // the shadows' materials (Shadows_Container), blurred with the Blur shadow style
            {
                "ControlName"           "ImagePanel"
                "fieldName"             "s_l"
                "xpos"                  "9999"
                "visible"               "1"
                "enabled"               "1"
                "image"                 "../speedo/heighto/s_l"
            }
            "s_r"
            {
                "ControlName"           "ImagePanel"
                "fieldName"             "s_r"
                "xpos"                  "9999"
                "visible"               "1"
                "enabled"               "1"
                "image"                 "../speedo/heighto/s_r"
            }
        }
        "MapTime"     // the scoreboard's map time (scoreboard_base.res); it has no shadows, so no s_l/s_r
        {
            "ControlName"           "EditablePanel"
            "fieldName"             "MapTime"
            "xpos"                  "0"
            "ypos"                  "0"
            "zpos"                  "0"
            "wide"                  "0"
            "tall"                  "0"
            "visible"               "1"
            "enabled"               "1"
            "d_l"
            {
                "ControlName"           "ImagePanel"
                "fieldName"             "d_l"
                "xpos"                  "9999"
                "visible"               "1"
                "enabled"               "1"
                "image"                 "../speedo/time/d_l"
            }
            "d_r"
            {
                "ControlName"           "ImagePanel"
                "fieldName"             "d_r"
                "xpos"                  "9999"
                "visible"               "1"
                "enabled"               "1"
                "image"                 "../speedo/time/d_r"
            }
        }
        "Hspeedo_Demo"
        {
            "ControlName"           "EditablePanel"
            "fieldName"             "Hspeedo_Demo"
            "xpos"                  "0"
            "ypos"                  "0"
            "zpos"                  "0"
            "wide"                  "0"
            "tall"                  "0"
            "visible"               "1"
            "enabled"               "1"
            "d_l"
            {
                "ControlName"           "ImagePanel"
                "fieldName"             "d_l"
                "xpos"                  "9999"
                "visible"               "1"
                "enabled"               "1"
                "image"                 "../speedo/h_demo/d_l"
            }
            "d_r"
            {
                "ControlName"           "ImagePanel"
                "fieldName"             "d_r"
                "xpos"                  "9999"
                "visible"               "1"
                "enabled"               "1"
                "image"                 "../speedo/h_demo/d_r"
            }
            "s_l"     // the shadows' materials (Shadows_Container), blurred with the Blur shadow style
            {
                "ControlName"           "ImagePanel"
                "fieldName"             "s_l"
                "xpos"                  "9999"
                "visible"               "1"
                "enabled"               "1"
                "image"                 "../speedo/h_demo/s_l"
            }
            "s_r"
            {
                "ControlName"           "ImagePanel"
                "fieldName"             "s_r"
                "xpos"                  "9999"
                "visible"               "1"
                "enabled"               "1"
                "image"                 "../speedo/h_demo/s_r"
            }
        }
        "Vspeedo_Demo"
        {
            "ControlName"           "EditablePanel"
            "fieldName"             "Vspeedo_Demo"
            "xpos"                  "0"
            "ypos"                  "0"
            "zpos"                  "0"
            "wide"                  "0"
            "tall"                  "0"
            "visible"               "1"
            "enabled"               "1"
            "d_l"
            {
                "ControlName"           "ImagePanel"
                "fieldName"             "d_l"
                "xpos"                  "9999"
                "visible"               "1"
                "enabled"               "1"
                "image"                 "../speedo/v_demo/d_l"
            }
            "d_r"
            {
                "ControlName"           "ImagePanel"
                "fieldName"             "d_r"
                "xpos"                  "9999"
                "visible"               "1"
                "enabled"               "1"
                "image"                 "../speedo/v_demo/d_r"
            }
            "s_l"     // the shadows' materials (Shadows_Container), blurred with the Blur shadow style
            {
                "ControlName"           "ImagePanel"
                "fieldName"             "s_l"
                "xpos"                  "9999"
                "visible"               "1"
                "enabled"               "1"
                "image"                 "../speedo/v_demo/s_l"
            }
            "s_r"
            {
                "ControlName"           "ImagePanel"
                "fieldName"             "s_r"
                "xpos"                  "9999"
                "visible"               "1"
                "enabled"               "1"
                "image"                 "../speedo/v_demo/s_r"
            }
        }
        "Aspeedo_Demo"
        {
            "ControlName"           "EditablePanel"
            "fieldName"             "Aspeedo_Demo"
            "xpos"                  "0"
            "ypos"                  "0"
            "zpos"                  "0"
            "wide"                  "0"
            "tall"                  "0"
            "visible"               "1"
            "enabled"               "1"
            "d_l"
            {
                "ControlName"           "ImagePanel"
                "fieldName"             "d_l"
                "xpos"                  "9999"
                "visible"               "1"
                "enabled"               "1"
                "image"                 "../speedo/a_demo/d_l"
            }
            "d_r"
            {
                "ControlName"           "ImagePanel"
                "fieldName"             "d_r"
                "xpos"                  "9999"
                "visible"               "1"
                "enabled"               "1"
                "image"                 "../speedo/a_demo/d_r"
            }
            "s_l"     // the shadows' materials (Shadows_Container), blurred with the Blur shadow style
            {
                "ControlName"           "ImagePanel"
                "fieldName"             "s_l"
                "xpos"                  "9999"
                "visible"               "1"
                "enabled"               "1"
                "image"                 "../speedo/a_demo/s_l"
            }
            "s_r"
            {
                "ControlName"           "ImagePanel"
                "fieldName"             "s_r"
                "xpos"                  "9999"
                "visible"               "1"
                "enabled"               "1"
                "image"                 "../speedo/a_demo/s_r"
            }
        }
        "SpeedoBars"
        {
            "ControlName"           "EditablePanel"
            "fieldName"             "SpeedoBars"
            "xpos"                  "0"
            "ypos"                  "0"
            "zpos"                  "0"
            "wide"                  "0"
            "tall"                  "0"
            "visible"               "1"
            "enabled"               "1"
            "vspeedo_overlay_bottom_min"
            {
                "ControlName"           "ImagePanel"
                "fieldName"             "vspeedo_overlay_bottom_min"
                "xpos"                  "9999"
                "visible"               "1"
                "enabled"               "1"
                "image"                 "../speedo/bar/overlay_v_minimal_bot"
            }
            "vspeedo_overlay_top"
            {
                "ControlName"           "ImagePanel"
                "fieldName"             "vspeedo_overlay_top"
                "xpos"                  "9999"
                "visible"               "1"
                "enabled"               "1"
                "image"                 "../speedo/bar/overlay_v_minimal_top"
            }
            "vspeedo_overlay_left"
            {
                "ControlName"           "ImagePanel"
                "fieldName"             "vspeedo_overlay_left"
                "xpos"                  "9999"
                "visible"               "1"
                "enabled"               "1"
                "image"                 "../speedo/bar/overlay_v_outline_side"
            }
            "vspeedo_overlay_right"
            {
                "ControlName"           "ImagePanel"
                "fieldName"             "vspeedo_overlay_right"
                "xpos"                  "9999"
                "visible"               "1"
                "enabled"               "1"
                "image"                 "../speedo/bar/overlay_v_c_outline_side"
            }
            "hspeedo_overlay_left_min"
            {
                "ControlName"           "ImagePanel"
                "fieldName"             "hspeedo_overlay_left_min"
                "xpos"                  "9999"
                "visible"               "1"
                "enabled"               "1"
                "image"                 "../speedo/bar/overlay_h_minimal_left"
            }
            "hspeedo_overlay_right"
            {
                "ControlName"           "ImagePanel"
                "fieldName"             "hspeedo_overlay_right"
                "xpos"                  "9999"
                "visible"               "1"
                "enabled"               "1"
                "image"                 "../speedo/bar/overlay_h_minimal_right"
            }
            "hspeedo_overlay_top"
            {
                "ControlName"           "ImagePanel"
                "fieldName"             "hspeedo_overlay_top"
                "xpos"                  "9999"
                "visible"               "1"
                "enabled"               "1"
                "image"                 "../speedo/bar/overlay_h_c_outline_top"
            }
            "hspeedo_overlay_bottom"
            {
                "ControlName"           "ImagePanel"
                "fieldName"             "hspeedo_overlay_bottom"
                "xpos"                  "9999"
                "visible"               "1"
                "enabled"               "1"
                "image"                 "../speedo/bar/overlay_h_outline_top"
            }
            "vspeedo_bar"
            {
                "ControlName"           "ImagePanel"
                "fieldName"             "vspeedo_bar"
                "xpos"                  "9999"
                "visible"               "1"
                "enabled"               "1"
                "image"                 "../speedo/bar/vspeedo_bar"
            }
            "vspeedo_sweetspot_1"
            {
                "ControlName"           "ImagePanel"
                "fieldName"             "vspeedo_sweetspot_1"
                "xpos"                  "9999"
                "visible"               "1"
                "enabled"               "1"
                "image"                 "../speedo/bar/sweetspot_v_1"
            }
            "vspeedo_sweetspot_2"
            {
                "ControlName"           "ImagePanel"
                "fieldName"             "vspeedo_sweetspot_2"
                "xpos"                  "9999"
                "visible"               "1"
                "enabled"               "1"
                "image"                 "../speedo/bar/sweetspot_v_2"
            }
            "vspeedo_bar_h"
            {
                "ControlName"           "ImagePanel"
                "fieldName"             "vspeedo_bar_h"
                "xpos"                  "9999"
                "visible"               "1"
                "enabled"               "1"
                "image"                 "../speedo/bar/vspeedo_bar_h"
            }
            "vspeedo_sweetspot_h_1"
            {
                "ControlName"           "ImagePanel"
                "fieldName"             "vspeedo_sweetspot_h_1"
                "xpos"                  "9999"
                "visible"               "1"
                "enabled"               "1"
                "image"                 "../speedo/bar/sweetspot_v_h_1"
            }
            "vspeedo_sweetspot_h_2"
            {
                "ControlName"           "ImagePanel"
                "fieldName"             "vspeedo_sweetspot_h_2"
                "xpos"                  "9999"
                "visible"               "1"
                "enabled"               "1"
                "image"                 "../speedo/bar/sweetspot_v_h_2"
            }
            "hspeedo_bar"
            {
                "ControlName"           "ImagePanel"
                "fieldName"             "hspeedo_bar"
                "xpos"                  "9999"
                "visible"               "1"
                "enabled"               "1"
                "image"                 "../speedo/bar/hspeedo_bar"
            }
            "hspeedo_bar_sol"     // the soldier speedo bars option (speedo_b/speedo_bars_soldier.res)
            {
                "ControlName"           "ImagePanel"
                "fieldName"             "hspeedo_bar_sol"
                "xpos"                  "9999"
                "visible"               "1"
                "enabled"               "1"
                "image"                 "../speedo/bar/hspeedo_bar_sol"
            }
            "hspeedo_sweetspot_1"
            {
                "ControlName"           "ImagePanel"
                "fieldName"             "hspeedo_sweetspot_1"
                "xpos"                  "9999"
                "visible"               "1"
                "enabled"               "1"
                "image"                 "../speedo/bar/sweetspot_h_1"
            }
            "hspeedo_sweetspot_2"
            {
                "ControlName"           "ImagePanel"
                "fieldName"             "hspeedo_sweetspot_2"
                "xpos"                  "9999"
                "visible"               "1"
                "enabled"               "1"
                "image"                 "../speedo/bar/sweetspot_h_2"
            }
        }
        "SprayPreviews"     // the HUD Settings menu's spray thumbnails (hudsettings/sprays_*.res)
        {
            "ControlName"           "EditablePanel"
            "fieldName"             "SprayPreviews"
            "xpos"                  "0"
            "ypos"                  "0"
            "zpos"                  "0"
            "wide"                  "0"
            "tall"                  "0"
            "visible"               "1"
            "enabled"               "1"
            "concrete"
            {
                "ControlName"           "ImagePanel"
                "fieldName"             "concrete"
                "xpos"                  "9999"
                "visible"               "1"
                "enabled"               "1"
                "image"                 "logos/jh/settings/sprays/concrete"
            }
            "golly"
            {
                "ControlName"           "ImagePanel"
                "fieldName"             "golly"
                "xpos"                  "9999"
                "visible"               "1"
                "enabled"               "1"
                "image"                 "logos/jh/settings/sprays/golly"
            }
            "goosegang"
            {
                "ControlName"           "ImagePanel"
                "fieldName"             "goosegang"
                "xpos"                  "9999"
                "visible"               "1"
                "enabled"               "1"
                "image"                 "logos/jh/settings/sprays/goosegang"
            }
        }
    }
}
