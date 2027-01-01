// The Tempus speedo's background, hidden until tempusspeedobg.res shows it. #based by scripts/hudlayout.res after the
// logged files that move, resize and color it (cfg/jh/settings/tempusspeedo.cfg). A panel per height, each with
// its own ypos, since near the bottom of the screen how far down it can go depends on its height.
"Hudlayout"
{
    "TempusSpeedoBG"
    {
        "ControlName"                   "EditablePanel"
        "xpos"                          "0"
        "ypos"                          "0"
        "zpos"                          "-5"
        "wide"                          "f0"
        "tall"                          "480"
        "visible"                       "0"
        "enabled"                       "1"
        "mouseinputenabled"             "0"
        "paintBackground"               "0"

        "Lines1"	// 1 speedo
        {
            "ControlName"                   "EditablePanel"
            "xpos"                          "p0.4555-2"	// sm_speedo_xoff 0.4555, less 2 (jh_tspeedobg_x.txt)
            "ypos"                          "319"	// sm_speedo_yoff 0.67 (jh_tspeedobg_y.txt)
            "zpos"                          "1"
            "proportionaltoparent"          "1"
            "wide"                          "80"
            "tall"                          "24"
            "visible"                       "1"
            "enabled"                       "1"
            "mouseinputenabled"             "0"
            "bgcolor_override"              "TransparentBlack"
            "PaintBackgroundType"           "2"
            "paintBackground"               "1"
        }

        "Lines2"	// 2 speedos
        {
            "ControlName"                   "EditablePanel"
            "xpos"                          "p0.4555-2"	// sm_speedo_xoff 0.4555, less 2 (jh_tspeedobg_x.txt)
            "ypos"                          "319"	// sm_speedo_yoff 0.67 (jh_tspeedobg_y.txt)
            "zpos"                          "1"
            "proportionaltoparent"          "1"
            "wide"                          "80"
            "tall"                          "42"
            "visible"                       "0"
            "enabled"                       "1"
            "mouseinputenabled"             "0"
            "bgcolor_override"              "TransparentBlack"
            "PaintBackgroundType"           "2"
            "paintBackground"               "1"
        }

        "Lines3"	// 3 speedos
        {
            "ControlName"                   "EditablePanel"
            "xpos"                          "p0.4555-2"	// sm_speedo_xoff 0.4555, less 2 (jh_tspeedobg_x.txt)
            "ypos"                          "319"	// sm_speedo_yoff 0.67 (jh_tspeedobg_y.txt)
            "zpos"                          "1"
            "proportionaltoparent"          "1"
            "wide"                          "80"
            "tall"                          "60"
            "visible"                       "0"
            "enabled"                       "1"
            "mouseinputenabled"             "0"
            "bgcolor_override"              "TransparentBlack"
            "PaintBackgroundType"           "2"
            "paintBackground"               "1"
        }
    }
}
