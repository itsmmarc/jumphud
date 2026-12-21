"Scheme"
{
    "Colors"
    {
        "White"                                 "255 255 255 255"
        "OffWhite"                              "216 216 216 255"
        "DullWhite"                             "36 37 33 255"	// the chat box's background (hud_basechat.cpp reads its RGB and fades the alpha 0-127): the console's well, SS_Frame_Active
        "Orange"                                "255 155 0 255"
        "TransparentBlack"                      "0 0 0 128"
        "Black"                                 "0 0 0 255"
        "Green"                                 "142 194 36 255"	// party chat messages (tf_hud_chat.cpp): the lamp green
        "Blank"                                 "0 0 0 0"
        // =========================================================================================================================
        // SOURCE SCHEME COLOR CUSTOMIZATION
        // =========================================================================================================================
        "SS_Frame_Active"                       "36 37 33 255"	// main window background
        "SS_Frame_Inactive"                     "36 37 33 255"
        "SS_Title"                              "229 228 214 255"
        "SS_Title_Disabled"                     "139 142 124 255"
        "SS_ListBG"                             "24 25 22 150"
        "SS_List_Text"                          "229 228 214 255"
        "SS_List_Text_Armed"                    "29 32 21 255"
        "SS_List_Button"                        "44 45 39 240"	// server list background & options menu background
        "SS_List_Button_Armed"                  "142 194 36 255"
        "SS_Button_Text"                        "229 228 214 255"
        "SS_Button_Text_Armed"                  "29 32 21 255"
        "SS_Button_BG"                          "59 61 51 255"	// button backgrounds
        "SS_Button_BG_Armed"                    "142 194 36 255"
        "SS_Sheet_Text"                         "180 182 164 255"
        "SS_Sheet_Text_Selected"                "178 216 95 255"
        "SS_CloseButton"                        "229 228 214 255"
        // right click menu also does dropdown lists
        "SS_RightClick_Menu_Text"               "229 228 214 255"
        "SS_RightClick_Menu_Text_Armed"         "29 32 21 255"
        "SS_RightClick_Menu_BG"                 "46 47 41 255"
        "SS_RightClick_Menu_BG_Armed"           "142 194 36 255"
        "SS_RightClick_Menu_Divider"            "71 73 62 255"
        "SS_CheckButton_Text"                   "229 228 214 255"
        "SS_CheckButton_Text_Armed"             "178 216 95 255"
        "SS_CheckButton_BG"                     "28 29 25 255"
        "SS_CheckButton_Armed"                  "142 194 36 255"	// checkbox tick
        "SS_Combobox_BG"                        "0 0 0 0"
        "SS_Combobox_Arrow"                     "180 182 164 255"
        "SS_Combobox_Arrow_Armed"               "178 216 95 255"
        "SS_Slider_Nob"                         "229 228 214 255"
        "SS_Slider_Text"                        "229 228 214 255"
        "SS_Slider_Text_Disabled"               "139 142 124 255"
        "SS_Slider_BG"                          "24 25 22 255"
        "SS_Label"                              "229 228 214 255"
        "SS_Label_Selected"                     "178 216 95 255"
        "SS_ToolTip_Text"                       "229 228 214 255"
        "SS_ToolTip_BG"                         "46 47 41 255"
        "SS_Option_Disabled"                    "139 142 124 255"
        "SS_ScrollBar"                          "139 142 124 150"
        "SS_ScrollBar_BG"                       "0 0 0 0"	// def "18 15 14 200"
        "SS_ScrollBar_Button_Icon"              "0 0 0 0"	// def "255 255 255 255"   // scroll up and scroll down arrows
        "SS_ScrollBar_Button_Icon_Armed"        "0 0 0 0"	// def "255 255 255 255"   // scroll up and scroll down arrows armed
        "SS_ScrollBar_Button_BG"                "0 0 0 0"	// def "18 15 14 255"
        "SS_ScrollBar_Button_BG_Armed"          "0 0 0 0"	// def "81 181 182 255"     // scroll up and scroll down arrows bg
        "SS_Heading"                            "180 182 164 255"
        "SS_Divider"                            "71 73 62 255"
        "SS_Rim_Top"                            "70 71 65 255"
        "SS_Edge"                               "24 25 22 255"
        "SS_Bevel"                              "102 104 94 255"
        "SS_Key_Dark"                           "43 45 39 255"
        "SS_Sunk1"                              "0 0 0 120"
        "SS_Sunk2"                              "0 0 0 60"
        "SS_Sunk3"                              "0 0 0 30"
        "SS_Rim"                                "46 47 41 255"
        "SS_Rim_Bottom"                         "28 29 25 255"
        "SS_Well_Shadow"                        "26 26 24 255"
        "SS_Well_Bottom"                        "46 47 42 255"
        "SS_Text_Entry"                         "229 228 214 255"	// text box text
        "SS_Text_Entry_Selected"                "29 32 21 255"	// text box highlighted text
        "SS_Text_Entry_BG"                      "27 28 24 255"	// the typing field: shows 20 21 17, like the history\'s fill (the game\'s black at half alpha over the well)
        "SS_Text_Entry_BG_Selected"             "142 194 36 255"	// text box selected text bg
        "SS_Console_Text_BG"                    "24 25 22 160"	// console background
        "SS_Console_Text_Selected"              "29 32 21 255"	// selected text in console
        "SS_Console_Text_BG_Selected"           "142 194 36 255"	// selected text in console bg
        "SS_Console_User_Input"                 "178 216 95 255"	// text in console that was typed by user
    }
    "BaseSettings"
    {
        "Border.Bright"                                         "Blank"
        "Border.Dark"                                           "Blank"
        "Border.Selection"                                      "Blank"
        "Button.TextColor"                                      "SS_Button_Text"
        "Button.BgColor"                                        "SS_Button_BG"
        "Button.ArmedTextColor"                                 "SS_Button_Text_Armed"
        "Button.ArmedBgColor"                                   "SS_Button_BG_Armed"
        "Button.DepressedTextColor"                             "SS_Button_Text_Armed"
        "Button.DepressedBgColor"                               "SS_Button_BG"
        "Button.FocusBorderColor"                               "TransparentBlack"
        "CheckButton.TextColor"                                 "SS_CheckButton_Text"
        "CheckButton.SelectedTextColor"                         "SS_CheckButton_Text"
        "CheckButton.BgColor"                                   "SS_CheckButton_BG"
        "CheckButton.Border1"                                   "Border.Dark"
        "CheckButton.Border2"                                   "Border.Bright"
        "CheckButton.Check"                                     "SS_CheckButton_Armed"
        "ComboBoxButton.ArrowColor"                             "SS_Combobox_Arrow"
        "ComboBoxButton.ArmedArrowColor"                        "SS_Combobox_Arrow_Armed"
        "ComboBoxButton.BgColor"                                "SS_Combobox_BG"
        "ComboBoxButton.DisabledBgColor"                        "SS_Combobox_BG"
        "Chat.TypingText"                                       "SS_Text_Entry"
        "Frame.TitleTextInsetX"                                 "16"
        "Frame.ClientInsetX"                                    "8"
        "Frame.ClientInsetY"                                    "6"
        "Frame.BgColor"                                         "SS_Frame_Active"
        "Frame.OutOfFocusBgColor"                               "SS_Frame_Inactive"
        "Frame.FocusTransitionEffectTime"                       "0.3"
        "Frame.TransitionEffectTime"                            "0.3"
        "Frame.AutoSnapRange"                                   "0"
        "FrameGrip.Color1"                                      "Blank"
        "FrameGrip.Color2"                                      "Blank"
        "FrameTitleButton.FgColor"                              "SS_CloseButton"
        "FrameTitleButton.BgColor"                              "Blank"
        "FrameTitleButton.DisabledFgColor"                      "SS_Title_Disabled"
        "FrameTitleButton.DisabledBgColor"                      "Blank"
        "FrameSystemButton.FgColor"                             "Blank"
        "FrameSystemButton.BgColor"                             "Blank"
        "FrameSystemButton.Icon"                                ""
        "FrameSystemButton.DisabledIcon"                        ""
        "FrameTitleBar.Font"                                    "UiBold"
        "FrameTitleBar.TextColor"                               "SS_Title"
        "FrameTitleBar.BgColor"                                 "Blank"
        "FrameTitleBar.DisabledTextColor"                       "SS_Title_Disabled"
        "FrameTitleBar.DisabledBgColor"                         "Blank"
        "GraphPanel.FgColor"                                    "SS_Label"
        "GraphPanel.BgColor"                                    "TransparentBlack"
        "Label.TextDullColor"                                   "SS_Option_Disabled"
        "Label.TextColor"                                       "SS_Label"
        "Label.TextBrightColor"                                 "SS_Label"
        "Label.SelectedTextColor"                               "SS_Label_Selected"
        "Label.BgColor"                                         "Blank"
        "Label.DisabledFgColor1"                                "SS_Option_Disabled"
        "Label.DisabledFgColor2"                                "Blank"
        "ListPanel.TextColor"                                   "SS_List_Text"
        "ListPanel.TextBgColor"                                 "Blank"
        "ListPanel.BgColor"                                     "SS_List_Button"
        "ListPanel.SelectedTextColor"                           "SS_List_Text_Armed"
        "ListPanel.SelectedBgColor"                             "SS_List_Button_Armed"
        "ListPanel.SelectedOutOfFocusBgColor"                   "SS_List_Button_Armed"
        "ListPanel.EmptyListInfoTextColor"                      "SS_Option_Disabled"
        "Menu.TextColor"                                        "SS_RightClick_Menu_Text"
        "Menu.BgColor"                                          "SS_RightClick_Menu_BG"
        "Menu.ArmedTextColor"                                   "SS_RightClick_Menu_Text_Armed"
        "Menu.ArmedBgColor"                                     "SS_RightClick_Menu_BG_Armed"
        "Menu.TextInset"                                        "6"
        "Panel.FgColor"                                         "Blank"
        "Panel.BgColor"                                         "DullWhite"
        "ProgressBar.FgColor"                                   "SS_List_Button_Armed"
        "ProgressBar.BgColor"                                   "TransparentBlack"
        "PropertySheet.TextColor"                               "SS_Sheet_Text"
        "PropertySheet.SelectedTextColor"                       "SS_Sheet_Text_Selected"
        "PropertySheet.TransitionEffectTime"                    "0.25"
        "RadioButton.TextColor"                                 "SS_Option_Disabled"
        "RadioButton.SelectedTextColor"                         "SS_Label"
        "RichText.TextColor"                                    "SS_Text_Entry"
        "RichText.BgColor"                                      "TransparentBlack"
        "RichText.SelectedTextColor"                            "SS_Text_Entry_Selected"
        "RichText.SelectedBgColor"                              "SS_Text_Entry_BG_Selected"
        "ScrollBar.Wide"                                        "6"
        "ScrollBarButton.FGColor"                               "SS_ScrollBar_Button_Icon"
        "ScrollBarButton.BGColor"                               "SS_ScrollBar_Button_BG"
        "ScrollBarButton.ArmedFGColor"                          "SS_ScrollBar_Button_Icon_Armed"
        "ScrollBarButton.ArmedBGColor"                          "SS_ScrollBar_Button_BG_Armed"
        "ScrollBarButton.DepressedFGColor"                      "SS_ScrollBar_Button_Icon_Armed"
        "ScrollBarButton.DepressedBGColor"                      "SS_ScrollBar_Button_BG_Armed"
        "ScrollBarSlider.BGColor"                               "SS_ScrollBar_BG"
        "ScrollBarSlider.FGColor"                               "SS_ScrollBar"
        "SectionedListPanel.HeaderTextColor"                    "SS_Heading"
        "SectionedListPanel.HeaderBgColor"                      "Blank"
        "SectionedListPanel.DividerColor"                       "SS_Divider"
        "SectionedListPanel.TextColor"                          "SS_List_Text"
        "SectionedListPanel.BrightTextColor"                    "SS_List_Text"
        "SectionedListPanel.BgColor"                            "SS_List_Button"
        "SectionedListPanel.SelectedTextColor"                  "SS_List_Text_Armed"
        "SectionedListPanel.SelectedBgColor"                    "SS_List_Button_Armed"
        "SectionedListPanel.OutOfFocusSelectedTextColor"        "SS_List_Text_Armed"
        "SectionedListPanel.OutOfFocusSelectedBgColor"          "SS_List_Button_Armed"
        "Slider.NobColor"                                       "SS_Slider_Nob"
        "Slider.TextColor"                                      "SS_Slider_Text"
        "Slider.TrackColor"                                     "SS_Slider_BG"
        "Slider.DisabledTextColor1"                             "SS_Slider_Text_Disabled"
        "Slider.DisabledTextColor2"                             "30 30 30 255"
        "TextEntry.TextColor"                                   "SS_Text_Entry"
        "TextEntry.BgColor"                                     "SS_Text_Entry_BG"
        "TextEntry.CursorColor"                                 "SS_Text_Entry"
        "TextEntry.DisabledTextColor"                           "SS_Option_Disabled"
        "TextEntry.DisabledBgColor"                             "Blank"
        "TextEntry.SelectedTextColor"                           "SS_Text_Entry_Selected"
        "TextEntry.SelectedBgColor"                             "SS_Text_Entry_BG_Selected"
        "TextEntry.OutOfFocusSelectedBgColor"                   "SS_Rim_Top"
        "TextEntry.FocusEdgeColor"                              "0 0 0 196"
        "ToggleButton.SelectedTextColor"                        "SS_Label_Selected"
        "Tooltip.TextColor"                                     "SS_ToolTip_Text"
        "Tooltip.BgColor"                                       "SS_ToolTip_BG"
        "TreeView.BgColor"                                      "TransparentBlack"
        "WizardSubPanel.BgColor"                                "Blank"
        "MainMenu.TextColor"                                    "SS_Label"
        "MainMenu.ArmedTextColor"                               "SS_Label_Selected"
        "MainMenu.DepressedTextColor"                           "SS_Label_Selected"
        "MainMenu.MenuItemHeight"                               "16"
        "MainMenu.Inset"                                        "32"
        "MainMenu.Backdrop"                                     "Blank"
        "Console.TextColor"                                     "SS_Text_Entry"
        "Console.DevTextColor"                                  "SS_Label"
        "NewGame.TextColor"                                     "SS_Label"
        "NewGame.FillColor"                                     "0 0 0 255"
        "NewGame.SelectionColor"                                "SS_List_Button_Armed"
        "NewGame.DisabledColor"                                 "128 128 128 196"
        "TFColors.ChatTextYellow"                               "SS_Text_Entry"
        "TFColors.ChatTextBlue"                                 "153 204 255 255"
        "TFColors.ChatTextRed"                                  "255 85 76 255"
    }
    "BitmapFontFiles"
    {
        "Buttons"           "materials/vgui/fonts/buttons_32.vbf"
    }
    "Fonts"
    {
        "Default"
        {
            "isproportional"        "only"
            "1"
            {
                "name"          "Verdana"
                "tall"          "12"
                "weight"        "0"
                "range"         "0x0000 0x017F"
                "yres"          "480 599"
            }
            "2"
            {
                "name"          "Verdana"
                "tall"          "13"
                "weight"        "0"
                "range"         "0x0000 0x017F"
                "yres"          "600 767"
            }
            "3"
            {
                "name"              "Verdana"
                "tall"              "14"
                "weight"            "0"
                "range"             "0x0000 0x017F"
                "yres"              "768 1023"
                "antialias"         "1"
            }
            "4"
            {
                "name"              "Verdana"
                "tall"              "16"
                "weight"            "0"
                "range"             "0x0000 0x017F"
                "yres"              "1024 1199"
                "antialias"         "1"
            }
            "5"
            {
                "name"              "Verdana"
                "tall"              "8"
                "weight"            "0"
                "range"             "0x0000 0x017F"
                "antialias"         "1"
            }
        }
        "DefaultVerySmall"
        {
            "1"
            {
                "name"          "Verdana"
                "tall"          "12"
                "weight"        "0"
                "range"         "0x0000 0x017F"
                "yres"          "480 599"
            }
            "2"
            {
                "name"          "Verdana"
                "tall"          "12"
                "weight"        "0"
                "range"         "0x0000 0x017F"
                "yres"          "600 767"
            }
            "3"
            {
                "name"              "Verdana"
                "tall"              "12"
                "weight"            "0"
                "range"             "0x0000 0x017F"
                "yres"              "768 1023"
                "antialias"         "1"
            }
            "4"
            {
                "name"              "Verdana"
                "tall"              "14"
                "weight"            "0"
                "range"             "0x0000 0x017F"
                "yres"              "1024 1199"
                "antialias"         "1"
            }
            "5"
            {
                "name"              "Verdana"
                "tall"              "16"
                "weight"            "0"
                "range"             "0x0000 0x017F"
                "yres"              "1200 6000"
                "antialias"         "1"
            }
        }
        "Marlett"
        {
            "1"
            {
                "name"          "Marlett"
                "tall"          "10"
                "weight"        "0"
                "yres"          "480 599"
                "symbol"        "1"
            }
            "2"
            {
                "name"          "Marlett"
                "tall"          "14"
                "weight"        "0"
                "yres"          "600 767"
                "symbol"        "1"
            }
            "3"
            {
                "name"          "Marlett"
                "tall"          "13"
                "weight"        "0"
                "yres"          "768 1023"
                "symbol"        "1"
            }
            "4"
            {
                "name"          "Marlett"
                "tall"          "17"
                "weight"        "0"
                "yres"          "1024 1199"
                "symbol"        "1"
            }
            "5"
            {
                "name"          "Marlett"
                "tall"          "22"
                "weight"        "0"
                "yres"          "1200 10000"
                "symbol"        "1"
            }
        }
        "MarlettSmall"
        {
            "1"
            {
                "name"          "Marlett"
                "tall"          "7"
                "weight"        "0"
                "yres"          "480 599"
                "symbol"        "1"
            }
            "2"
            {
                "name"          "Marlett"
                "tall"          "9"
                "weight"        "0"
                "yres"          "600 767"
                "symbol"        "1"
            }
            "3"
            {
                "name"          "Marlett"
                "tall"          "11"
                "weight"        "0"
                "yres"          "768 1023"
                "symbol"        "1"
            }
            "4"
            {
                "name"          "Marlett"
                "tall"          "13"
                "weight"        "0"
                "yres"          "1024 1199"
                "symbol"        "1"
            }
            "5"
            {
                "name"          "Marlett"
                "tall"          "17"
                "weight"        "0"
                "yres"          "1200 10000"
                "symbol"        "1"
            }
        }
        "ChatFont"
        {
            "isproportional"        "only"
            "1"
            {
                "name"              "Verdana"
                "tall"              "8"
                "weight"            "500"
                "dropshadow"        "1"
            }
        }
    }
    "Borders"
    {
        "BaseBorder"                    "DepressedBorder"
        "ComboBoxBorder"                "DepressedBorder"
        "BrowserBorder"                 "DepressedBorder"
        "PropertySheetBorder"           "RaisedBorder"
        // The console window's borders (sourcescheme_base.res): the chat filter button is a key, the history and the typing field
        // are sunk in like the console's text area (the game draws the history's border only while typing)
        "NoBorder"                    // HudChat's border (basechat_base.res): nothing. Missing, it fell back to BaseBorder's edge, shown even while not typing
        {
            "backgroundtype"    "0"
        }
        "ScrollBarSliderBorder"       // the history's scrollbar nob: nothing, just its SS_ScrollBar fill. Missing, the nob falls back to
        {                             // ButtonBorder and draws the chat window's 9-slice frame squeezed into the bar
            "backgroundtype"    "0"
        }
        "ButtonBorder"                // the chat window's frame: only the filter button uses it, stretched behind the chat as its background
        {                             // (basechat_base.res). The console's FrameBorder as a 9-slice (tools/make_chat_frame.py): the 1440p set,
                                      // and the Resolution setting picks another (resource/ui/custom/chatframe/). Line borders here are a
                                      // unit thick and their offsets scale, so they can't draw clean corners
            "bordertype"                "scalable_image"
            "backgroundtype"            "0"
            "color"                     "White"
            "image"                     "logos/jh/chat/frame_1440"
            "src_corner_width"          "12"
            "src_corner_height"         "12"
            "draw_corner_width"         "4"
            "draw_corner_height"        "4"
        }
        "ButtonKeyFocusBorder"          "ButtonBorder"
        "HistoryBorder"               // the chat history, sunk in like the console's text area, drawn only while typing (basechat_base.res).
        {                             // A 9-slice (tools/make_chat_frame.py, the 1440p set): 1 px edge, inner shadow along the top and left
            "bordertype"                "scalable_image"
            "backgroundtype"            "0"
            "color"                     "White"
            "image"                     "logos/jh/chat/sunk_1440"
            "src_corner_width"          "12"
            "src_corner_height"         "12"
            "draw_corner_width"         "4"
            "draw_corner_height"        "4"
        }
        "ButtonDepressedBorder"       // a pressed button: sunk in (Menu_Button_Down)
        {
            "inset"     "0 0 1 1"
            "Left"      { "1" { "color" "SS_Edge" "offset" "0 0" } "2" { "color" "SS_Sunk1" "offset" "0 0" } "3" { "color" "SS_Sunk2" "offset" "0 0" } }
            "Right"     { "1" { "color" "SS_Edge" "offset" "0 0" } }
            "Top"       { "1" { "color" "SS_Edge" "offset" "0 0" } "2" { "color" "SS_Sunk1" "offset" "0 0" } "3" { "color" "SS_Sunk2" "offset" "0 0" } "4" { "color" "SS_Sunk3" "offset" "0 0" } }
            "Bottom"    { "1" { "color" "SS_Edge" "offset" "0 0" } }
        }
        "DepressedBorder"             // text boxes, dropdowns, lists (BaseBorder, ComboBoxBorder, BrowserBorder)
        {
            "inset"     "0 0 1 1"
            "Left"      { "1" { "color" "SS_Edge" "offset" "0 0" } "2" { "color" "SS_Sunk1" "offset" "0 0" } "3" { "color" "SS_Sunk2" "offset" "0 0" } }
            "Right"     { "1" { "color" "SS_Edge" "offset" "0 0" } }
            "Top"       { "1" { "color" "SS_Edge" "offset" "0 0" } "2" { "color" "SS_Sunk1" "offset" "0 0" } "3" { "color" "SS_Sunk2" "offset" "0 0" } "4" { "color" "SS_Sunk3" "offset" "0 0" } }
            "Bottom"    { "1" { "color" "SS_Edge" "offset" "0 0" } }
        }
        "RaisedBorder"                // raised panels
        {
            "inset"     "0 0 1 1"
            "Left"      { "1" { "color" "SS_Edge" "offset" "0 0" } }
            "Right"     { "1" { "color" "SS_Edge" "offset" "0 0" } }
            "Top"       { "1" { "color" "SS_Edge" "offset" "0 0" } "2" { "color" "SS_Bevel" "offset" "0 0" } }
            "Bottom"    { "1" { "color" "SS_Edge" "offset" "0 0" } "2" { "color" "SS_Key_Dark" "offset" "0 0" } }
        }
        "MenuBorder"                  // dropdown and right-click menus: outlined
        {
            "inset"     "0 0 1 1"
            "Left"      { "1" { "color" "SS_Edge" "offset" "0 0" } }
            "Right"     { "1" { "color" "SS_Edge" "offset" "0 0" } }
            "Top"       { "1" { "color" "SS_Edge" "offset" "0 0" } }
            "Bottom"    { "1" { "color" "SS_Edge" "offset" "0 0" } }
        }
        "ToolTipBorder"               // tooltips: outlined
        {
            "inset"     "0 0 1 1"
            "Left"      { "1" { "color" "SS_Edge" "offset" "0 0" } }
            "Right"     { "1" { "color" "SS_Edge" "offset" "0 0" } }
            "Top"       { "1" { "color" "SS_Edge" "offset" "0 0" } }
            "Bottom"    { "1" { "color" "SS_Edge" "offset" "0 0" } }
        }
        "FrameBorder"
        {
            "backgroundtype"        "2"
        }
        "TitleButtonBorder"
        {
            "backgroundtype"        "0"
        }
        "TitleButtonDisabledBorder"
        {
            "backgroundtype"        "0"
        }
        "TitleButtonDepressedBorder"
        {
            "backgroundtype"        "0"
        }
        "ScrollBarButtonBorder"
        {
            "inset"         "2 2 0 0"
            "Left"
            {
                "1"
                {
                    "color"         "Border.Bright"
                    "offset"        "0 1"
                }
            }
            "Right"
            {
                "1"
                {
                    "color"         "Border.Dark"
                    "offset"        "1 0"
                }
            }
            "Top"
            {
                "1"
                {
                    "color"         "Border.Bright"
                    "offset"        "0 0"
                }
            }
            "Bottom"
            {
                "1"
                {
                    "color"         "Border.Dark"
                    "offset"        "0 0"
                }
            }
        }
        "ScrollBarButtonDepressedBorder"
        {
            "inset"         "2 2 0 0"
            "Left"
            {
                "1"
                {
                    "color"         "Border.Dark"
                    "offset"        "0 1"
                }
            }
            "Right"
            {
                "1"
                {
                    "color"         "Border.Bright"
                    "offset"        "1 0"
                }
            }
            "Top"
            {
                "1"
                {
                    "color"         "Border.Dark"
                    "offset"        "0 0"
                }
            }
            "Bottom"
            {
                "1"
                {
                    "color"         "Border.Bright"
                    "offset"        "0 0"
                }
            }
        }
        "TabBorder"
        {
            "inset"         "0 0 1 1"
            "Left"
            {
                "1"
                {
                    "color"         "Border.Bright"
                    "offset"        "0 1"
                }
            }
            "Right"
            {
                "1"
                {
                    "color"         "Border.Dark"
                    "offset"        "1 0"
                }
            }
            "Top"
            {
                "1"
                {
                    "color"         "Border.Bright"
                    "offset"        "0 0"
                }
            }
        }
        "TabActiveBorder"
        {
            "inset"         "0 0 1 0"
            "Left"
            {
                "1"
                {
                    "color"         "Border.Bright"
                    "offset"        "0 0"
                }
            }
            "Right"
            {
                "1"
                {
                    "color"         "Border.Dark"
                    "offset"        "1 0"
                }
            }
            "Top"
            {
                "1"
                {
                    "color"         "Border.Bright"
                    "offset"        "0 0"
                }
            }
        }
    }
    "CustomFontFiles"
    {
        "1"         "resource/HALFLIFE2.ttf"
        "2"         "resource/HL2EP2.ttf"
    }
}