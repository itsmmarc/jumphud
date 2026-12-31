// The scoreboard in Jump Mode, and the base of Casual Mode's: scoreboard.res loads scoreboard_casual.res on top of it.
// The lists' columns, their order and their text colors are set in TF2's code.
"Resource/UI/Scoreboard_Base.res"
{
    "Scores"
    {
        "ControlName"                       "CTFClientScoreBoardDialog"
        "FieldName"                         "Scores"
        "XPos"                              "0"
        "YPos"                              "31"
        "Wide"                              "f0"
        "Tall"                              "480"
        "Visible"                           "1"
        "Enabled"                           "1"
        "medal_width"                       "0"
        "medal_column_width"                "4" // this makes space for the friend indicator
        "avatar_width"                      "28"
        "spacer"                            "8"    // at least ScrollBar.Wide (colors_scheme.res), or the scroll bar cuts off Ping
        "name_width"                        "118"
        "nemesis_width"                     "0"
        "class_width"                       "18"
        "score_width"                       "21"
        "ping_width"                        "20"
        "killstreak_width"                  "0"
        "killstreak_image_width"            "0"
    }

    // PLAYER LISTS: a linespacing under 16 cuts off the avatars, an avatar_width under 28 squashes them, and
    // a score_width of 0 still draws the scores. They start outside the screen, so the line under the headings reaches its edge
    "BluePlayerList"
    {
        "ControlName"                       "SectionedListPanel"
        "FieldName"                         "BluePlayerList"
        "XPos"                              "-4"
        "YPos"                              "6"
        "ZPos"                              "20"
        "Wide"                              "200"
        "Tall"                              "225"
        "Visible"                           "1"
        "Enabled"                           "1"
        "linespacing"                       "16"
        "linegap"                           "0"
        "BGColor_Override"                  "Blank"
        "SectionedScrollBar"
        {
            "Slider"
            {
            }
        }
    }
    "RedPlayerList"
    {
        "ControlName"                       "SectionedListPanel"
        "FieldName"                         "RedPlayerList"
        "XPos"                              "-4"
        "YPos"                              "234"
        "ZPos"                              "20"
        "Wide"                              "200"
        "Tall"                              "225"
        "Visible"                           "1"
        "Enabled"                           "1"
        "linespacing"                       "16"
        "linegap"                           "0"
        "BGColor_Override"                  "Blank"
    }

    // DARK FADES BEHIND THE TEXT (tools/make_scoreboard_textures.py)
    "ListsFade"    // starts to fade at 70% of its width, the lists' right edge
    {
        "ControlName"                       "ImagePanel"
        "FieldName"                         "ListsFade"
        "XPos"                              "0"
        "YPos"                              "0"
        "ZPos"                              "-5"
        "Wide"                              "280"
        "Tall"                              "480"
        "Visible"                           "1"
        "Enabled"                           "1"
        "image"                             "logos/jh/scoreboard/fade_left"
        "scaleImage"                        "1"
        "if_mvm"
        {
            "Visible"                       "0"
        }
    }
    "MatchFade"
    {
        "ControlName"                       "ImagePanel"
        "FieldName"                         "MatchFade"
        "XPos"                              "r400"
        "YPos"                              "0"
        "ZPos"                              "-5"
        "Wide"                              "400"
        "Tall"                              "230"
        "Visible"                           "1"
        "Enabled"                           "1"
        "image"                             "logos/jh/scoreboard/fade_corner_top"
        "scaleImage"                        "1"
        "if_mvm"
        {
            "Visible"                       "0"
        }
    }

    // MATCH, TOP RIGHT
    "ServerLabel"
    {
        "ControlName"                       "CExLabel"
        "FieldName"                         "ServerLabel"
        "XPos"                              "r432"
        "YPos"                              "8"
        "ZPos"                              "3"
        "Wide"                              "420"
        "Tall"                              "10"
        "Visible"                           "1"
        "Enabled"                           "1"
        "Font"                              "ScoreboardVerySmall"
        "FGColor"                           "Button_Panel_Heading"
        "LabelText"                         "%server%"
        "TextAlignment"                     "east"
        "if_mvm"
        {
            "XPos"                          "8"
            "YPos"                          "452"
            "TextAlignment"                 "west"
        }
    }
    "ServerLabelShadow"
    {
        "ControlName"                       "CExLabel"
        "FieldName"                         "ServerLabelShadow"
        "XPos"                              "-1"
        "YPos"                              "-1"
        "ZPos"                              "2"
        "Wide"                              "420"
        "Tall"                              "10"
        "Visible"                           "1"
        "Enabled"                           "1"
        "Font"                              "ScoreboardVerySmall_Shadow"
        "FGColor"                           "Main_Shadow"
        "LabelText"                         "%server%"
        "TextAlignment"                     "east"
        "Pin_To_Sibling"                    "ServerLabel"
        "if_mvm"
        {
            "TextAlignment"                 "west"
        }
    }
    "MapName"
    {
        "ControlName"                       "CExLabel"
        "FieldName"                         "MapName"
        "XPos"                              "r432"
        "YPos"                              "17"
        "ZPos"                              "3"
        "Wide"                              "420"
        "Tall"                              "40"
        "Visible"                           "1"
        "Enabled"                           "1"
        "Font"                              "m0refont40"
        "FGColor"                           "Button_Icon"
        "LabelText"                         "%mapname%"
        "TextAlignment"                     "east"
        "if_mvm"
        {
            "Visible"                       "0"
        }
    }
    "MapNameShadow"
    {
        "ControlName"                       "CExLabel"
        "FieldName"                         "MapNameShadow"
        "XPos"                              "-1"
        "YPos"                              "-1"
        "ZPos"                              "2"
        "Wide"                              "420"
        "Tall"                              "40"
        "Visible"                           "1"
        "Enabled"                           "1"
        "Font"                              "m0refont40_Shadow"
        "FGColor"                           "Main_Shadow"
        "LabelText"                         "%mapname%"
        "TextAlignment"                     "east"
        "Pin_To_Sibling"                    "MapName"
        "if_mvm"
        {
            "Visible"                       "0"
        }
    }
    "MapTimeLabel"
    {
        "ControlName"                       "CExLabel"
        "FieldName"                         "MapTimeLabel"
        "XPos"                              "-20"    // leaves room for MapTime
        "YPos"                              "0"
        "ZPos"                              "3"
        "Wide"                              "100"
        "Tall"                              "10"
        "Visible"                           "1"
        "Enabled"                           "1"
        "Font"                              "ScoreboardVerySmall"
        "FGColor"                           "Button_Panel_Heading"
        "LabelText"                         "Map uptime:"
        "TextAlignment"                     "east"
        "Pin_To_Sibling"                    "MapName"
        "Pin_Corner_To_Sibling"             "PIN_TOPRIGHT"
        "Pin_To_Sibling_Corner"             "PIN_BOTTOMRIGHT"
        "if_mvm"
        {
            "Visible"                       "0"
        }
    }
    "MapTimeLabelShadow"
    {
        "ControlName"                       "CExLabel"
        "FieldName"                         "MapTimeLabelShadow"
        "XPos"                              "-1"
        "YPos"                              "-1"
        "ZPos"                              "2"
        "Wide"                              "100"
        "Tall"                              "10"
        "Visible"                           "1"
        "Enabled"                           "1"
        "Font"                              "ScoreboardVerySmall_Shadow"
        "FGColor"                           "Main_Shadow"
        "LabelText"                         "Map uptime:"
        "TextAlignment"                     "east"
        "Pin_To_Sibling"                    "MapTimeLabel"
        "if_mvm"
        {
            "Visible"                       "0"
        }
    }
    "MapTime"    // HH:MM, drawn by materials/speedo/time/math.vmt; its digits end where the text above does
    {
        "ControlName"                       "EditablePanel"
        "FieldName"                         "MapTime"
        "XPos"                              "42"
        "YPos"                              "-1"
        "ZPos"                              "3"
        "Wide"                              "40"
        "Tall"                              "7"
        "Visible"                           "1"
        "Enabled"                           "1"
        "Pin_To_Sibling"                    "MapTimeLabel"
        "Pin_Corner_To_Sibling"             "PIN_BOTTOMRIGHT"
        "Pin_To_Sibling_Corner"             "PIN_BOTTOMRIGHT"
        "d_l"
        {
            "ControlName"                   "CTFImagePanel"
            "FieldName"                     "d_l"
            "XPos"                          "0"
            "YPos"                          "0"
            "Wide"                          "30"
            "Tall"                          "f0"
            "Visible"                       "1"
            "Enabled"                       "1"
            "ProportionalToParent"          "1"
            "image"                         "../speedo/time/d_l"
        }
        "Colon"
        {
            "ControlName"                   "CExLabel"
            "FieldName"                     "Colon"
            "XPos"                          "8"
            "YPos"                          "0"
            "Wide"                          "2"
            "Tall"                          "6"     // under f0, to raise the dots to the digits' baseline
            "Visible"                       "1"
            "Enabled"                       "1"
            "ProportionalToParent"          "1"
            "Font"                          "ScoreboardVerySmall"
            "FGColor"                       "White"
            "LabelText"                     ":"
            "TextAlignment"                 "center"
        }
        "d_r"
        {
            "ControlName"                   "CTFImagePanel"
            "FieldName"                     "d_r"
            "XPos"                          "10"
            "YPos"                          "0"
            "Wide"                          "30"
            "Tall"                          "f0"
            "Visible"                       "1"
            "Enabled"                       "1"
            "ProportionalToParent"          "1"
            "image"                         "../speedo/time/d_r"
        }
        "if_mvm"
        {
            "Visible"                       "0"
        }
    }
    "TimeLeft"
    {
        "ControlName"                       "CExLabel"
        "FieldName"                         "TimeLeft"
        "XPos"                              "0"
        "YPos"                              "10"
        "ZPos"                              "3"
        "Wide"                              "200"
        "Tall"                              "10"
        "Visible"                           "1"
        "Enabled"                           "1"
        "Font"                              "ScoreboardVerySmall"
        "FGColor"                           "Button_Icon"
        "LabelText"                         "%servertime%"
        "TextAlignment"                     "east"
        "auto_wide_tocontents"              "1"
        "Pin_To_Sibling"                    "MapName"
        "Pin_Corner_To_Sibling"             "PIN_TOPRIGHT"
        "Pin_To_Sibling_Corner"             "PIN_BOTTOMRIGHT"
        "if_mvm"
        {
            "Visible"                       "0"
        }
    }
    "TimeLeftShadow"
    {
        "ControlName"                       "CExLabel"
        "FieldName"                         "TimeLeftShadow"
        "XPos"                              "-1"
        "YPos"                              "-1"
        "ZPos"                              "2"
        "Wide"                              "200"
        "Tall"                              "10"
        "Visible"                           "1"
        "Enabled"                           "1"
        "Font"                              "ScoreboardVerySmall_Shadow"
        "FGColor"                           "Main_Shadow"
        "LabelText"                         "%servertime%"
        "TextAlignment"                     "east"
        "auto_wide_tocontents"              "1"
        "Pin_To_Sibling"                    "TimeLeft"
        "if_mvm"
        {
            "Visible"                       "0"
        }
    }
    "TimeLeftLabel"
    {
        "ControlName"                       "CExLabel"
        "FieldName"                         "TimeLeftLabel"
        "XPos"                              "2"
        "YPos"                              "0"
        "ZPos"                              "3"
        "Wide"                              "60"
        "Tall"                              "10"
        "Visible"                           "1"
        "Enabled"                           "1"
        "Font"                              "ScoreboardVerySmall"
        "FGColor"                           "Button_Panel_Heading"
        "LabelText"                         "Time left:"
        "TextAlignment"                     "east"
        "Pin_To_Sibling"                    "TimeLeft"
        "Pin_Corner_To_Sibling"             "PIN_TOPRIGHT"
        "Pin_To_Sibling_Corner"             "PIN_TOPLEFT"
        "if_mvm"
        {
            "Visible"                       "0"
        }
    }
    "TimeLeftLabelShadow"
    {
        "ControlName"                       "CExLabel"
        "FieldName"                         "TimeLeftLabelShadow"
        "XPos"                              "-1"
        "YPos"                              "-1"
        "ZPos"                              "2"
        "Wide"                              "60"
        "Tall"                              "10"
        "Visible"                           "1"
        "Enabled"                           "1"
        "Font"                              "ScoreboardVerySmall_Shadow"
        "FGColor"                           "Main_Shadow"
        "LabelText"                         "Time left:"
        "TextAlignment"                     "east"
        "Pin_To_Sibling"                    "TimeLeftLabel"
        "if_mvm"
        {
            "Visible"                       "0"
        }
    }
    "SpectatorsInQueue"
    {
        "ControlName"                       "CExLabel"
        "FieldName"                         "SpectatorsInQueue"
        "XPos"                              "0"
        "YPos"                              "23"
        "ZPos"                              "3"
        "Wide"                              "316"
        "Tall"                              "10"
        "Visible"                           "1"
        "Enabled"                           "1"
        "Font"                              "ScoreboardVerySmall"
        "FGColor"                           "Button_Panel_Heading"
        "LabelText"                         "%waitingtoplay%"
        "TextAlignment"                     "east"
        "Pin_To_Sibling"                    "MapName"
        "Pin_Corner_To_Sibling"             "PIN_TOPRIGHT"
        "Pin_To_Sibling_Corner"             "PIN_BOTTOMRIGHT"
        "if_mvm"
        {
            "Visible"                       "0"
        }
    }
    "SpectatorsInQueueShadow"
    {
        "ControlName"                       "CExLabel"
        "FieldName"                         "SpectatorsInQueueShadow"
        "XPos"                              "-1"
        "YPos"                              "-1"
        "ZPos"                              "2"
        "Wide"                              "316"
        "Tall"                              "10"
        "Visible"                           "1"
        "Enabled"                           "1"
        "Font"                              "ScoreboardVerySmall_Shadow"
        "FGColor"                           "Main_Shadow"
        "LabelText"                         "%waitingtoplay%"
        "TextAlignment"                     "east"
        "Pin_To_Sibling"                    "SpectatorsInQueue"
        "if_mvm"
        {
            "Visible"                       "0"
        }
    }

    // SPECTATORS, UNDER THE LISTS
    "Spectators"
    {
        "ControlName"                       "CExLabel"
        "FieldName"                         "Spectators"
        "XPos"                              "8"
        "YPos"                              "463"
        "ZPos"                              "3"
        "Wide"                              "185"
        "Tall"                              "10"
        "Visible"                           "1"
        "Enabled"                           "1"
        "Font"                              "ScoreboardVerySmall"
        "FGColor"                           "Button_Panel_Heading"
        "LabelText"                         "%spectators%"
        "TextAlignment"                     "west"
    }
    "SpectatorsShadow"
    {
        "ControlName"                       "CExLabel"
        "FieldName"                         "SpectatorsShadow"
        "XPos"                              "-1"
        "YPos"                              "-1"
        "ZPos"                              "2"
        "Wide"                              "185"
        "Tall"                              "10"
        "Visible"                           "1"
        "Enabled"                           "1"
        "Font"                              "ScoreboardVerySmall_Shadow"
        "FGColor"                           "Main_Shadow"
        "LabelText"                         "%spectators%"
        "TextAlignment"                     "west"
        "Pin_To_Sibling"                    "Spectators"
    }

    // CASUAL MODE ONLY (scoreboard_casual.res). Hidden here, as TF2 keeps a panel it made after its block is gone
    "ScoreBand"
    {
        "ControlName"                       "ImagePanel"
        "FieldName"                         "ScoreBand"
        "Visible"                           "0"
    }
    "StatsFade"
    {
        "ControlName"                       "ImagePanel"
        "FieldName"                         "StatsFade"
        "Visible"                           "0"
    }
    "BlueTeamName"
    {
        "ControlName"                       "CExLabel"
        "FieldName"                         "BlueTeamName"
        "Visible"                           "0"
    }
    "BlueTeamScore"
    {
        "ControlName"                       "CExLabel"
        "FieldName"                         "BlueTeamScore"
        "Visible"                           "0"
    }
    "RedTeamName"
    {
        "ControlName"                       "CExLabel"
        "FieldName"                         "RedTeamName"
        "Visible"                           "0"
    }
    "RedTeamScore"
    {
        "ControlName"                       "CExLabel"
        "FieldName"                         "RedTeamScore"
        "Visible"                           "0"
    }
    "HorizontalLine"
    {
        "ControlName"                       "ImagePanel"
        "FieldName"                         "HorizontalLine"
        "XPos"                              "0"
        "YPos"                              "0"
        "ZPos"                              "4"
        "Wide"                              "0"
        "Tall"                              "2"
        "Visible"                           "0"
        "Enabled"                           "1"
    }
    "LocalPlayerStatsPanel"
    {
        "ControlName"                       "EditablePanel"
        "FieldName"                         "LocalPlayerStatsPanel"
        "XPos"                              "0"
        "YPos"                              "0"
        "ZPos"                              "3"
        "Wide"                              "0"
        "Tall"                              "0"
        "Visible"                           "1"
        "Enabled"                           "1"
    }

    // DUEL
    "LocalPlayerDuelStatsPanel"
    {
        "ControlName"           "EditablePanel"
        "FieldName"             "LocalPlayerDuelStatsPanel"
        "XPos"                  "r428"
        "YPos"                  "412"
        "ZPos"                  "3"
        "Wide"                  "500"
        "Tall"                  "50"
        "Visible"               "1"
        "Enabled"               "1"
        "DuelingLabel"
        {
            "ControlName"                   "CExLabel"
            "FieldName"                     "DuelingLabel"
            "Font"                          "m0refont12"
            "LabelText"                     "#TF_ScoreBoard_Dueling"
            "TextAlignment"                 "center"
            "XPos"                          "cs-0.5"
            "YPos"                          "5"
            "ZPos"                          "3"
            "Wide"                          "50"
            "Tall"                          "10"
            "Visible"                       "1"
            "Enabled"                       "1"
            "AllCaps"                       "1"
            "ProportionalToParent"          "1"
        }
        "DuelingIcon"
        {
            "ControlName"                   "ImagePanel"
            "FieldName"                     "DuelingIcon"
            "XPos"                          "cs-0.5"
            "YPos"                          "13"
            "ZPos"                          "2"
            "Wide"                          "32"
            "Tall"                          "32"
            "Visible"                       "1"
            "Enabled"                       "1"
            "Image"                         "../backpack/player/items/crafting/icon_dueling"
            "ScaleImage"                    "1"
            "ProportionalToParent"          "1"
        }
        "LocalPlayerData"
        {
            "ControlName"                   "EditablePanel"
            "FieldName"                     "LocalPlayerData"
            "XPos"                          "0"
            "YPos"                          "-1"
            "Wide"                          "200"
            "Tall"                          "50"
            "Visible"                       "1"
            "Enabled"                       "1"
            "Pin_To_Sibling"                "DuelingLabel"
            "Pin_Corner_To_Sibling"         "PIN_TOPRIGHT"
            "Pin_To_Sibling_Corner"         "PIN_TOPLEFT"
            "AvatarBGPanel"
            {
                "ControlName"                   "EditablePanel"
                "FieldName"                     "AvatarBGPanel"
                "XPos"                          "rs1"
                "YPos"                          "0"
                "ZPos"                          "-1"
                "Wide"                          "36"
                "Tall"                          "36"
                "Visible"                       "1"
                "PaintBackground"               "1"
                "PaintBackgroundType"           "0"
                "BGColor_Override"              "TransparentLightBlack"
                "ProportionalToParent"          "1"
            }
            "AvatarImage"
            {
                "ControlName"           "CAvatarImagePanel"
                "FieldName"             "AvatarImage"
                "XPos"                  "-2"
                "YPos"                  "-2"
                "ZPos"                  "0"
                "Wide"                  "32"
                "Tall"                  "32"
                "Visible"               "1"
                "Enabled"               "1"
                "Image"                 ""
                "ScaleImage"            "1"
                "color_outline"         "Blank"
                "Pin_To_Sibling"        "AvatarBGPanel"
            }
            "AvatarTextLabel"
            {
                "ControlName"                   "CExLabel"
                "FieldName"                     "AvatarTextLabel"
                "FGColor"                       "White"
                "XPos"                          "5"
                "YPos"                          "3"
                "ZPos"                          "2"
                "Wide"                          "100"
                "Tall"                          "15"
                "Visible"                       "1"
                "Enabled"                       "1"
                "LabelText"                     "%playername%"
                "TextAlignment"                 "east"
                "Font"                          "m0refont14"
                "Pin_To_Sibling"                "AvatarImage"
                "Pin_Corner_To_Sibling"         "PIN_TOPRIGHT"
                "Pin_To_Sibling_Corner"         "PIN_TOPLEFT"
            }
            "Score"
            {
                "ControlName"                   "CExLabel"
                "FieldName"                     "Score"
                "LabelText"                     "%score%"
                "TextAlignment"                 "east"
                "XPos"                          "5"
                "YPos"                          "0"
                "ZPos"                          "3"
                "Wide"                          "100"
                "Tall"                          "20"
                "Visible"                       "1"
                "Enabled"                       "1"
                "Font"                          "m0refont20"
                "Pin_To_Sibling"                "AvatarImage"
                "Pin_Corner_To_Sibling"         "PIN_BOTTOMRIGHT"
                "Pin_To_Sibling_Corner"         "PIN_BOTTOMLEFT"
            }
        }
        "OpponentData"
        {
            "ControlName"                   "EditablePanel"
            "FieldName"                     "OpponentData"
            "XPos"                          "0"
            "YPos"                          "-1"
            "Wide"                          "200"
            "Tall"                          "50"
            "Visible"                       "1"
            "Enabled"                       "1"
            "Pin_To_Sibling"                "DuelingLabel"
            "Pin_Corner_To_Sibling"         "PIN_TOPLEFT"
            "Pin_To_Sibling_Corner"         "PIN_TOPRIGHT"
            "AvatarBGPanel"
            {
                "ControlName"                   "EditablePanel"
                "FieldName"                     "AvatarBGPanel"
                "XPos"                          "0"
                "YPos"                          "0"
                "ZPos"                          "-1"
                "Wide"                          "36"
                "Tall"                          "36"
                "Visible"                       "1"
                "PaintBackground"               "1"
                "PaintBackgroundType"           "0"
                "BGColor_Override"              "TransparentLightBlack"
                "ProportionalToParent"          "1"
            }
            "AvatarImage"
            {
                "ControlName"           "CAvatarImagePanel"
                "FieldName"             "AvatarImage"
                "XPos"                  "-2"
                "YPos"                  "-2"
                "ZPos"                  "0"
                "Wide"                  "32"
                "Tall"                  "32"
                "Visible"               "1"
                "Enabled"               "1"
                "Image"                 ""
                "ScaleImage"            "1"
                "color_outline"         "Blank"
                "Pin_To_Sibling"        "AvatarBGPanel"
            }
            "AvatarTextLabel"
            {
                "ControlName"                   "CExLabel"
                "FieldName"                     "AvatarTextLabel"
                "FGColor"                       "White"
                "XPos"                          "5"
                "YPos"                          "3"
                "ZPos"                          "2"
                "Wide"                          "100"
                "Tall"                          "15"
                "Visible"                       "1"
                "Enabled"                       "1"
                "LabelText"                     "%playername%"
                "TextAlignment"                 "west"
                "Font"                          "m0refont14"
                "Pin_To_Sibling"                "AvatarImage"
                "Pin_Corner_To_Sibling"         "PIN_TOPLEFT"
                "Pin_To_Sibling_Corner"         "PIN_TOPRIGHT"
            }
            "Score"
            {
                "ControlName"                   "CExLabel"
                "FieldName"                     "Score"
                "LabelText"                     "%score%"
                "TextAlignment"                 "west"
                "XPos"                          "5"
                "YPos"                          "0"
                "ZPos"                          "3"
                "Wide"                          "100"
                "Tall"                          "20"
                "Visible"                       "1"
                "Enabled"                       "1"
                "Font"                          "m0refont20"
                "Pin_To_Sibling"                "AvatarImage"
                "Pin_Corner_To_Sibling"         "PIN_BOTTOMLEFT"
                "Pin_To_Sibling_Corner"         "PIN_BOTTOMRIGHT"
            }
        }
    }

    // MVM (mvmscoreboard.res)
    "MvMScoreboard"
    {
        "ControlName"           "CTFHudMannVsMachineScoreboard"
        "FieldName"             "MvMScoreboard"
        "XPos"                  "0"
        "YPos"                  "0"
        "ZPos"                  "10"
        "Wide"                  "f0"
        "Tall"                  "480"
        "Visible"               "0"
        "Enabled"               "1"
        "verbose"               "1"
        "if_mvm"
        {
            "Visible"           "1"
        }
    }

    // UNUSED STOCK PANELS
    "MainBG"
    {
        "ControlName"                       "EditablePanel"
        "FieldName"                         "MainBG"
        "XPos"                              "9999"
        "YPos"                              "9999"
        "Wide"                              "0"
        "Tall"                              "0"
        "Visible"                           "0"
    }
    "BlueTeamImage"
    {
        "ControlName"                       "ImagePanel"
        "FieldName"                         "BlueTeamImage"
        "XPos"                              "9999"
        "YPos"                              "9999"
        "Wide"                              "0"
        "Tall"                              "0"
        "Visible"                           "0"
    }
    "BlueLeaderAvatar"
    {
        "ControlName"                       "CAvatarImagePanel"
        "FieldName"                         "BlueLeaderAvatar"
        "XPos"                              "9999"
        "YPos"                              "9999"
        "Wide"                              "0"
        "Tall"                              "0"
        "Visible"                           "0"
    }
    "BlueLeaderAvatarBG"
    {
        "ControlName"                       "EditablePanel"
        "FieldName"                         "BlueLeaderAvatarBG"
        "XPos"                              "9999"
        "YPos"                              "9999"
        "Wide"                              "0"
        "Tall"                              "0"
        "Visible"                           "0"
    }
    "RedTeamImage"
    {
        "ControlName"                       "ImagePanel"
        "FieldName"                         "RedTeamImage"
        "XPos"                              "9999"
        "YPos"                              "9999"
        "Wide"                              "0"
        "Tall"                              "0"
        "Visible"                           "0"
    }
    "RedLeaderAvatar"
    {
        "ControlName"                       "CAvatarImagePanel"
        "FieldName"                         "RedLeaderAvatar"
        "XPos"                              "9999"
        "YPos"                              "9999"
        "Wide"                              "0"
        "Tall"                              "0"
        "Visible"                           "0"
    }
    "RedLeaderAvatarBG"
    {
        "ControlName"                       "EditablePanel"
        "FieldName"                         "RedLeaderAvatarBG"
        "XPos"                              "9999"
        "YPos"                              "9999"
        "Wide"                              "0"
        "Tall"                              "0"
        "Visible"                           "0"
    }
    "BlueTeamScoreDropshadow"
    {
        "ControlName"                       "CExLabel"
        "FieldName"                         "BlueTeamScoreDropshadow"
        "XPos"                              "9999"
        "YPos"                              "9999"
        "Wide"                              "0"
        "Tall"                              "0"
        "Visible"                           "0"
    }
    "RedTeamScoreDropshadow"
    {
        "ControlName"                       "CExLabel"
        "FieldName"                         "RedTeamScoreDropshadow"
        "XPos"                              "9999"
        "YPos"                              "9999"
        "Wide"                              "0"
        "Tall"                              "0"
        "Visible"                           "0"
    }
    "TimerBG"
    {
        "ControlName"                       "EditablePanel"
        "FieldName"                         "TimerBG"
        "XPos"                              "9999"
        "YPos"                              "9999"
        "Wide"                              "0"
        "Tall"                              "0"
        "Visible"                           "0"
    }
    "ServerTimeLeftInsetBG"
    {
        "ControlName"                       "EditablePanel"
        "FieldName"                         "ServerTimeLeftInsetBG"
        "XPos"                              "9999"
        "YPos"                              "9999"
        "Wide"                              "0"
        "Tall"                              "0"
        "Visible"                           "0"
    }
    "ServerTimeLeftLabel"
    {
        "ControlName"                       "CExLabel"
        "FieldName"                         "ServerTimeLeftLabel"
        "XPos"                              "9999"
        "YPos"                              "9999"
        "Wide"                              "0"
        "Tall"                              "0"
        "Visible"                           "0"
    }
    "ServerTimeLeftValue"
    {
        "ControlName"                       "CExLabel"
        "FieldName"                         "ServerTimeLeftValue"
        "XPos"                              "9999"
        "YPos"                              "9999"
        "Wide"                              "0"
        "Tall"                              "0"
        "Visible"                           "0"
    }
    "ClassImage"
    {
        "ControlName"                       "ImagePanel"
        "FieldName"                         "ClassImage"
        "XPos"                              "9999"
        "YPos"                              "9999"
        "Wide"                              "0"
        "Tall"                              "0"
        "Visible"                           "0"
    }
    "VerticalLine"
    {
        "ControlName"                       "ImagePanel"
        "FieldName"                         "VerticalLine"
        "XPos"                              "9999"
        "YPos"                              "9999"
        "Wide"                              "0"
        "Tall"                              "0"
        "Visible"                           "0"
    }
    "classmodelpanel"
    {
        "ControlName"                       "CTFPlayerModelPanel"
        "FieldName"                         "classmodelpanel"
        "XPos"                              "9999"
        "YPos"                              "9999"
        "Wide"                              "0"
        "Tall"                              "0"
        "Visible"                           "0"
    }
    "PlayerNameBG"
    {
        "ControlName"                       "EditablePanel"
        "FieldName"                         "PlayerNameBG"
        "XPos"                              "9999"
        "YPos"                              "9999"
        "Wide"                              "0"
        "Tall"                              "0"
        "Visible"                           "0"
    }
    "PlayerNameLabel"
    {
        "ControlName"                       "CExLabel"
        "FieldName"                         "PlayerNameLabel"
        "XPos"                              "9999"
        "YPos"                              "9999"
        "Wide"                              "0"
        "Tall"                              "0"
        "Visible"                           "0"
    }
    "ServerLabelNew"
    {
        "ControlName"                       "CExLabel"
        "FieldName"                         "ServerLabelNew"
        "XPos"                              "9999"
        "YPos"                              "9999"
        "Wide"                              "0"
        "Tall"                              "0"
        "Visible"                           "0"
    }
    "PlayerScoreLabel"
    {
        "ControlName"                       "CExLabel"
        "FieldName"                         "PlayerScoreLabel"
        "XPos"                              "9999"
        "YPos"                              "9999"
        "Wide"                              "0"
        "Tall"                              "0"
        "Visible"                           "0"
    }
}
