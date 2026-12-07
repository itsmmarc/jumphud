// NK57 in the clientscheme: the base values (resource/scheme/fonts_scheme.res). An empty jh_font_mono_cs.txt now means
// IBM Plex Mono (font_mono_cs_plexmono.res, the fallback in resource/clientscheme.res), so NK57 logs this.
"Scheme"
{
    "Fonts"
    {
        "Default"	// tempus side panel
        {
            "1"
            {
                "name"              "NK57 Monospace Sc Rg"
                "Tall"              "9"
                "antialias"         "1"
                "weight"            "0"    // set so the fallback's 400 doesn't apply
            }
        }
        "HudHintText"	// center tempus panel
        {
            "1"
            {
                "name"              "NK57 Monospace Sc Rg"
                "Tall"              "9"
                "antialias"         "1"
                "weight"            "0"    // set so the fallback's 400 doesn't apply
            }
        }
    }
}
