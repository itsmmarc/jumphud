"Scheme"
{
    "Fonts"
    {
        "DefaultFixedOutline"	// net_graph, cl_showpos & cl_showfps
        {
            "1"
            {
                "name"              "IBM Plex Sans Condensed Bold" [$WINDOWS]
                "name"              "IBM Plex Sans Condensed" [$LINUX]
                "weight"            "700" [$LINUX]   // Linux picks the Bold file by weight
                "Tall"              "18"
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
                "name"          "IBM Plex Sans Condensed Bold" [$WINDOWS]
                "name"          "IBM Plex Sans Condensed" [$LINUX]
                "weight"        "700" [$LINUX]   // Linux picks the Bold file by weight
                "Tall"          "16"
                "weight"        "0"
                "antialias"         "0"    // set so the IBM Plex Mono default (font_mono_ss_plexmono.res, the fallback) doesn't change it
            }
        }
    }
    "CustomFontFiles"
    {
        "4"
        {
            "Font"          "resource/scheme/fonts/ibmplexsanscondensed-bold.ttf"
            "name"          "IBM Plex Sans Condensed Bold" [$WINDOWS]
            "name"          "IBM Plex Sans Condensed" [$LINUX]
        }
    }
}