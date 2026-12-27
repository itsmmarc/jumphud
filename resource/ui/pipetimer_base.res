// HUD Settings > Pipe Timer > Type: Crosshair Bar, the default. The other types' files hide it
"pipetimer_base.res"
{
    "PipeTimer"
    {
        "controlName"               "EditablePanel"
        "fieldName"                 "PipeTimer"
        "visible"                   "1"
        "enabled"                   "1"
        "wide"                      "22"	// also the fill's target width in hudanimations_pipetimer.txt
        "tall"                      "2"
        "xpos"                      "cs-0.5"
        "ypos"                      "cs-0.5-27"	// 4 below StickyTimer (+14): HudDemomanPipes is at 45
        "alpha"                     "0"	// animated, shown while filling
        "paintBackground"           "0"
        "PipeTimer_BG"
        {
            "controlName"               "EditablePanel"
            "fieldName"                 "PipeTimer_BG"
            "visible"                   "1"
            "enabled"                   "1"
            "xpos"                      "0"
            "ypos"                      "0"
            "zpos"                      "-1"
            "wide"                      "f0"
            "tall"                      "f0"
            "bgcolor_override"          "TransparentLightBlack"
            "proportionaltoparent"      "1"
            "paintBackground"           "1"
        }
        "PipeTimer_Fill"
        {
            "controlName"               "EditablePanel"
            "fieldName"                 "PipeTimer_Fill"
            "visible"                   "1"
            "enabled"                   "1"
            "xpos"                      "0"
            "ypos"                      "0"
            "zpos"                      "0"
            "wide"                      "0"	// animated
            "tall"                      "f0"
            "bgcolor_override"          "m0reBlue"
            "proportionaltoparent"      "1"
            "paintBackground"           "1"
        }
        "PipeTimer_Flash"
        {
            "controlName"               "EditablePanel"
            "fieldName"                 "PipeTimer_Flash"
            "visible"                   "1"
            "enabled"                   "1"
            "xpos"                      "0"
            "ypos"                      "0"
            "zpos"                      "1"
            "alpha"                     "0"	// animated, shown just before the bar is full
            "wide"                      "0"	// animated
            "tall"                      "f0"
            "bgcolor_override"          "m0reGreen"
            "proportionaltoparent"      "1"
            "paintBackground"           "1"
        }
        "PipeTimer_Left"
        {
            "controlName"               "EditablePanel"
            "fieldName"                 "PipeTimer_Left"
            "visible"                   "1"
            "enabled"                   "1"
            "xpos"                      "0"
            "ypos"                      "0"
            "zpos"                      "2"
            "wide"                      "1"
            "tall"                      "f0"
            "bgcolor_override"          "m0reWhite"
            "proportionaltoparent"      "1"
            "paintBackground"           "1"
        }
        "PipeTimer_Right"
        {
            "controlName"               "EditablePanel"
            "fieldName"                 "PipeTimer_Right"
            "visible"                   "1"
            "enabled"                   "1"
            "xpos"                      "rs1"
            "ypos"                      "0"
            "zpos"                      "2"
            "wide"                      "1"
            "tall"                      "f0"
            "bgcolor_override"          "m0reWhite"
            "proportionaltoparent"      "1"
            "paintBackground"           "1"
        }
    }
}
