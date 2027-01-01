"Scheme"
{
    "Fonts"
    {
        "DefaultFixedOutline"	// net_graph, cl_showpos & cl_showfps
        {
            "1"
            {
                "name"              "Roboto Condensed Bold" [$WINDOWS]
                "name"              "Roboto Condensed" [$LINUX]
                "Tall"              "18"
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
                "name"          "Roboto Condensed Bold" [$WINDOWS]
                "name"          "Roboto Condensed" [$LINUX]
                "Tall"          "16"
                "weight"        "0"
                "antialias"         "0"
            }
        }
    }
    "CustomFontFiles"
    {
        "4"
        {
            "Font"          "resource/scheme/fonts/optional/robotocondensed-bold.ttf"
            "name"          "Roboto Condensed Bold" [$WINDOWS]
            "name"          "Roboto Condensed" [$LINUX]
        }
    }
}