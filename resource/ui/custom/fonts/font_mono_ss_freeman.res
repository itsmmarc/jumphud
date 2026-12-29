"Scheme"
{
    "Fonts"
    {
        "DefaultFixedOutline"	// net_graph, cl_showpos & cl_showfps
        {
            "1"
            {
            "name"          "Freeman Regular" [$WINDOWS]
            "name"          "Freeman" [$LINUX]
               "Tall"              "22"
                "outline"           "1"
                "dropshadow"        "0"
                "antialias"         "1"
                "weight"            "0"    // set so the IBM Plex Mono fallback (font_mono_ss_plexmono.res) doesn't change it
            }
        }
        "ConsoleText"
        {
            "1"
            {
            "name"          "Freeman Regular" [$WINDOWS]
            "name"          "Freeman" [$LINUX]
               "Tall"          "20"
                "weight"        "0"
                "antialias"         "0"
            }
        }
    }
    "CustomFontFiles"
    {
        "4"
        {
            "Font"          "resource/scheme/fonts/optional/freeman-regular.ttf"
            "name"          "Freeman Regular" [$WINDOWS]
            "name"          "Freeman" [$LINUX]
       }
    }
}