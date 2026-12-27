"rockettimer.res"
{
    "RocketTimer"
    {
        "controlName"               "EditablePanel"
        "fieldName"                 "RocketTimer"
        "visible"                   "1"
        "enabled"                   "1"
        "wide"                      "22"	// also the fill's target width in hudanimations_rockettimer.txt
        "tall"                      "2"
        "xpos"                      "cs-0.5"
        "ypos"                      "cs-0.5+14"	// between HoldReset_Bar (+10) and PipeTimerContainer (+20)
        "alpha"                     "0"	// animated, shown while filling
        "paintBackground"           "0"
        "RocketTimer_BG"
        {
            "controlName"               "EditablePanel"
            "fieldName"                 "RocketTimer_BG"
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
        "RocketTimer_Fill"
        {
            "controlName"               "EditablePanel"
            "fieldName"                 "RocketTimer_Fill"
            "visible"                   "1"
            "enabled"                   "1"
            "xpos"                      "0"
            "ypos"                      "0"
            "zpos"                      "0"
            "wide"                      "0"	// animated
            "tall"                      "f0"
            "bgcolor_override"          "white"
            "proportionaltoparent"      "1"
            "paintBackground"           "1"
        }
        "RocketTimer_Left"
        {
            "controlName"               "EditablePanel"
            "fieldName"                 "RocketTimer_Left"
            "visible"                   "1"
            "enabled"                   "1"
            "xpos"                      "0"
            "ypos"                      "0"
            "zpos"                      "1"
            "wide"                      "1"
            "tall"                      "f0"
            "bgcolor_override"          "white"
            "proportionaltoparent"      "1"
            "paintBackground"           "1"
        }
        "RocketTimer_Right"
        {
            "controlName"               "EditablePanel"
            "fieldName"                 "RocketTimer_Right"
            "visible"                   "1"
            "enabled"                   "1"
            "xpos"                      "rs1"
            "ypos"                      "0"
            "zpos"                      "1"
            "wide"                      "1"
            "tall"                      "f0"
            "bgcolor_override"          "white"
            "proportionaltoparent"      "1"
            "paintBackground"           "1"
        }
    }
}
