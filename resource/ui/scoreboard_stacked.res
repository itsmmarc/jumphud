// The scoreboard in Jump Mode, in the Screen Edge layout (jh_scoreboard_stacked): what differs from scoreboard_base.res.
// In Casual Mode it's loaded too, below scoreboard_casual.res. So a key added here also has to be in scoreboard_casual_base.res,
// other than the MvM ones.
"Resource/UI/Scoreboard_Stacked.res"
{
    // PLAYER LISTS: start outside the screen, so the line under the headings reaches its edge
    "BluePlayerList"
    {
        "XPos"                          "-4"
        "YPos"                          "6"
        "Wide"                          "200"
    }
    "RedPlayerList"
    {
        "XPos"                          "-4"
        "YPos"                          "234"
        "Wide"                          "200"
    }
    "Dim"
    {
        "Visible"                       "0"
        "if_mvm"
        {
            "Visible"                   "0"
        }
    }
    "ListsFade"
    {
        "Visible"                       "1"
    }
    "MatchFade"
    {
        "Visible"                       "1"
    }

    // MATCH, TOP RIGHT
    "ServerLabel"
    {
        "XPos"                          "r432"
        "YPos"                          "8"
        "Wide"                          "420"
        "TextAlignment"                 "east"
    }
    "ServerLabelShadow"
    {
        "Wide"                          "423"
        "TextAlignment"                 "east"
        "XPos"                          "-1"
    }
    "MapName"
    {
        "XPos"                          "r432"
        "YPos"                          "17"
        "Wide"                          "420"
        "TextAlignment"                 "east"
    }
    "MapNameShadow"
    {
        "Wide"                          "423"
        "TextAlignment"                 "east"
        "XPos"                          "-1"
    }
    "MapTimeLabel"
    {
        "XPos"                          "-20"
        "YPos"                          "0"
    }
    "TimeLeft"
    {
        "XPos"                          "0"
        "YPos"                          "10"
    }

    // SPECTATORS, BOTTOM LEFT
    "SpectatorsInQueue"
    {
        "XPos"                          "0"
        "YPos"                          "23"
    }
    "Spectators"
    {
        "XPos"                          "8"
        "YPos"                          "463"
        "Wide"                          "185"
        "if_mvm"
        {
            "XPos"                      "8"
            "YPos"                      "463"
            "Wide"                      "293"
        }
    }
    "SpectatorsShadow"
    {
        "Wide"                          "188"
        "if_mvm"
        {
            "Wide"                      "296"
        }
    }

    // MVM, in both modes
    "MvMScoreboard"
    {
        "name_width"                    "70"
        "stat_width"                    "33"
        "ping_width"                    "19"
    }
}
