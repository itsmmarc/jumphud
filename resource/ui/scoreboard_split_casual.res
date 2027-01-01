// The scoreboard in Casual Mode, in the Left to Right layout (jh_scoreboard_split_on): what differs from scoreboard_casual_base.res.
// Loaded by scoreboard_casual.res. 640 wide is all there is on 4:3.
"Resource/UI/Scoreboard_Split_Casual.res"
{
    "BluePlayerList"
    {
        "XPos"                              "c-306"
        "YPos"                              "103"
        "Wide"                              "302"
    }
    "RedPlayerList"
    {
        "XPos"                              "c4"
        "YPos"                              "103"
        "Wide"                              "302"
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
    "StatsFade"
    {
        "Visible"                           "0"
    }

    // SCORES, ABOVE THE LISTS
    "ScoreBand"
    {
        "XPos"                              "c-309"
        "YPos"                              "57"
        "Wide"                              "618"
        "image"                             "logos/jh/scoreboard/band_split"
    }
    "BlueTeamName"
    {
        "XPos"                              "c-295"
        "YPos"                              "72"
    }
    "BlueTeamPlayerCount"
    {
        "XPos"                              "c-190"
        "YPos"                              "74"
        "TextAlignment"                     "center"
    }
    "BlueTeamScore"
    {
        "XPos"                              "c-122"
        "YPos"                              "50"
    }
    "RedTeamName"
    {
        "XPos"                              "c231"
        "YPos"                              "72"
    }
    "RedTeamPlayerCount"
    {
        "XPos"                              "c120"
        "YPos"                              "74"
        "TextAlignment"                     "center"
    }
    "RedTeamScore"
    {
        "XPos"                              "c22"
        "YPos"                              "50"
    }

    // MATCH, UNDER THE LISTS
    "ServerLabel"
    {
        "XPos"                              "c-304"
        "YPos"                              "319"
        "Wide"                              "364"
        "TextAlignment"                     "west"
    }
    "ServerLabelShadow"
    {
        "Wide"                              "367"
        "TextAlignment"                     "west"
        "XPos"                              "2"
    }
    "MapName"
    {
        "XPos"                              "c-304"
        "YPos"                              "330"
        "Wide"                              "364"
        "TextAlignment"                     "west"
    }
    "MapNameShadow"
    {
        "Wide"                              "367"
        "TextAlignment"                     "west"
        "XPos"                              "2"
    }
    "MapTimeLabel" // as wide as its text, as MapTime is pinned to its end
    {
        "XPos"                              "0"
        "YPos"                              "0"
        "TextAlignment"                     "west"
        "auto_wide_tocontents"              "1"
        "Pin_Corner_To_Sibling"             "PIN_TOPLEFT"
        "Pin_To_Sibling_Corner"             "PIN_BOTTOMLEFT"
    }
    "MapTimeLabelShadow"
    {
        "TextAlignment"                     "west"
        "XPos"                              "2"
    }
    "TimeLeftLabel"
    {
        "XPos"                              "0"
        "YPos"                              "10"
        "TextAlignment"                     "west"
        "auto_wide_tocontents"              "1"
        "Pin_To_Sibling"                    "MapName"
        "Pin_Corner_To_Sibling"             "PIN_TOPLEFT"
        "Pin_To_Sibling_Corner"             "PIN_BOTTOMLEFT"
    }
    "TimeLeftLabelShadow"
    {
        "TextAlignment"                     "west"
        "XPos"                              "2"
    }
    "TimeLeft"
    {
        "XPos"                              "2"
        "YPos"                              "0"
        "Pin_To_Sibling"                    "TimeLeftLabel"
        "Pin_Corner_To_Sibling"             "PIN_TOPLEFT"
        "Pin_To_Sibling_Corner"             "PIN_TOPRIGHT"
    }
    "Spectators"
    {
        "XPos"                              "c-304"
        "YPos"                              "384"
        "Wide"                              "364"
    }
    "SpectatorsShadow"
    {
        "Wide"                              "367"
    }
    "SpectatorsInQueue"
    {
        "XPos"                              "0"
        "YPos"                              "38"
        "TextAlignment"                     "west"
        "Pin_Corner_To_Sibling"             "PIN_TOPLEFT"
        "Pin_To_Sibling_Corner"             "PIN_BOTTOMLEFT"
    }
    "SpectatorsInQueueShadow"
    {
        "TextAlignment"                     "west"
        "XPos"                              "2"
    }

    // YOUR STATS, UNDER THE LISTS
    "HorizontalLine"
    {
        "XPos"                              "c72"
        "YPos"                              "355"
    }
    "LocalPlayerStatsPanel"
    {
        "XPos"                              "c72"
        "YPos"                              "319"
    }
}
