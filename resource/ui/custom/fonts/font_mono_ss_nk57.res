// NK57: the base values (resource/sourcescheme_base.res), as an empty jh_font_mono_ss.txt means IBM Plex Mono
"Scheme"
{
    "Fonts"
    {
        "DefaultFixedOutline"	// net_graph, cl_showpos & cl_showfps
        {
            "1"
            {
                "name"              "NK57 Monospace Sc Rg"
                "Tall"              "18"
                "outline"           "1"
                "dropshadow"        "0"
                "antialias"         "1"
                "weight"            "0"    // set so the fallback's 400 doesn't apply
            }
        }
        "ConsoleText"
        {
            "1"
            {
                "name"              "NK57 Monospace Sc Rg"
                "Tall"              "16"
                "weight"            "0"
                "antialias"         "0"    // set so the fallback's 1 doesn't apply
            }
        }
    }
}
