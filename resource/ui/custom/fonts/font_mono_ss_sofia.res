"Scheme"
{
    "Fonts"
    {
        "DefaultFixedOutline"	// net_graph, cl_showpos & cl_showfps
        {
            "1"
            {
                "name"              "Sofia Sans Semi Condensed Bold" [$WINDOWS]
                "name"              "Sofia Sans Semi Condensed" [$LINUX]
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
                "name"          "Sofia Sans Semi Condensed Bold" [$WINDOWS]
                "name"          "Sofia Sans Semi Condensed" [$LINUX]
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
            "Font"          "resource/scheme/fonts/optional/sofiasanssemicondensed-bold.ttf"
            "name"          "Sofia Sans Semi Condensed Bold" [$WINDOWS]
            "name"          "Sofia Sans Semi Condensed" [$LINUX]
        }
    }
}