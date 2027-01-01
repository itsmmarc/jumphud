// The scoreboard in Jump Mode, in the Left to Right layout (jh_scoreboard_split_on): what differs from scoreboard_base.res.
// In Casual Mode it's loaded too, below scoreboard_casual.res. So a key added here also has to be in scoreboard_casual_base.res.
"Resource/UI/Scoreboard_Split.res"
{
    "BluePlayerList"
    {
        "XPos"                              "c-224"
        "YPos"                              "143"
        "Wide"                              "220"
    }
    "RedPlayerList"
    {
        "XPos"                              "c4"
        "YPos"                              "143"
        "Wide"                              "220"
    }
    "Dim"
    {
        "Visible"                           "1"
    }
    "ListsFade"
    {
        "Visible"                           "0"
    }
    "MatchFade"
    {
        "Visible"                           "0"
    }

    // MATCH, ABOVE THE LISTS
    "ServerLabel"
    {
        "XPos"                              "c-224"
        "YPos"                              "91"
        "Wide"                              "448"
        "TextAlignment"                     "west"
    }
    "ServerLabelShadow"
    {
        "Wide"                              "451"
        "TextAlignment"                     "west"
        "XPos"                              "2"
    }
    "MapName" // 90 less than the lists' width, for the times
    {
        "XPos"                              "c-224"
        "YPos"                              "100"
        "Wide"                              "358"
        "TextAlignment"                     "west"
    }
    "MapNameShadow"
    {
        "Wide"                              "361"
        "TextAlignment"                     "west"
        "XPos"                              "2"
    }
    "MapTimeLabel"
    {
        "XPos"                              "70"
        "YPos"                              "-23"
    }
    "TimeLeft"
    {
        "XPos"                              "90"
        "YPos"                              "-13"
    }

    // SPECTATORS, UNDER THE LISTS
    "SpectatorsInQueue"
    {
        "XPos"                              "90"
        "YPos"                              "243"
    }
    "Spectators"
    {
        "XPos"                              "c-224"
        "YPos"                              "373"
        "Wide"                              "448"
    }
    "SpectatorsShadow"
    {
        "Wide"                              "451"
    }
}
