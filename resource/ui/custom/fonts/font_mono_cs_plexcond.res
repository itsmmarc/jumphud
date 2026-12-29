"Scheme"
{
    "Fonts"
    {
        "Default"	// tempus side panel
        {
            "1"
            {
                "name"              "IBM Plex Sans Condensed Bold" [$WINDOWS]
                "name"              "IBM Plex Sans Condensed" [$LINUX]
                "weight"            "700" [$LINUX]   // Linux picks the Bold file by weight
                "Tall"              "9"
                "antialias"         "1"
                "weight"            "0"    // set so the IBM Plex Mono fallback (font_mono_cs_plexmono.res) doesn't change it
            }
        }
        "HudHintText"	// center tempus panel
        {
            "1"
            {
                "name"              "IBM Plex Sans Condensed Bold" [$WINDOWS]
                "name"              "IBM Plex Sans Condensed" [$LINUX]
                "weight"            "700" [$LINUX]
                "Tall"              "9"
                "antialias"         "1"
                "weight"            "0"
            }
        }
        // >>> HUD Settings preview fonts (made by tools/build_preview.py)
        "Preview_Mono_4"
        {
            "1"
            {
                "name"              "IBM Plex Sans Condensed Bold" [$WINDOWS]
                "name"              "IBM Plex Sans Condensed" [$LINUX]
                "weight"            "700" [$LINUX]
                "Tall"              "4"
                "antialias"         "1"
                "weight"            "0"
            }
        }
        "Preview_Mono_7"
        {
            "1"
            {
                "name"              "IBM Plex Sans Condensed Bold" [$WINDOWS]
                "name"              "IBM Plex Sans Condensed" [$LINUX]
                "weight"            "700" [$LINUX]
                "Tall"              "7"
                "antialias"         "1"
                "weight"            "0"
            }
        }
        "Preview_Mono_9"
        {
            "1"
            {
                "name"              "IBM Plex Sans Condensed Bold" [$WINDOWS]
                "name"              "IBM Plex Sans Condensed" [$LINUX]
                "weight"            "700" [$LINUX]
                "Tall"              "9"
                "antialias"         "1"
                "weight"            "0"
            }
        }
        "Preview_Mono_22"
        {
            "1"
            {
                "name"              "IBM Plex Sans Condensed Bold" [$WINDOWS]
                "name"              "IBM Plex Sans Condensed" [$LINUX]
                "weight"            "700" [$LINUX]
                "Tall"              "22"
                "antialias"         "1"
                "weight"            "0"
            }
        }
        // <<< HUD Settings preview fonts
    }
}