"Scheme"
{
    "Colors"
    {
        // Itsame Custom Colors
        "Highlight_Color_Bright"                        "178 216 95 255"    // shows 179 217 95: the HUD Settings menu's selected text (Toggle_Button_Icon_On)
        "Highlight_Color_Mid"                           "144 185 62 255"    // shows 145 186 60: its lit face (Menu_Check_Lit)
        "Highlight_Color_Dark"                          "61 75 37 255"      // shows 59 74 32: its flat hover face (Menu_Hover_Background), behind light text
        "ScrollBar"                                     "255 255 255 50"
        "CustomizationOptionBG"                         "104 101 100 255"
        // Tile buttons and toggle buttons (the mockups' Dev Keys theme; first used by the main menu hotbar)
        // TF2 draws a flat colour (a fill, a border line, text) as if it were gamma 2.2 and shows it with the sRGB curve, so dark
        // colours come out darker: 31 shows as 25, 40 as 35. Textures aren't affected. Opaque colours here are raised to make up
        // for it, and each comment gives the colour that shows (the mockup's). Work them out with tools/menu_kit.py vgui_color().
        "Button_Panel_Background"                       "36 37 33 255"      // shows 31 32 27: panel behind a button grid, under the tile texture
        "Button_Panel_Rim"                              "46 47 41 255"      // shows 42 43 36: an Inset Well panel's rim (the hotbar, the pause menu window), a shade lighter than its well (Button_Panel_Background). Its lines are textures (Button_Panel_Rim_Frame)
        "Button_Panel_Heading"                          "180 182 164 255"   // shows 181 183 165: a heading or a setting's label
        "Button_Icon"                                   "229 228 214 255"   // shows 230 229 215: icon on a button with no on/off state
        "Button_Hover_Text"                             "235 234 220 255"   // shows 236 235 221: click button text while hovered or pressed
        "Button_Press_Background"                       "0 0 0 120"         // click button background while pressed
        "Button_Panel_Divider"                          "71 73 62 255"      // shows 69 71 60: line between a panel's groups
        "Button_Popover_Background"                     "46 47 41 255"      // shows 42 43 36: behind a dropdown's list
        "Toggle_Button_Edge"                            "24 25 22 255"      // shows 17 18 14: grid edges between and around the buttons
        "Toggle_Button_Off"                             "59 61 51 255"      // shows 56 58 48: button face, off
        "Toggle_Button_On"                              "40 41 35 255"      // shows 35 36 30: button face, on (pressed in)
        "Toggle_Button_On1"                             "30 31 27 255"      // shows 24 25 20: a cvar toggle's pressed face, band 1 of 4 from the top (the key_down gradient)
        "Toggle_Button_On2"                             "33 34 29 255"      // shows 27 28 23: a cvar toggle's pressed face, band 2 of 4 from the top (the key_down gradient)
        "Toggle_Button_On3"                             "35 36 32 255"      // shows 30 31 26: a cvar toggle's pressed face, band 3 of 4 from the top (the key_down gradient)
        "Toggle_Button_On4"                             "38 39 35 255"      // shows 33 34 29: a cvar toggle's pressed face, band 4 of 4 from the top (the key_down gradient)
        "Toggle_Button_Bevel"                           "102 104 94 255"    // shows 102 104 94: a key's top highlight: the mockup's white 16% over the key, opaque since TF2 blends in linear light
        "Toggle_Button_Shine"                           "255 255 255 7"     // soft glow on an off button
        "Toggle_Button_Shadow"                          "0 0 0 230"         // inner shadow on an on button
        "Toggle_Button_Lamp_Off"                        "43 45 39 255"      // shows 39 41 34: an unlit lamp
        "Toggle_Button_Lamp_On"                         "142 194 36 255"    // shows 143 195 31: a lit lamp, a selected tile's frame
        "Toggle_Button_Icon_Off"                        "230 229 215 102"
        "Toggle_Button_Icon_On"                         "178 216 95 255"    // shows 179 217 95: selected text
        // Settings menus in the same style (first used by the HUD Settings menu). They also use the colours above:
        // Button_Panel_Background (menu), Button_Popover_Background (popover), Button_Panel_Divider (line), Button_Icon (text),
        // Button_Panel_Heading (label), Toggle_Button_Edge (edge), Toggle_Button_Lamp_On (lamp), Toggle_Button_Icon_On (selected text)
        "Menu_Section_Background"                       "44 45 39 255"      // shows 40 41 34: an open section, behind its settings
        "Menu_Control"                                  "139 142 124 255"   // shows 140 143 125: an unticked checkbox's outline, a colour control's outline, a tag's outline
        "Menu_Check_Off"                                "28 29 25 255"      // shows 22 23 18: inside an unticked checkbox
        "Menu_Lit_Text"                                 "29 32 21 255"      // shows 23 26 13: text and ticks on a lit key
        "Menu_Danger_Face"                              "96 61 53 255"      // shows 96 59 50: a hovered danger key's face, flat (the middle of --danger), where its text has to show over it
        "Menu_Hover_Face"                               "77 87 58 255"      // shows 76 86 55: a hovered key's face, flat (the middle of --key-hover), for stock controls that can't show its gradient
        "Menu_Popover_Dim"                              "0 0 0 77"          // over everything behind an open popover that a click closes: shows like black 15% (TF2 blends in linear light, 1-(1-0.15)^2.2)
        "Menu_Check_Shadow"                             "0 0 0 110"         // an unticked checkbox's top inner shadow (the mockup's --sunken)
        "Menu_Check_Lit"                                "144 185 62 255"    // shows 145 186 60: a ticked checkbox's face (--lit), under its bands
        "Menu_Check_Lit1"                               "157 198 74 255"    // shows 158 199 72: its bands, top to bottom: steps of the gradient
        "Menu_Check_Lit2"                               "149 189 66 255"    // shows 150 190 64
        "Menu_Check_Lit3"                               "139 180 59 255"    // shows 140 181 56
        "Menu_Check_Lit4"                               "131 171 51 255"    // shows 132 172 48
        "Menu_Check_Glow1"                              "142 194 36 8"      // a ticked checkbox's glow, ring 1 (nearest) to 4: they stack, so it fades out
        "Menu_Check_Glow2"                              "142 194 36 6"
        "Menu_Check_Glow3"                              "142 194 36 3"
        "Menu_Check_Glow4"                              "142 194 36 2"
        "Menu_On_Hover"                                 "232 247 195 255"   // shows 233 247 196: text on a flat hover face (the notification tag)
        "Menu_Hover_Background"                         "61 75 37 255"      // shows 59 74 32: a flat hover face (the notification tag)
        "Menu_Danger"                                   "223 111 95 255"    // shows 224 112 95: the Linux stripe, a danger key's hover outline
        // Thin border lines (borders_scheme.res). Highlights and shadows are worked out over what they're drawn on, since TF2
        // blends see-through colours in linear light
        "Menu_Key_Dark"                                 "43 45 39 255"      // shows 39 41 34: a key's bottom shadow line: black 30% over the key
        "Menu_Hover_Bevel"                              "108 111 98 255"    // shows 108 111 98: a hovered key's top highlight
        "Menu_Hover_Edge"                               "168 213 75 255"    // shows 169 214 74: a hovered button's or colour control's outline
        "Menu_Danger_Bevel"                             "115 97 89 255"     // shows 116 97 89: a hovered danger key's top highlight
        "Menu_Tile_Hover"                               "93 123 30 255"     // shows 93 124 24: a hovered tile's frame: the lamp at 60% over the edge
        "Menu_Lit_Bevel"                                "199 223 147 255"   // shows 200 224 148: a lit key's top highlight: white 40%
        "Menu_Lit_Dark"                                 "89 117 36 255"     // shows 89 118 31: a lit key's bottom shadow line
        "Menu_Header_Shine"                             "77 79 71 255"      // shows 76 78 69: the menu header's top highlight: white 10%
        "Menu_Section_Shine"                            "75 77 68 255"      // shows 73 75 66: a section header's highlight: white 10%
        "Menu_Grid_Frame_Dark"                          "29 30 26 255"      // shows 23 24 19: the gaps between the menu's background tiles: a dark line,
        "Menu_Grid_Frame_Light"                         "46 47 42 255"      // shows 42 43 38: then a light one
        "Menu_Grid_Section_Dark"                        "37 38 33 255"      // shows 32 33 27: the same, fainter, on an open section's larger tiles
        "Menu_Grid_Section_Light"                       "49 50 44 255"      // shows 45 46 40:
        "Menu_Swatch_Shine"                             "255 255 255 70"    // a colour control's top highlight, over any colour
        "Menu_Swatch_Shade"                             "0 0 0 60"          // its bottom shading, a line each
        "Menu_Swatch_Shade2"                            "0 0 0 35"
        "Menu_Swatch_Shade3"                            "0 0 0 15"
        // ==================================================================================
        // COLOR CUSTOMIZATION
        // ==================================================================================
        // HEALTH
        // ----------------------------------------------------------------------------------
        "Health_Numbers"                                "255 255 255 255"
        "Health_Buff"                                   "56 228 176 255"
        "Health_Shadow_Buff"                            "56 228 176 255"
        "Health_Buff_Target"                            "56 228 176 255"
        "Health_Buff_Spectator"                         "56 228 176 255"
        "Health_Buff_Killer"                            "56 228 176 255"
        "Health_Hurt"                                   "228 56 56 255"
        "Health_Shadow_Hurt"                            "255 0 0 200"
        "Health_Hurt_Target"                            "255 255 255 255"
        "Health_Hurt_Spectator"                         "255 0 0 200"
        "Health_Hurt_Killer"                            "255 0 0 200"
        // ----------------------------------------------------------------------------------
        // AMMO
        // ----------------------------------------------------------------------------------
        "Ammo_In_Clip"                                  "255 255 255 255"
        "Ammo_In_Reserve"                               "255 255 255 255"
        "Ammo_In_Clip_Low"                              "255 0 0 200"
        "Ammo_In_Clip_Shadow_Low"                       "255 0 0 200"
        "Ammo_In_Reserve_Low"                           "255 0 0 200"
        "Ammo_In_Reserve_Shadow_Low"                    "255 0 0 200"
        // ----------------------------------------------------------------------------------
        // UBER
        // ----------------------------------------------------------------------------------
        "Ubercharge"                                    "255 255 255 255"
        "Ubercharge_Full"                               "248 98 173 255"
        "Ubercharge_Shadow_Full"                        "255 0 127 200"
        // ----------------------------------------------------------------------------------
        // SHADOWS
        // ----------------------------------------------------------------------------------
        "Main_Shadow"                                   "0 0 0 255"
        "Main_Shadow_Transparent"                       "0 0 0 200"
        "Extra_Health_Shadow"                           "0 0 0 200"
        "Extra_Uber_Shadow"                             "0 0 0 200"
        // ----------------------------------------------------------------------------------
        // +HEALTH AND DAMAGE
        // ----------------------------------------------------------------------------------
        "Health_Gained"                                 "0 255 0 255"
        "Health_Lost"                                   "255 0 0 255"
        "Heal_Numbers"                                  "0 255 0 255"
        "Last_Damage_Done"                              "255 255 255 255"
        // ----------------------------------------------------------------------------------
        // MENUS
        // ----------------------------------------------------------------------------------
        "Menu_Accent"                                   "178 216 95 255"    // shows 179 217 95: hovered and selected text, like the HUD Settings menu's selected text
        "Class_Selection"                               "142 194 36 255"    // shows 143 195 31: the HUD Settings menu's lamp (Toggle_Button_Lamp_On)
        // BACKGROUNDS
        "Background_Main"                               "17 20 20 200"
        "Background_Main_Dark"                          "17 20 20 240"
        "Background_Dark"                               "16 17 17 255"
        "Background_Darkest"                            "15 15 15 255"
        "Background_Bright"                             "68 68 68 200"
        "Background_Bright_Solid"                       "68 68 68 255"
        // BUTTONS
        "Button_Bright"                                 "16 17 17 255"
        "Button_Dark"                                   "10 10 10 255"
        "Button_Hover"                                  "77 87 58 255"      // shows 76 86 55: a hovered button's face, like the HUD Settings menu's hovered key (Menu_Hover_Face)
        "Button_Red"                                    "190 60 60 255"
        "Button_Red_Hover"                              "120 25 25 255"
        "Button_Green"                                  "75 105 35 255"
        "Button_Green_Hover"                            "55 75 25 255"
        // ==================================================================================
        // M0RE COLOR SCALE PRESETS
        // ==================================================================================
        "m0reWhite"                                     "255 255 255 255"
        "m0reTan"                                       "235 226 202 255"
        "m0reGrey"                                      "150 152 154 255"
        "m0reBlack"                                     "0 0 0 255"
        "m0reMaroon"                                    "150 50 50 255"
        "m0reRed"                                       "255 0 0 255"
        "m0reSalmon"                                    "250 125 115 255"
        "m0reOrange"                                    "255 155 75 255"
        "m0reYellow"                                    "255 190 0 255"
        "m0reOlive"                                     "180 200 100 255"
        "m0reGreen"                                     "0 255 85 255"
        "m0reForest"                                    "0 135 55 255"
        "m0reTeal"                                      "81 181 182 255"
        "m0reCyan"                                      "98 219 220 255"
        "m0reBlue"                                      "35 125 235 255"
        "m0reNavy"                                      "90 120 200 255"
        "m0rePurple"                                    "150 50 235 255"
        "m0reViolet"                                    "190 150 210 255"
        "m0rePink"                                      "250 185 240 255"
        "m0reMagenta"                                   "255 0 127 255"
        // ==================================================================================
        // DEFAULT TF2 COLORS
        // ==================================================================================
        "Orange"                                        "178 82 22 255"
        "OrangeDim"                                     "178 82 22 120"
        "LightOrange"                                   "188 112 0 128"
        "GoalOrange"                                    "255 133 0"
        "TFOrange"                                      "178 216 95 255"    // shows 179 217 95: the HUD Settings menu's selected text
        "Purple"                                        "137 69 99 255"
        "QuestGold"                                     "208 147 75 255"
        "HalloweenThemeColor2015_Light"                 "238 126 17 255"
        "HalloweenThemeColor2015"                       "135 54 16 255"
        "HalloweenThemeColor2015_Dark"                  "108 49 21 255"
        "QuestUncommitted"                              "183 147 100 255"
        "QuestMap_Bonus"                                "222 217 166 255"
        "QuestMap_ActiveOrange"                         "212 127 25 255"
        "QuestMap_InactiveGrey"                         "100 100 100 255"
        "QuestMap_BGImages"                             "56 58 60 255"
        "PartyMember1"                                  "124 173 255 255"
        "PartyMember2"                                  "99 232 167 255"
        "PartyMember3"                                  "229 255 121 255"
        "PartyMember4"                                  "232 184 99 255"
        "PartyMember5"                                  "255 118 108 255"
        "PartyMember6"                                  "255 133 255 255"
        "White"                                         "255 255 255 255"
        "BarelyTransparentWhite"                        "255 255 255 240"
        "TransparentWhite"                              "255 255 255 200"
        "TransparentMediumWhite"                        "255 255 255 150"
        "TransparentLightWhite"                         "255 255 255 100"
        "TransparentLightestWhite"                      "255 255 255 50"
        "Red"                                           "189 59 61 255"
        "RedSolid"                                      "192 28 0 255"
        "Blue"                                          "90 122 143 255"
        "Yellow"                                        "255 255 255 255"
        "TransparentYellow"                             "251 235 202 140"
        "BrightYellow"                                  "251 235 0 255"
        "GreenSolid"                                    "76 107 34 255"
        "Black"                                         "0 0 0 255"
        "IsItTransparentBlack"                          "0 0 0 250"
        "BarelyTransparentBlack"                        "0 0 0 240"
        "TransparentBlack"                              "0 0 0 200"
        "TransparentMediumBlack"                        "0 0 0 150"
        "TransparentLightBlack"                         "0 0 0 100"
        "TransparentLightestBlack"                      "0 0 0 50"
        "FooterBGBlack"                                 "35 32 33 255"
        "NotBlueTeam"                                   "86 126 151 180"
        "NotBlueTeamDark"                               "79 96 108 180"
        "NotRedTeam"                                    "142 79 62 180"
        "NotRedTeamDark"                                "112 89 80 180"
        "HUDBlueTeam"                                   "90 122 143 255"
        "HUDRedTeam"                                    "189 59 61 255"
        "HUDSpectator"                                  "124 124 124 127"
        "HUDBlueTeamSolid"                              "0 120 201 255"
        "HUDRedTeamSolid"                               "235 58 58 255"
        "HUDDeathWarning"                               "255 0 0 255"
        "HudWhite"                                      "255 255 255 255"
        "HudOffWhite"                                   "255 255 255 255"
        "HudBlack"                                      "65 65 65 255"
        "ProgressBarBlue"                               "90 122 143 255"
        "CreditsGreen"                                  "49 150 66 255"
        "Gray"                                          "174 178 178 255"
        "Blank"                                         "0 0 0 0"
        "ForTesting"                                    "255 0 0 32"
        "ForTesting_Magenta"                            "255 0 255 255"
        "ForTesting_MagentaDim"                         "255 0 255 120"
        "HudPanelForeground"                            "123 110 59 184"
        "HudPanelBackground"                            "123 110 59 184"
        "HudPanelBorder"                                "255 255 255 102"
        "HudProgressBarActive"                          "240 207 78 255"
        "HudProgressBarInActive"                        "140 120 73 255"
        "HudProgressBarActiveLow"                       "240 30 30 255"
        "HudProgressBarInActiveLow"                     "240 30 30 99"
        "HudTimerProgressActive"                        "255 255 255 255"
        "HudTimerProgressInActive"                      "52 48 45 255"
        "HudTimerProgressWarning"                       "240 30 30 255"
        "HudTrainingHint"                               "212 160 23 255"
        "TanDark"                                       "159 172 170 255"
        "TanLight"                                      "255 255 255 255"	// backpack page numbers text
        "TanDarker"                                     "36 39 38 255"	// empty backpack page numbers text
        "StoreDarkTan"                                  "131 104 131 255"
        "StoreGreen"                                    "76 107 34 255"
        "LowHealthRed"                                  "255 0 0 255"
        "ProgressOffWhite"                              "255 255 255 255"
        "ProgressBackground"                            "250 234 201 51"
        "HealthBgGrey"                                  "72 71 69 255"
        "ProgressOffWhiteTransparent"                   "251 235 202 128"
        "LabelDark"                                     "48 43 42 255"
        "LabelTransparent"                              "109 96 80 180"
        "BuildMenuActive"                               "255 255 255 255"
        "DisguiseMenuIconRed"                           "192 56 63 255"
        "DisguiseMenuIconBlue"                          "92 128 166 255"
        "MatchmakingDialogTitleColor"                   "200 184 151 255"
        "MatchmakingMenuItemBackground"                 "46 43 42 255"
        "MatchmakingMenuItemBackgroundActive"           "150 71 0 255"
        "MatchmakingMenuItemTitleColor"                 "200 184 151 255"
        "MatchmakingMenuItemDescriptionColor"           "200 184 151 255"
        "HTMLBackground"                                "95 92 101 255"
        "ItemAttribLevel"                               "178 175 174 255"
        "ItemAttribNeutral"                             "255 255 255 255"
        "ItemAttribPositive"                            "153 204 255 255"
        "ItemAttribNegative"                            "255 64 64 255"
        "ItemSetName"                                   "225 255 15 255"
        "ItemSetItemEquipped"                           "149 175 12 255"
        "ItemSetItemMissing"                            "139 137 137 255"
        "ItemIsotope"                                   "225 255 15 255"
        "ItemBundleItem"                                "149 175 12 255"
        "ItemLimitedUse"                                "0 160 0 255"
        "ItemFlags"                                     "178 175 174 255"
        "ItemLimitedQuantity"                           "225 209 0 255"
        "QualityColorNormal"                            "178 178 178 255"
        "QualityColorrarity1"                           "77 116 85 255"
        "QualityColorrarity2"                           "141 131 75 255"
        "QualityColorrarity3"                           "204 204 250 255"
        "QualityColorrarity4"                           "134 80 172 255"
        "QualityColorVintage"                           "71 98 145 255"
        "QualityColorUnique"                            "255 215 0 255"
        "QualityColorCommunity"                         "112 176 74 255"
        "QualityColorDeveloper"                         "165 15 121 255"
        "QualityColorSelfMade"                          "112 176 74 255"
        "QualityColorCustomized"                        "71 98 145 255"
        "QualityColorStrange"                           "207 106 50 255"
        "QualityColorCompleted"                         "134 80 172 255"
        "QualityColorHaunted"                           "56 243 171 255"
        "QualityColorCollectors"                        "170 0 0 255"
        "QualityColorPaintkitWeapon"                    "250 250 250 255"
        "ItemRarityDefault"                             "131 126 119 255"
        "ItemRarityCommon"                              "176 195 217 255"
        "ItemRarityUncommon"                            "94 152 217 255"
        "ItemRarityRare"                                "75 105 255 255"
        "ItemRarityMythical"                            "136 71 255 255"
        "ItemRarityLegendary"                           "211 44 230 255"
        "ItemRarityAncient"                             "235 75 75 255"
        "ItemRarityDefault_GreyedOut"                   "44 42 40 255"
        "ItemRarityCommon_GreyedOut"                    "59 65 72 255"
        "ItemRarityUncommon_GreyedOut"                  "31 50 72 255"
        "ItemRarityRare_GreyedOut"                      "25 35 85 255"
        "ItemRarityMythical_GreyedOut"                  "45 24 85 255"
        "ItemRarityLegendary_GreyedOut"                 "70 15 77 255"
        "ItemRarityAncient_GreyedOut"                   "78 25 25 255"
        "QualityColorNormal_GreyedOut"                  "44 44 44 255"
        "QualityColorrarity1_GreyedOut"                 "20 29 21 255"
        "QualityColorrarity2_GreyedOut"                 "35 33 19 255"
        "QualityColorrarity3_GreyedOut"                 "51 51 62 255"
        "QualityColorrarity4_GreyedOut"                 "36 20 43 255"
        "QualityColorVintage_GreyedOut"                 "18 25 36 255"
        "QualityColorUnique_GreyedOut"                  "64 54 0 255"
        "QualityColorCommunity_GreyedOut"               "28 44 19 255"
        "QualityColorDeveloper_GreyedOut"               "41 4 30 255"
        "QualityColorSelfMade_GreyedOut"                "28 44 74 255"
        "QualityColorCustomized_GreyedOut"              "71 98 19 255"
        "QualityColorStrange_GreyedOut"                 "52 27 13 255"
        "QualityColorCompleted_GreyedOut"               "34 20 43 255"
        "QualityColorHaunted_GreyedOut"                 "14 61 43 255"
        "QualityColorCollectors_GreyedOut"              "60 0 0 255"
        "QualityColorPaintkitWeapon_GreyedOut"          "60 60 60 255"
        "SaleGreen"                                     "76 107 34 255"
        "LightRed"                                      "200 80 60 255"
        "LighterRed"                                    "220 100 80 255"
        "LighterDarkBrown"                              "75 68 60 255"
        "DarkBrown"                                     "41 37 38 255"
        "UpgradeDefaultFg"                              "87 82 74 255"
        "UpgradeDefaultBg"                              "111 104 94 255"
        "UpgradeArmedFg"                                "194 96 47 255"
        "UpgradeArmedBg"                                "239 128 73 255"
        "UpgradeDepressedFg"                            "204 106 57 255"
        "UpgradeDepressedBg"                            "249 138 83 255"
        "UpgradeSelectedFg"                             "204 106 57 255"
        "UpgradeSelectedBg"                             "249 138 83 255"
        "UpgradeDisabledFg"                             "64 59 52 255"
        "UpgradeDisabledBg"                             "79 77 68 255"
    }
    "BaseSettings"
    {
        "ReplayBrowser.BGColor"                                 "DarkBrown"
        "ReplayBrowser.Details.TitleEdit.Carat.FGColor"         "LightRed"
        "ReplayBrowser.Button.ArmedBGColor"                     "TFOrange"
        "ReplayBrowser.Button.DepressedBGColor"                 "TFOrange"
        "ReplayBrowser.CollectionTitle.FGColor"                 "LightRed"
        "ReplayBrowser.Warning.FGColor"                         "White"
        "ReplayBrowser.ScrollBar.SliderButton.FGColor"          "TransparentYellow"
        "ReplayBrowser.Search.BGColor"                          "TanDark"
        "ReplayBrowser.Search.FGColor"                          "White"
        "Replay.RenderDialog.BGColor"                           "LighterDarkBrown"
        "Econ.Dialog.BGColor"                                   "Blank"
        "Econ.Button.BGColor"                                   "Button_Bright"
        "Econ.Button.FGColor"                                   "White"
        "Econ.Button.ArmedBGColor"                              "Button_Hover"
        "Econ.Button.ArmedFGColor"                              "White"
        "Econ.Button.DepressedBGColor"                          "Button_Hover"
        "Econ.Button.DepressedFGColor"                          "Black"
        // select loadout preset fg
        "Econ.Button.PresetDefaultColorFg"                      "White"	// default
        "Econ.Button.PresetArmedColorFg"                        "Black"	// hovered
        "Econ.Button.PresetDepressedColorFg"                    "Black"	// pressed
        // selected loadout preset bg
        "Econ.Button.PresetDefaultColorBg"                      "Menu_Accent"	// default
        "Econ.Button.PresetArmedColorBg"                        "Button_Hover"	// hovered
        "Econ.Button.PresetDepressedColorBg"                    "Menu_Accent"	// pressed
        "Border.Bright"                                         "Blank"
        "Border.Dark"                                           "Black"
        "Border.Selection"                                      "Gray"
        "Button.TextColor"                                      "Button_Icon"
        "Button.BGColor"                                        "Toggle_Button_Off"
        "Button.ArmedTextColor"                                 "Button_Hover_Text"
        "Button.ArmedBGColor"                                   "Menu_Hover_Face"
        "Button.SelectedTextColor"                              "Button_Icon"
        "Button.SelectedBGColor"                                "Toggle_Button_On"
        "Button.DepressedTextColor"                             "Button_Icon"
        "Button.DepressedBGColor"                               "Toggle_Button_On"
        "CheckButton.TextColor"                                 "Gray"
        "CheckButton.SelectedTextColor"                         "White"
        "CheckButton.BGColor"                                   "Menu_Check_Off"
        "CheckButton.Border1"                                   "Menu_Control"
        "CheckButton.Border2"                                   "Menu_Control"
        "CheckButton.Check"                                     "Toggle_Button_Lamp_On"
        "CheckButton.HighlightFGColor"                          "Menu_Hover_Edge"	// a hovered checkbox's text: the hover outline ("d" in Menu_Check) of text-less small checkboxes. The only hover color a CheckButton has (armedFgColor_override is ignored)
        "ComboBoxButton.ArrowColor"                             "Button_Panel_Heading"
        "ComboBoxButton.ArmedArrowColor"                        "Toggle_Button_Icon_On"
        "ComboBoxButton.BGColor"                                "Blank"
        "ComboBoxButton.DisabledBGColor"                        "Blank"
        "Frame.BGColor"                                         "TransparentBlack"
        "Frame.OutOfFocusBGColor"                               "TransparentBlack"
        "Frame.FocusTransitionEffectTime"                       "0.0"
        "Frame.TransitionEffectTime"                            "0.0"
        "Frame.AutoSnapRange"                                   "0"
        "FrameGrip.Color1"                                      "Blank"
        "FrameGrip.Color2"                                      "Blank"
        "FrameTitleButton.FGColor"                              "Blank"
        "FrameTitleButton.BGColor"                              "Blank"
        "FrameTitleButton.DisabledFGColor"                      "Blank"
        "FrameTitleButton.DisabledBGColor"                      "Blank"
        "FrameSystemButton.FGColor"                             "Blank"
        "FrameSystemButton.BGColor"                             "Blank"
        "FrameSystemButton.Icon"                                ""
        "FrameSystemButton.DisabledIcon"                        ""
        "FrameTitleBar.TextColor"                               "White"
        "FrameTitleBar.BGColor"                                 "Blank"
        "FrameTitleBar.DisabledTextColor"                       "Gray"
        "FrameTitleBar.DisabledBGColor"                         "Blank"
        "GraphPanel.FGColor"                                    "Orange"
        "GraphPanel.BGColor"                                    "TransparentBlack"
        "Label.TextDullColor"                                   "TanDark"
        "Label.TextColor"                                       "White"
        "Label.TextBrightColor"                                 "White"
        "Label.SelectedTextColor"                               "White"
        "Label.BGColor"                                         "Blank"
        "Label.DisabledFGColor1"                                "Blank"
        "Label.DisabledFGColor2"                                "Black"
        "ListPanel.TextColor"                                   "White"
        "ListPanel.BGColor"                                     "TransparentBlack"
        "ListPanel.SelectedTextColor"                           "Black"
        "ListPanel.SelectedBGColor"                             "Gray"
        "ListPanel.SelectedOutOfFocusBGColor"                   "Gray"
        "ListPanel.EmptyListInfoTextColor"                      "Orange"
        "Menu.TextColor"                                        "Button_Icon"
        "Menu.BGColor"                                          "Button_Popover_Background"
        "Menu.ArmedTextColor"                                   "Button_Hover_Text"
        "Menu.ArmedBGColor"                                     "Menu_Hover_Face"
        "Menu.TextInset"                                        "6"
        "Chat.TypingText"                                       "White"
        "Panel.FGColor"                                         "White"
        "Panel.BGColor"                                         "Blank"
        "HTML.BGColor"                                          "Blank"
        "ProgressBar.FGColor"                                   "White"
        "ProgressBar.BGColor"                                   "TransparentLightBlack"
        "CircularProgressBar.FGColor"                           "White"
        "CircularProgressBar.BGColor"                           "White"
        "BuildingHealthBar.BGColor"                             "HealthBgGrey"
        "BuildingHealthBar.Health"                              "White"
        "BuildingHealthBar.LowHealth"                           "Red"
        "PropertySheet.TextColor"                               "White"
        "PropertySheet.SelectedTextColor"                       "Gray"
        "PropertySheet.TransitionEffectTime"                    "0.25"
        "RadioButton.TextColor"                                 "Gray"
        "RadioButton.SelectedTextColor"                         "White"
        "RadioButton.ArmedTextColor"                            "White"
        "RichText.TextColor"                                    "White"
        "RichText.BGColor"                                      "Blank"
        "RichText.SelectedTextColor"                            "Black"
        "RichText.SelectedBGColor"                              "Gray"
        "ScrollBar.Wide"                                        "8"
        "ScrollBarButton.FGColor"                               "Blank"
        "ScrollBarButton.BGColor"                               "Blank"
        "ScrollBarButton.ArmedFGColor"                          "Blank"
        "ScrollBarButton.ArmedBGColor"                          "Blank"
        "ScrollBarButton.DepressedFGColor"                      "Blank"
        "ScrollBarButton.DepressedBGColor"                      "Blank"
        "ScrollBarSlider.FGColor"                               "Button_Panel_Divider"
        "ScrollBarSlider.BGColor"                               "Blank"
        "SectionedListPanel.HeaderTextColor"                    "White"
        "SectionedListPanel.HeaderBGColor"                      "Blank"
        "SectionedListPanel.DividerColor"                       "Black"
        "SectionedListPanel.TextColor"                          "White"
        "SectionedListPanel.BrightTextColor"                    "White"
        "SectionedListPanel.BGColor"                            "TransparentLightBlack"
        "SectionedListPanel.SelectedTextColor"                  "Black"
        "SectionedListPanel.SelectedBGColor"                    "Gray"
        "SectionedListPanel.OutOfFocusSelectedTextColor"        "Black"
        "SectionedListPanel.OutOfFocusSelectedBGColor"          "255 255 255 32"
        "Slider.NobColor"                                       "Button_Icon"
        "Slider.TextColor"                                      "Button_Panel_Heading"
        "Slider.TrackColor"                                     "Toggle_Button_Edge"
        "Slider.DisabledTextColor1"                             "Gray"
        "Slider.DisabledTextColor2"                             "Black"
        "TextEntry.TextColor"                                   "Button_Icon"
        "TextEntry.BGColor"                                     "Blank"
        "TextEntry.CursorColor"                                 "Gray"
        "TextEntry.DisabledTextColor"                           "Gray"
        "TextEntry.DisabledBGColor"                             "Blank"
        "TextEntry.SelectedTextColor"                           "White"
        "TextEntry.SelectedBGColor"                             "Gray"
        "TextEntry.OutOfFocusSelectedBGColor"                   "Blank"
        "TextEntry.FocusEdgeColor"                              "Blank"
        "ToggleButton.SelectedTextColor"                        "White"
        "Tooltip.TextColor"                                     "TransparentBlack"
        "Tooltip.BGColor"                                       "Red"
        "TreeView.BGColor"                                      "TransparentBlack"
        "WizardSubPanel.BGColor"                                "Blank"
        "TimerProgress.Active"                                  "HudTimerProgressActive"
        "TimerProgress.InActive"                                "HudTimerProgressInActive"
        "TimerProgress.Warning"                                 "HudTimerProgressWarning"
        "HudObjectives.FGColor"                                 "HudPanelForeground"
        "HudObjectives.BGColor"                                 "HudPanelBackground"
        "HudObjectives.BorderColor"                             "HudPanelBorder"
        "HudProgressBar.Active"                                 "HudProgressBarActive"
        "HudProgressBar.InActive"                               "HudProgressBarInActive"
        "HudCaptureIcon.Active"                                 "HudProgressBarActive"
        "HudCaptureIcon.InActive"                               "HudProgressBarInActive"
        "HudCaptureProgressBar.Active"                          "HudProgressBarActive"
        "HudCaptureProgressBar.InActive"                        "HudProgressBarInActive"
        "FGColor"                                               "White"
        "BGColor"                                               "0 0 0 0"
        "ViewportBG"                                            "Blank"
        "TeamSpec"                                              "HUDSpectator"
        "TeamRed"                                               "HUDRedTeam"
        "TeamBlue"                                              "HUDBlueTeam"
        "MapDescriptionText"                                    "Gray"
        "HudIcon_Green"                                         "0 160 0 255"
        "HudIcon_Red"                                           "160 0 0 255"
        "ItemColor"                                             "255 167 42 200"
        "MenuColor"                                             "White"
        "MenuBoxBg"                                             "TransparentLightBlack"
        "SelectionNumberFg"                                     "White"
        "SelectionTextFg"                                       "White"
        "SelectionEmptyBoxBg"                                   "TransparentLightBlack"
        "SelectionBoxBg"                                        "TransparentLightBlack"
        "SelectionSelectedBoxBg"                                "TransparentBlack"
        "HintMessageFg"                                         "White"
        "HintMessageBg"                                         "Blank"	// tempus center panel bg
        "ProgressBarFg"                                         "Red"
        "Main.Menu.X"                                           "32"
        "Main.Menu.Y"                                           "248"
        "Main.BottomBorder"                                     "32"
        "VguiScreenCursor"                                      "255 208 64 255"
    }
}