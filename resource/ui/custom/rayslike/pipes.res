// New casual layout (jh_rayslike_on): sticky count with an icon above ammo, and the shield's bar, 6 above the main charge bar (charge.res): the Loose Cannon shows both.
// Positions are 49 lower on screen: HudDemomanPipes is at 45 and PipesPresentPanel at 4.
"pipes.res"
{
    "ChargeMeter"
    {
        "YPos"                  "r188"
        "Wide"                  "120"
    }
    "PipesPresentPanel"
    {
        "NumPipesLabel"
        {
            "XPos"                  "c136"
            "YPos"                  "c14"
            "Tall"                  "25"
            "TextAlignment"         "west"
        }
        "NumPipesLabelDropshadow"
        {
            "Tall"                  "25"
            "TextAlignment"         "west"
        }
        "PipesIcon"
        {
            "Visible"               "1"
        }
        "PipesIconShadow"
        {
            "Visible"               "1"
        }
    }
    // Show 0 Stickies (demopipes_zero.res shows the labels and the icon)
    "NoPipesPresentPanel"
    {
        "NoPipesLabel"
        {
            "XPos"                  "c136"
            "YPos"                  "c14"
            "Tall"                  "25"
            "TextAlignment"         "west"
        }
        "NoPipesLabelDropshadow"
        {
            "Tall"                  "25"
            "TextAlignment"         "west"
        }
        "NoPipesIcon"
        {
            "XPos"                  "c118"
        }
    }
}
