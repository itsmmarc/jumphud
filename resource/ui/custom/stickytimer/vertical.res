// HUD Settings > Sticky Arm Timer > Style: Vertical. #based over stickytimer_base.res by jh_stickytimer_vertical
"vertical.res"
{
    "StickyTimer"
    {
        "wide"                      "2"
        "tall"                      "22"	// also the fill's start in hudanimations_stickytimer.txt
        "xpos"                      "cs-0.5+14"	// right of the crosshair, as far out as the horizontal bar is below it
        "ypos"                      "cs-0.5-45"	// centred on the screen: HudDemomanPipes is at 45
        "StickyTimer_Fill"
        {
            "visible"                   "0"
        }
        "StickyTimer_FillVertical"
        {
            "visible"                   "1"
        }
        "StickyTimer_Flash"
        {
            "visible"                   "0"
        }
        "StickyTimer_FlashVertical"
        {
            "visible"                   "1"
        }
        // The end lines: Left goes on top, Right at the bottom
        "StickyTimer_Left"
        {
            "wide"                      "f0"
            "tall"                      "1"
        }
        "StickyTimer_Right"
        {
            "xpos"                      "0"
            "ypos"                      "rs1"
            "wide"                      "f0"
            "tall"                      "1"
        }
    }
}
