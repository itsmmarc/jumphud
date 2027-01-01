"stickytimer_base.res"
{
    "StickyTimer"
    {
        "controlName"               "EditablePanel"
        "fieldName"                 "StickyTimer"
        "visible"                   "0"	// shown by jh_stickytimer_visible (HUD Settings)
        "enabled"                   "1"
        "wide"                      "22"	// also the fill's target width in hudanimations_stickytimer.txt
        "tall"                      "2"
        "xpos"                      "cs-0.5"
        "ypos"                      "cs-0.5-31"	// same spot as RocketTimer (+14), they run on different weapon slots: HudDemomanPipes is at 45
        "alpha"                     "0"	// animated, shown while filling
        "paintBackground"           "0"
        "StickyTimer_BG"
        {
            "controlName"               "EditablePanel"
            "fieldName"                 "StickyTimer_BG"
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
        "StickyTimer_Fill"
        {
            "controlName"               "EditablePanel"
            "fieldName"                 "StickyTimer_Fill"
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
        "StickyTimer_FillVertical"
        {
            "controlName"               "EditablePanel"
            "fieldName"                 "StickyTimer_FillVertical"
            "visible"                   "0"	// shown by custom/stickytimer/vertical.res
            "enabled"                   "1"
            "xpos"                      "0"
            "ypos"                      "22"	// animated: slides up from below the bar, which clips it
            "zpos"                      "0"
            "wide"                      "f0"
            "tall"                      "f0"
            "bgcolor_override"          "m0reBlue"
            "proportionaltoparent"      "1"
            "paintBackground"           "1"
        }
        "StickyTimer_Flash"
        {
            "controlName"               "EditablePanel"
            "fieldName"                 "StickyTimer_Flash"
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
        "StickyTimer_FlashVertical"
        {
            "controlName"               "EditablePanel"
            "fieldName"                 "StickyTimer_FlashVertical"
            "visible"                   "0"	// shown by custom/stickytimer/vertical.res
            "enabled"                   "1"
            "xpos"                      "0"
            "ypos"                      "22"	// animated: slides up from below the bar, which clips it
            "zpos"                      "1"
            "alpha"                     "0"	// animated, shown just before the bar is full
            "wide"                      "f0"
            "tall"                      "f0"
            "bgcolor_override"          "m0reGreen"
            "proportionaltoparent"      "1"
            "paintBackground"           "1"
        }
        "StickyTimer_Left"
        {
            "controlName"               "EditablePanel"
            "fieldName"                 "StickyTimer_Left"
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
        "StickyTimer_Right"
        {
            "controlName"               "EditablePanel"
            "fieldName"                 "StickyTimer_Right"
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
