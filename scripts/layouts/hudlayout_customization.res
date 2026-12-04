"Scripts/Layouts/HudLayout_Customization.res"
{
    // ==================================================================================================================================================
    // HUD CUSTOMIZATION
    // ==================================================================================================================================================
    "MainMenuOverride"
    {
        "ControlName"           "CHudMainMenuOverride"
        "Enabled"               "1"
        "CustomShaderOverlay"
        {
            "ControlName"                   "EditablePanel"
            "FieldName"                     "CustomShaderOverlay"
            "xpos"                          "0"
            "ypos"                          "0"
            "zpos"                          "-10000"
            "wide"                          "f0"
            "tall"                          "480"
            "proportionaltoparent"          "1"
            "Visible"                       "1"
            "MouseInputEnabled"             "0"
            "SubButton"
            {
                "FieldName"             "SubButton"
                "ControlName"           "ImagePanel"
                "xpos"                  "0"
                "ypos"                  "0"
                "zpos"                  "-10000"
                "wide"                  "f0"
                "tall"                  "480"
                "scaleimage"            "1"
                "image"                 "logos/jh/shaders/flipy"
                "visible"               "0"
                "enabled"               "1"
            }
        }
        "SafeMode"
        {
            // 2 = leave visibility unchanged on hud_reloadscheme, cl_mainmenu_safemode controls it
            // without this key it defaults to 1 and every reload opens the HUD settings menu, 0 would close the menu on every reload
            "Visible"           "2"
            "Customizations_Panel"
            {
                "HUD_Customization_Home_Panel"
                {
                    "Visible"           "0"
                }
                "HUD_Speedos_Soldier_Selection"
                {
                    "Visible"           "0"
                    "Slot_1"
                    {
                        "Selected_Heighto"
                        {
                            "Visible"           "0"
                            "Font"              "HudFontSmallestBold"
                        }
                        "Selected_HSpeedo"
                        {
                            "Visible"           "0"
                            "Font"              "HudFontSmallestBold"
                        }
                        "Selected_VSpeedo"
                        {
                            "Visible"           "0"
                            "Font"              "HudFontSmallestBold"
                        }
                        "Selected_ASpeedo"
                        {
                            "Visible"           "0"
                            "Font"              "HudFontSmallestBold"
                        }
                        "Selected_None"
                        {
                            "Visible"           "0"
                            "Font"              "HudFontSmallestBold"
                        }
                    }
                    "Slot_1_Menu"
                    {
                        "Visible"           "0"
                    }
                    "Slot_2_Menu"
                    {
                        "Visible"           "0"
                    }
                    "Slot_3_Menu"
                    {
                        "Visible"           "0"
                    }
                    "Slot_4_Menu"
                    {
                        "Visible"           "0"
                    }
                    "Slot_2"
                    {
                        "Selected_Heighto"
                        {
                            "Visible"           "0"
                            "Font"              "HudFontSmallestBold"
                        }
                        "Selected_HSpeedo"
                        {
                            "Visible"           "0"
                            "Font"              "HudFontSmallestBold"
                        }
                        "Selected_VSpeedo"
                        {
                            "Visible"           "0"
                            "Font"              "HudFontSmallestBold"
                        }
                        "Selected_ASpeedo"
                        {
                            "Visible"           "0"
                            "Font"              "HudFontSmallestBold"
                        }
                        "Selected_None"
                        {
                            "Visible"           "0"
                            "Font"              "HudFontSmallestBold"
                        }
                    }
                    "Slot_2_Menu"
                    {
                        "Visible"           "0"
                    }
                    "Slot_2_Menu"
                    {
                        "Visible"           "0"
                    }
                    "Slot_3_Menu"
                    {
                        "Visible"           "0"
                    }
                    "Slot_4_Menu"
                    {
                        "Visible"           "0"
                    }
                    "Slot_3"
                    {
                        "Selected_Heighto"
                        {
                            "Visible"           "0"
                            "Font"              "HudFontSmallestBold"
                        }
                        "Selected_HSpeedo"
                        {
                            "Visible"           "0"
                            "Font"              "HudFontSmallestBold"
                        }
                        "Selected_VSpeedo"
                        {
                            "Visible"           "0"
                            "Font"              "HudFontSmallestBold"
                        }
                        "Selected_ASpeedo"
                        {
                            "Visible"           "0"
                            "Font"              "HudFontSmallestBold"
                        }
                        "Selected_None"
                        {
                            "Visible"           "0"
                            "Font"              "HudFontSmallestBold"
                        }
                    }
                    "Slot_3_Menu"
                    {
                        "Visible"           "0"
                    }
                    "Slot_2_Menu"
                    {
                        "Visible"           "0"
                    }
                    "Slot_3_Menu"
                    {
                        "Visible"           "0"
                    }
                    "Slot_4_Menu"
                    {
                        "Visible"           "0"
                    }
                    "Slot_4"
                    {
                        "Selected_Heighto"
                        {
                            "Visible"           "0"
                            "Font"              "HudFontSmallestBold"
                        }
                        "Selected_HSpeedo"
                        {
                            "Visible"           "0"
                            "Font"              "HudFontSmallestBold"
                        }
                        "Selected_VSpeedo"
                        {
                            "Visible"           "0"
                            "Font"              "HudFontSmallestBold"
                        }
                        "Selected_ASpeedo"
                        {
                            "Visible"           "0"
                            "Font"              "HudFontSmallestBold"
                        }
                        "Selected_None"
                        {
                            "Visible"           "0"
                            "Font"              "HudFontSmallestBold"
                        }
                    }
                    "Slot_4_Menu"
                    {
                        "Visible"           "0"
                    }
                    "Slot_2_Menu"
                    {
                        "Visible"           "0"
                    }
                    "Slot_3_Menu"
                    {
                        "Visible"           "0"
                    }
                    "Slot_4_Menu"
                    {
                        "Visible"           "0"
                    }
                }
                "HUD_Speedos_Demo_Selection"
                {
                    "Visible"           "0"
                    "Slot_1"
                    {
                        "Selected_Heighto"
                        {
                            "Visible"           "0"
                            "Font"              "HudFontSmallestBold"
                        }
                        "Selected_HSpeedo"
                        {
                            "Visible"           "0"
                            "Font"              "HudFontSmallestBold"
                        }
                        "Selected_VSpeedo"
                        {
                            "Visible"           "0"
                            "Font"              "HudFontSmallestBold"
                        }
                        "Selected_ASpeedo"
                        {
                            "Visible"           "0"
                            "Font"              "HudFontSmallestBold"
                        }
                        "Selected_None"
                        {
                            "Visible"           "0"
                            "Font"              "HudFontSmallestBold"
                        }
                    }
                    "Slot_1_Menu"
                    {
                        "Visible"           "0"
                    }
                    "Slot_2_Menu"
                    {
                        "Visible"           "0"
                    }
                    "Slot_3_Menu"
                    {
                        "Visible"           "0"
                    }
                    "Slot_4_Menu"
                    {
                        "Visible"           "0"
                    }
                    "Slot_2"
                    {
                        "Selected_Heighto"
                        {
                            "Visible"           "0"
                            "Font"              "HudFontSmallestBold"
                        }
                        "Selected_HSpeedo"
                        {
                            "Visible"           "0"
                            "Font"              "HudFontSmallestBold"
                        }
                        "Selected_VSpeedo"
                        {
                            "Visible"           "0"
                            "Font"              "HudFontSmallestBold"
                        }
                        "Selected_ASpeedo"
                        {
                            "Visible"           "0"
                            "Font"              "HudFontSmallestBold"
                        }
                        "Selected_None"
                        {
                            "Visible"           "0"
                            "Font"              "HudFontSmallestBold"
                        }
                    }
                    "Slot_2_Menu"
                    {
                        "Visible"           "0"
                    }
                    "Slot_2_Menu"
                    {
                        "Visible"           "0"
                    }
                    "Slot_3_Menu"
                    {
                        "Visible"           "0"
                    }
                    "Slot_4_Menu"
                    {
                        "Visible"           "0"
                    }
                    "Slot_3"
                    {
                        "Selected_Heighto"
                        {
                            "Visible"           "0"
                            "Font"              "HudFontSmallestBold"
                        }
                        "Selected_HSpeedo"
                        {
                            "Visible"           "0"
                            "Font"              "HudFontSmallestBold"
                        }
                        "Selected_VSpeedo"
                        {
                            "Visible"           "0"
                            "Font"              "HudFontSmallestBold"
                        }
                        "Selected_ASpeedo"
                        {
                            "Visible"           "0"
                            "Font"              "HudFontSmallestBold"
                        }
                        "Selected_None"
                        {
                            "Visible"           "0"
                            "Font"              "HudFontSmallestBold"
                        }
                    }
                    "Slot_3_Menu"
                    {
                        "Visible"           "0"
                    }
                    "Slot_2_Menu"
                    {
                        "Visible"           "0"
                    }
                    "Slot_3_Menu"
                    {
                        "Visible"           "0"
                    }
                    "Slot_4_Menu"
                    {
                        "Visible"           "0"
                    }
                }
                "HUD_Speedos_Bar_Selection"
                {
                    "Visible"           "0"
                }
                "HUD_Crosshairs_Selection"
                {
                    "Visible"           "0"
                }
                "HUD_WeaponXhair_Selection"
                {
                    "Visible"           "0"
                    "XH_Catch"
                    {
                        "Visible"           "0"
                    }
                    "XH_Popover"
                    {
                        "Visible"           "0"
                        "M_sc_p"
                        {
                            "Visible"           "0"
                            "XPos"              "3"
                            "YPos"              "17"
                            "Wide"              "240"
                            "Tall"              "2"
                        }
                        "M_sc_s"
                        {
                            "Visible"           "0"
                            "XPos"              "3"
                            "YPos"              "17"
                            "Wide"              "240"
                            "Tall"              "2"
                        }
                        "M_sc_m"
                        {
                            "Visible"           "0"
                            "XPos"              "3"
                            "YPos"              "17"
                            "Wide"              "240"
                            "Tall"              "2"
                        }
                        "M_so_p"
                        {
                            "Visible"           "0"
                            "XPos"              "3"
                            "YPos"              "17"
                            "Wide"              "240"
                            "Tall"              "2"
                        }
                        "M_so_s"
                        {
                            "Visible"           "0"
                            "XPos"              "3"
                            "YPos"              "17"
                            "Wide"              "240"
                            "Tall"              "2"
                        }
                        "M_so_m"
                        {
                            "Visible"           "0"
                            "XPos"              "3"
                            "YPos"              "17"
                            "Wide"              "240"
                            "Tall"              "2"
                        }
                        "M_py_p"
                        {
                            "Visible"           "0"
                            "XPos"              "3"
                            "YPos"              "17"
                            "Wide"              "240"
                            "Tall"              "2"
                        }
                        "M_py_s"
                        {
                            "Visible"           "0"
                            "XPos"              "3"
                            "YPos"              "17"
                            "Wide"              "240"
                            "Tall"              "2"
                        }
                        "M_py_m"
                        {
                            "Visible"           "0"
                            "XPos"              "3"
                            "YPos"              "17"
                            "Wide"              "240"
                            "Tall"              "2"
                        }
                        "M_de_p"
                        {
                            "Visible"           "0"
                            "XPos"              "3"
                            "YPos"              "17"
                            "Wide"              "240"
                            "Tall"              "2"
                        }
                        "M_de_s"
                        {
                            "Visible"           "0"
                            "XPos"              "3"
                            "YPos"              "17"
                            "Wide"              "240"
                            "Tall"              "2"
                        }
                        "M_de_m"
                        {
                            "Visible"           "0"
                            "XPos"              "3"
                            "YPos"              "17"
                            "Wide"              "240"
                            "Tall"              "2"
                        }
                        "M_he_p"
                        {
                            "Visible"           "0"
                            "XPos"              "3"
                            "YPos"              "17"
                            "Wide"              "240"
                            "Tall"              "2"
                        }
                        "M_he_s"
                        {
                            "Visible"           "0"
                            "XPos"              "3"
                            "YPos"              "17"
                            "Wide"              "240"
                            "Tall"              "2"
                        }
                        "M_he_m"
                        {
                            "Visible"           "0"
                            "XPos"              "3"
                            "YPos"              "17"
                            "Wide"              "240"
                            "Tall"              "2"
                        }
                        "M_en_p"
                        {
                            "Visible"           "0"
                            "XPos"              "3"
                            "YPos"              "17"
                            "Wide"              "240"
                            "Tall"              "2"
                        }
                        "M_en_s"
                        {
                            "Visible"           "0"
                            "XPos"              "3"
                            "YPos"              "17"
                            "Wide"              "240"
                            "Tall"              "2"
                        }
                        "M_en_m"
                        {
                            "Visible"           "0"
                            "XPos"              "3"
                            "YPos"              "17"
                            "Wide"              "240"
                            "Tall"              "2"
                        }
                        "M_en_d"
                        {
                            "Visible"           "0"
                            "XPos"              "3"
                            "YPos"              "17"
                            "Wide"              "240"
                            "Tall"              "2"
                        }
                        "M_me_p"
                        {
                            "Visible"           "0"
                            "XPos"              "3"
                            "YPos"              "17"
                            "Wide"              "240"
                            "Tall"              "2"
                        }
                        "M_me_s"
                        {
                            "Visible"           "0"
                            "XPos"              "3"
                            "YPos"              "17"
                            "Wide"              "240"
                            "Tall"              "2"
                        }
                        "M_me_m"
                        {
                            "Visible"           "0"
                            "XPos"              "3"
                            "YPos"              "17"
                            "Wide"              "240"
                            "Tall"              "2"
                        }
                        "M_sn_p"
                        {
                            "Visible"           "0"
                            "XPos"              "3"
                            "YPos"              "17"
                            "Wide"              "240"
                            "Tall"              "2"
                        }
                        "M_sn_s"
                        {
                            "Visible"           "0"
                            "XPos"              "3"
                            "YPos"              "17"
                            "Wide"              "240"
                            "Tall"              "2"
                        }
                        "M_sn_m"
                        {
                            "Visible"           "0"
                            "XPos"              "3"
                            "YPos"              "17"
                            "Wide"              "240"
                            "Tall"              "2"
                        }
                        "M_sp_r"
                        {
                            "Visible"           "0"
                            "XPos"              "3"
                            "YPos"              "17"
                            "Wide"              "240"
                            "Tall"              "2"
                        }
                        "M_sp_b"
                        {
                            "Visible"           "0"
                            "XPos"              "3"
                            "YPos"              "17"
                            "Wide"              "240"
                            "Tall"              "2"
                        }
                        "M_sp_k"
                        {
                            "Visible"           "0"
                            "XPos"              "3"
                            "YPos"              "17"
                            "Wide"              "240"
                            "Tall"              "2"
                        }
                        "M_sp_d"
                        {
                            "Visible"           "0"
                            "XPos"              "3"
                            "YPos"              "17"
                            "Wide"              "240"
                            "Tall"              "2"
                        }
                        "M_sh_k"
                        {
                            "Visible"           "0"
                            "XPos"              "3"
                            "YPos"              "17"
                            "Wide"              "240"
                            "Tall"              "2"
                        }
                        "M_sh_o"
                        {
                            "Visible"           "0"
                            "XPos"              "3"
                            "YPos"              "17"
                            "Wide"              "240"
                            "Tall"              "2"
                        }
                    }
                }
                "HUD_Resolution_Selection"
                {
                    "Visible"           "0"
                }
                "HUD_Font_Primary_Selection"
                {
                    "Visible"           "0"
                    "Font_Picker"
                    {
                        "Selected"
                        {
                            "XPos"                          "0"
                            "YPos"                          "0"
                            "MouseInputEnabled"             "0"
                            "Pin_To_Sibling"                "Default"
                            "Pin_Corner_To_Sibling"         "PIN_TOPLEFT"
                            "Pin_To_Sibling_Corner"         "PIN_TOPLEFT"
                        }
                    }
                }
                "HUD_Font_Secondary_Selection"
                {
                    "Visible"           "0"
                }
                "HUD_Font_Mono_Selection"
                {
                    "Visible"           "0"
                    "Font_Picker"
                    {
                        "Selected"
                        {
                            "XPos"                          "0"
                            "YPos"                          "0"
                            "MouseInputEnabled"             "0"
                            "Pin_To_Sibling"                "NK57"
                            "Pin_Corner_To_Sibling"         "PIN_TOPLEFT"
                            "Pin_To_Sibling_Corner"         "PIN_TOPLEFT"
                        }
                    }
                }
                "HUD_JumpSettings_Selection"
                {
                    "Visible"           "0"
                    "CVAR_Container"
                    {
                        "CVAR_Settings"
                        {
                            "Water_Particles_Toggle"
                            {
                                "Pin_To_Sibling"                "Drawoverlayfragment_Toggle"
                                "Pin_Corner_To_Sibling"         "PIN_TOPLEFT"
                                "Pin_To_Sibling_Corner"         "PIN_BOTTOMLEFT"
                                "Check"
                                {
                                    "Visible"           "1"
                                    "Font"              "Marlett"
                                }
                            }
                            "Rocket_Trails_Toggle"
                            {
                                "Pin_To_Sibling"                "Water_Particles_Toggle"
                                "Pin_Corner_To_Sibling"         "PIN_TOPLEFT"
                                "Pin_To_Sibling_Corner"         "PIN_BOTTOMLEFT"
                                "Check"
                                {
                                    "Visible"           "1"
                                    "Font"              "Marlett"
                                }
                            }
                            "Mirror_World_Toggle"
                            {
                                "Pin_To_Sibling"                "Rocket_Trails_Toggle"
                                "Pin_Corner_To_Sibling"         "PIN_TOPLEFT"
                                "Pin_To_Sibling_Corner"         "PIN_BOTTOMLEFT"
                                "Check"
                                {
                                    "Visible"           "0"
                                    "Font"              "Marlett"
                                }
                            }
                        }
                    }
                }
                "HUD_TFSettings_Selection"
                {
                    "Visible"           "0"
                }
                "HUD_Shaders_Selection"
                {
                    "Visible"           "0"
                    "Mirror_World"
                    {
                        "Mirror_World_Toggle"
                        {
                            "Pin_To_Sibling"                "Separator"
                            "Pin_Corner_To_Sibling"         "PIN_TOPLEFT"
                            "Pin_To_Sibling_Corner"         "PIN_BOTTOMLEFT"
                            "Check"
                            {
                                "Visible"           "0"
                                "Font"              "Marlett"
                            }
                        }
                    }
                }
                "HUD_Speedos_Bar_Sweetspot_Info"
                {
                    "Visible"           "0"
                }
                "HUD_Speedos_Heighto_Info"
                {
                    "Visible"           "0"
                }
                "HUD_Speedos_DynamicColors_Info"
                {
                    "Visible"           "0"
                }
                "HUD_Speedos_Confirm_Dialog"
                {
                    "Visible"           "0"
                    "ExplanationLabel"
                    {
                        "Font"          "HudFontSmall"
                    }
                    "ConfirmButton_Soldier_Preset_JH"
                    {
                        "Visible"           "0"
                        "Font"              "HudFontSmall"
                    }
                    "ConfirmButton_Demo_Preset_JH"
                    {
                        "Visible"           "0"
                        "Font"              "HudFontSmall"
                    }
                    "ConfirmButton_Bars_Preset_JH"
                    {
                        "Visible"           "0"
                        "Font"              "HudFontSmall"
                    }
                    "ConfirmButton_Reset_HUD"
                    {
                        "Visible"           "0"
                        "Font"              "HudFontSmall"
                    }
                    "ConfirmButton_Restart_Game"
                    {
                        "Visible"           "0"
                        "Font"              "HudFontSmall"
                    }
                }
            }
        }
    }
}