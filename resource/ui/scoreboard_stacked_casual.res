// The scoreboard in Casual Mode, in the Screen Edge layout (jh_scoreboard_stacked): what differs from scoreboard_casual_base.res.
// Loaded by scoreboard_casual.res.
"Resource/UI/Scoreboard_Stacked_Casual.res"
{
    "BluePlayerList"
    {
        "XPos"                          "-2" // further left, the screen edge cuts off the medals
        "YPos"                          "6"
        "Wide"                          "308"
    }
    "RedPlayerList" // its headings are behind ScoreBand, at 244 their line shows at 720p
    {
        "XPos"                          "-2"
        "YPos"                          "245"
        "ZPos"                          "19" // under GapCover
        "Wide"                          "308"
    }
    "Dim"
    {
        "Visible"                       "0"
    }
    "ListsFade"
    {
        "Visible"                       "1"
    }
    "MatchFade"
    {
        "Visible"                       "1"
    }
    "StatsFade"
    {
        "Visible"                       "1"
    }

    // SCORES, BETWEEN THE LISTS
    "ScoreBand"
    {
        "XPos"                          "0"
        "YPos"                          "212"
        "Wide"                          "311" // any shorter, and the end of RED's white line shows at the rounded corner
        "image"                         "logos/jh/scoreboard/band"
    }
    "GapCover"    // behind the foot of the gap in the band: shows the game without the HUD, so RED's white line doesn't show there
    {
        "ControlName"                   "ImagePanel"
        "FieldName"                     "GapCover"
        "XPos"                          "134"
        "YPos"                          "253"
        "ZPos"                          "20"
        "Wide"                          "10"
        "Tall"                          "5"
        "Visible"                       "1"
        "Enabled"                       "1"
        "image"                         "logos/jh/scoreboard/band_gap"
        "scaleImage"                    "1"
        "if_mvm"
        {
            "Visible"                   "0"
        }
    }
    "BlueTeamName"
    {
        "XPos"                          "14"
        "YPos"                          "222"
    }
    "BlueTeamPlayerCount"
    {
        "XPos"                          "14"
        "YPos"                          "237"
        "TextAlignment"                 "west"
    }
    "BlueTeamScore"
    {
        "XPos"                          "31"
        "YPos"                          "205"
    }
    "RedTeamName"
    {
        "XPos"                          "234"
        "YPos"                          "222"
    }
    "RedTeamPlayerCount"
    {
        "XPos"                          "228"
        "YPos"                          "237"
        "TextAlignment"                 "east"
    }
    "RedTeamScore"
    {
        "XPos"                          "176"
        "YPos"                          "205"
    }

    // MATCH, TOP RIGHT: as wide as the space beside the lists on 4:3
    "ServerLabel"
    {
        "XPos"                          "r328"
        "YPos"                          "8"
        "Wide"                          "316"
        "TextAlignment"                 "east"
    }
    "ServerLabelShadow"
    {
        "Wide"                          "319"
        "TextAlignment"                 "east"
        "XPos"                          "-1"
    }
    "MapName"
    {
        "XPos"                          "r328"
        "YPos"                          "19"
        "Wide"                          "316"
        "TextAlignment"                 "east"
    }
    "MapNameShadow"
    {
        "Wide"                          "319"
        "TextAlignment"                 "east"
        "XPos"                          "-1"
    }
    "MapTimeLabel"
    {
        "XPos"                          "-20"
        "TextAlignment"                 "east"
        "auto_wide_tocontents"          "0"
        "Pin_Corner_To_Sibling"         "PIN_TOPRIGHT"
        "Pin_To_Sibling_Corner"         "PIN_BOTTOMRIGHT"
    }
    "MapTimeLabelShadow"
    {
        "TextAlignment"                 "east"
        "XPos"                          "-1"
    }
    "TimeLeftLabel"
    {
        "XPos"                          "2"
        "YPos"                          "0"
        "TextAlignment"                 "east"
        "auto_wide_tocontents"          "0"
        "Pin_To_Sibling"                "TimeLeft"
        "Pin_Corner_To_Sibling"         "PIN_TOPRIGHT"
        "Pin_To_Sibling_Corner"         "PIN_TOPLEFT"
    }
    "TimeLeftLabelShadow"
    {
        "TextAlignment"                 "east"
        "XPos"                          "-1"
    }
    "TimeLeft"
    {
        "XPos"                          "0"
        "YPos"                          "10"
        "Pin_To_Sibling"                "MapName"
        "Pin_Corner_To_Sibling"         "PIN_TOPRIGHT"
        "Pin_To_Sibling_Corner"         "PIN_BOTTOMRIGHT"
    }

    // SPECTATORS, BOTTOM LEFT
    "Spectators"
    {
        "XPos"                          "8"
        "YPos"                          "463"
        "Wide"                          "293"
    }
    "SpectatorsShadow"
    {
        "Wide"                          "296"
    }
    "SpectatorsInQueue"
    {
        "YPos"                          "23"
        "TextAlignment"                 "east"
        "Pin_Corner_To_Sibling"         "PIN_TOPRIGHT"
        "Pin_To_Sibling_Corner"         "PIN_BOTTOMRIGHT"
    }
    "SpectatorsInQueueShadow"
    {
        "TextAlignment"                 "east"
        "XPos"                          "-1"
    }

    // YOUR STATS, BOTTOM RIGHT
    "LocalPlayerStatsPanel"
    {
        "Pin_To_Sibling"                "StatsBottom"
        "Pin_Corner_To_Sibling"         "PIN_BOTTOMRIGHT"
    }
}
