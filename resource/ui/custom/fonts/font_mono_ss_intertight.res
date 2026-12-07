"Scheme"
{
    "Fonts"
    {
        "DefaultFixedOutline"	// net_graph, cl_showpos & cl_showfps
        {
            "1"
            {
                "name"              "Inter Tight Bold" [$WINDOWS]
                "name"              "Inter Tight" [$LINUX]
                "Tall"              "22"
                "outline"           "1"
                "dropshadow"        "0"
                "antialias"         "1"
                "weight"            "0"    // set so the IBM Plex Mono default (font_mono_ss_plexmono.res, the fallback) doesn't change it
            }
        }
        "ConsoleText"
        {
            "1"
            {
                "name"          "Inter Tight Bold" [$WINDOWS]
                "name"          "Inter Tight" [$LINUX]
                "Tall"          "20"
                "weight"        "0"
                "antialias"         "0"    // set so the IBM Plex Mono default (font_mono_ss_plexmono.res, the fallback) doesn't change it
            }
        }
    }
    "CustomFontFiles"
    {
        "4"
        {
            "Font"          "resource/scheme/fonts/optional/InterTight-Bold.ttf"
            "name"          "Inter Tight Bold" [$WINDOWS]
            "name"          "Inter Tight" [$LINUX]
        }
    }
}