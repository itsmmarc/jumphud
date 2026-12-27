// HUD Settings > Rocket Firing Speed Timer > Style: Vertical. #based over rockettimer_base.res by jh_rockettimer_vertical
"vertical.res"
{
    "RocketTimer"
    {
        "wide"                      "2"
        "tall"                      "22"	// also the fill's start in hudanimations_rockettimer.txt
        "xpos"                      "cs-0.5+14"	// right of the crosshair, as far out as the horizontal bar is below it
        "ypos"                      "cs-0.5"
        "RocketTimer_Fill"
        {
            "visible"                   "0"
        }
        "RocketTimer_FillVertical"
        {
            "visible"                   "1"
        }
        "RocketTimer_Flash"
        {
            "visible"                   "0"
        }
        "RocketTimer_FlashVertical"
        {
            "visible"                   "1"
        }
        // The end lines: Left goes on top, Right at the bottom
        "RocketTimer_Left"
        {
            "wide"                      "f0"
            "tall"                      "1"
        }
        "RocketTimer_Right"
        {
            "xpos"                      "0"
            "ypos"                      "rs1"
            "wide"                      "f0"
            "tall"                      "1"
        }
    }
}
