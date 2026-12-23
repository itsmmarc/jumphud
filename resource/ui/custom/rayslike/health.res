// New casual layout (jh_rayslike_on): large health, centred 138 left of the middle.
// TF2 puts the status icons (marked for death, resistances, Jarate...) 25 pixels left of HealthAnchor and adds more to the left,
// so the anchor is left of a 3-digit number and HealthValue moves back right.
"health.res"
{
    "HealthAnchor"
    {
        "XPos"                  "c-172"
        "YPos"                  "c64"
    }
    "HealthValue"
    {
        "XPos"                  "34"    // centre pins add their offset: -172 + 34 = -138
        "TextAlignment"         "center"
        "Font"                  "Ingame_Huge"
    }
    "HealthValue_Shadow"
    {
        "TextAlignment"         "center"
        "Font"                  "Ingame_Huge_Shadow"
    }
}
