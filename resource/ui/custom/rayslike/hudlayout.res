// New casual layout (jh_rayslike_on): target IDs further from the crosshair, and the metal and heal numbers.
"hudlayout.res"
{
    "CMainTargetID"
    {
        "ypos"                  "c112"
    }
    "CSecondaryTargetID"
    {
        "ypos"                  "c145"
    }
    "CSpectatorTargetID"
    {
        "ypos"                  "c120"    // its name stays where it was: targetid.res moves it up 10
    }
    "CHudAccountPanel"
    {
        "xpos"                  "c118"    // metal: above ammo, level with the sticky count (pipes.res), laid out in metal.res
        "ypos"                  "c45"
    }
    "CHealthAccountPanel"
    {
        "xpos"                  "c-118"    // heal numbers: above health, right of the killstreak
        "ypos"                  "c66"
    }
}
