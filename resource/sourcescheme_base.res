"Scheme"
{
    "Colors"
    {
        // =========================================================================================================================
        // SOURCE SCHEME COLOR CUSTOMIZATION
        // =========================================================================================================================
        "SS_Frame_Active"                       "36 37 33 255"	// main window background: Button_Panel_Background, shows 31 32 27
        "SS_Frame_Inactive"                     "36 37 33 255"
        "SS_Title"                              "229 228 214 255"	// Button_Icon, shows 230 229 215
        "SS_Title_Disabled"                     "139 142 124 255"	// Menu_Control, shows 140 143 125
        "SS_ListBG"                             "24 25 22 150"	// Toggle_Button_Edge, shows 17 18 14
        "SS_List_Text"                          "229 228 214 255"
        "SS_List_Text_Armed"                    "29 32 21 255"	// Menu_Lit_Text, shows 23 26 13
        "SS_List_Button"                        "44 45 39 240"	// server list & options menu background: Menu_Section_Background, shows 40 41 34
        "SS_List_Button_Armed"                  "142 194 36 255"	// Toggle_Button_Lamp_On, shows 143 195 31
        "SS_Button_Text"                        "229 228 214 255"
        "SS_Button_Text_Armed"                  "29 32 21 255"
        "SS_Button_BG"                          "59 61 51 255"	// button backgrounds: Toggle_Button_Off, shows 56 58 48
        "SS_Button_BG_Armed"                    "142 194 36 255"
        "SS_Sheet_Text"                         "180 182 164 255"	// tabs: Button_Panel_Heading, shows 181 183 165
        "SS_Sheet_Text_Selected"                "178 216 95 255"	// Toggle_Button_Icon_On, shows 179 217 95
        "SS_CloseButton"                        "229 228 214 255"
        // right click menu also does dropdown lists
        "SS_RightClick_Menu_Text"               "229 228 214 255"
        "SS_RightClick_Menu_Text_Armed"         "29 32 21 255"
        "SS_RightClick_Menu_BG"                 "46 47 41 255"	// Button_Popover_Background, shows 42 43 36
        "SS_RightClick_Menu_BG_Armed"           "142 194 36 255"
        "SS_RightClick_Menu_Divider"            "71 73 62 255"	// Button_Panel_Divider, shows 69 71 60
        "SS_CheckButton_Text"                   "229 228 214 255"
        "SS_CheckButton_Text_Armed"             "178 216 95 255"
        "SS_CheckButton_BG"                     "28 29 25 255"	// Menu_Check_Off, shows 22 23 18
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
        "SS_Heading"                            "180 182 164 255"	// list headers: Button_Panel_Heading
        "SS_Divider"                            "71 73 62 255"	// Button_Panel_Divider
        "SS_CheckButton_Border"                 "139 142 124 255"	// checkbox outline: Menu_Control
        // border lines (the HUD Settings menu's keys, borders_scheme.res Menu_Button)
        "SS_Edge"                               "24 25 22 255"	// outline: Toggle_Button_Edge, shows 17 18 14
        "SS_Grid_Dark"                          "29 30 26 255"	// a window's edge: the menu's tile gap, dark (Menu_Grid_Frame_Dark, shows 23 24 19)
        "SS_Grid_Light"                         "46 47 42 255"	// then light, inside it on the top and left (Menu_Grid_Frame_Light, shows 42 43 38)
        "SS_Bevel"                              "102 104 94 255"	// a key's top highlight: Toggle_Button_Bevel
        "SS_Key_Dark"                           "43 45 39 255"	// a key's bottom shadow line: Menu_Key_Dark, shows 39 41 34
        // a window's rim (FrameBorder): the hotbar's Inset Well colours (tools/make_frame_border.py), as they show
        "SS_Rim"                                "46 47 41 255"	// Button_Panel_Rim, shows 42 43 36
        "SS_Rim_Top"                            "70 71 65 255"	// white 12% over the rim, shows about 67 68 62
        "SS_Rim_Top_Dim"                        "70 71 65 150"
        "SS_Rim_Bottom"                         "28 29 25 255"	// black 30% over the rim's darkened bottom, shows 22 23 18
        "SS_Well_Shadow"                        "26 26 24 255"	// the rim's shadow on the well, shows about 20 20 17
        "SS_Well_Bottom"                        "46 47 42 255"	// white 5% over the well, shows 42 43 38
        "SS_Sunk1"                              "0 0 0 120"	// inner shadow of a pressed key or a text box, line 1 to 3
        "SS_Sunk2"                              "0 0 0 60"
        "SS_Sunk3"                              "0 0 0 30"
        "SS_Text_Entry"                         "229 228 214 255"	// text box text
        "SS_Text_Entry_Selected"                "29 32 21 255"	// text box highlighted text
        "SS_Text_Entry_BG"                      "24 25 22 240"	// text box background
        "SS_Text_Entry_BG_Selected"             "142 194 36 255"	// text box selected text bg
        "SS_Console_Text_BG"                    "24 25 22 160"	// console background
        "SS_Console_Text_Selected"              "29 32 21 255"	// selected text in console
        "SS_Console_Text_BG_Selected"           "142 194 36 255"	// selected text in console bg
        "SS_Console_User_Input"                 "178 216 95 255"	// text in console that was typed by user
    }
    //////////////////////// FONTS /////////////////////////////
    //
    // describes all the fonts
    "Fonts"
    {
        // fonts are used in order that they are listed
        // fonts listed later in the order will only be used if they fulfill a range not already filled
        // if a font fails to load then the subsequent fonts will replace
        // fonts are used in order that they are listed
        "DebugFixed"
        {
            "1"
            {
                "name"              "Courier New"
                "tall"              "10"
                "weight"            "500"
                "antialias"         "1"
            }
        }
        // fonts are used in order that they are listed
        "DebugFixedSmall"
        {
            "1"
            {
                "name"              "Courier New"
                "tall"              "7"
                "weight"            "500"
                "antialias"         "1"
            }
        }
        // =========================================================================================================================
        // NETGRAPH FONT
        // -------------------------------------------------------------------------------------------------------------------------
        // TF2's Default NetGraph Font is "Lucida Console"
        // You can use any font you wish but some valid alternatives are "Microsoft Sans Serif" "Georgia" "Impact" "Arial MT"
        // The font size can by changed by editing the "Tall" value
        // "outline" if set to "1" will add an outline around the text
        // "dropshadow" if set to "1" will add a shadow around the text
        // "antialias" if set to "1" will make the character edges smoother
        // =========================================================================================================================
        "DefaultFixedOutline"	// net_graph, cl_showpos & cl_showfps
        {
            "1"
            {
                "name"              "NK57 Monospace Sc Rg"
                "Tall"              "18"
                "outline"           "1"
                "dropshadow"        "0"
                "antialias"         "1"
            }
        }
        "Default"
        {
            "1"
            {
                "name"      "IBM Plex Sans Condensed Regular" [$WINDOWS]
                "name"      "IBM Plex Sans Condensed" [$LINUX]
                "Tall"          "18"
                "antialias"     "1"
                "weight"        "400"
            }
            "2"
            {
                "name"          "Tahoma" [!$POSIX]
                "name"          "Verdana" [$POSIX]
                "tall"          "16"
                "weight"        "500"
            }
        }
        "DefaultBold"
        {
            "1"
            {
                "name"          "Tahoma" [!$POSIX]
                "name"          "Verdana Bold" [$POSIX]
                "tall"          "16"
                "weight"        "1000"
            }
        }
        "DefaultUnderline"
        {
            "1"
            {
                "name"              "Tahoma" [!$POSIX]
                "name"              "Verdana" [$POSIX]
                "tall"              "16"
                "weight"            "500"
                "underline"         "1"
            }
        }
        "DefaultSmall"	// server browser font
        {
            "1"
            {
                "name"      "IBM Plex Sans Condensed Regular" [$WINDOWS]
                "name"      "IBM Plex Sans Condensed" [$LINUX]
                "Tall"          "17"
                "antialias"     "1"
                "weight"        "400"
            }
            "2"
            {
                "name"          "Tahoma" [!$POSIX]
                "name"          "Verdana" [$POSIX]
                "tall"          "12" [!$POSIX]
                "tall"          "13" [$POSIX]
                "weight"        "0"
            }
        }
        "DefaultSmallDropShadow"
        {
            "1"
            {
                "name"              "Tahoma" [!$POSIX]
                "name"              "Verdana" [$POSIX]
                "tall"              "13"
                "weight"            "0"
                "dropshadow"        "1"
            }
        }
        "DefaultVerySmall"	// settings header
        {
            "1"
            {
                "name"          "Tahoma" [!$POSIX]
                "name"          "Verdana" [$POSIX]
                "tall"          "16"
                "weight"        "0"
            }
        }
        "DefaultLarge"
        {
            "1"
            {
                "name"          "Tahoma" [!$POSIX]
                "name"          "Verdana" [$POSIX]
                "tall"          "18"
                "weight"        "0"
            }
        }
        "UiBold"	// console/server browser title
        {
            "1"
            {
                "name"          "Coolvetica Italic"
                "tall"          "18"
                "weight"        "200"
            }
        }
        "ChapterTitle" [$X360]
        {
            "1"
            {
                "name"              "Tahoma"
                "tall"              "20"
                "tall_hidef"        "28"
                "weight"            "2000"
                "outline"           "1"
            }
        }
        "ChapterTitleBlur" [$X360]
        {
            "1"
            {
                "name"              "Tahoma"
                "tall"              "20"
                "tall_hidef"        "28"
                "weight"            "2000"
                "blur"              "3"
                "blur_hidef"        "5"
            }
        }
        "MenuLarge"
        {
            "1" [$POSIX]
            {
                "name"              "Helvetica Bold"
                "tall"              "20"
                "antialias"         "1"
            }
            "1" [$WIN32]
            {
                "name"              "Verdana"
                "tall"              "16"
                "weight"            "600"
                "antialias"         "1"
            }
            "1" [$X360]
            {
                "name"              "Verdana"
                "tall"              "14"
                "tall_hidef"        "20"
                "weight"            "1200"
                "antialias"         "1"
                "outline"           "1"
            }
        }
        "AchievementTitleFont"
        {
            "1"
            {
                "name"              "Verdana"
                "tall"              "20"
                "weight"            "1200"
                "antialias"         "1"
                "outline"           "1"
            }
        }
        "AchievementTitleFontSmaller"
        {
            "1"
            {
                "name"              "Verdana"
                "tall"              "18"
                "weight"            "1200"
                "antialias"         "1"
                // "outline" "1"
            }
        }
        "AchievementDescriptionFont"
        {
            "1"
            {
                "name"              "Verdana"
                "tall"              "15"
                "weight"            "1200"
                "antialias"         "1"
                "outline"           "1"
                "yres"              "0 480"
            }
            "2"
            {
                "name"              "Verdana"
                "tall"              "20"
                "weight"            "1200"
                "antialias"         "1"
                "outline"           "1"
                "yres"              "481 10000"
            }
        }
        "GameUIButtons"
        {
            "1" [$X360]
            {
                "bitmap"                "1"
                "name"                  "Buttons"
                "scalex"                "0.63"
                "scaley"                "0.63"
                "scalex_hidef"          "1.0"
                "scaley_hidef"          "1.0"
                "scalex_lodef"          "0.75"
                "scaley_lodef"          "0.75"
            }
        }
        // =========================================================================================================================
        // CONSOLE FONT
        // =========================================================================================================================
        "ConsoleText"
        {
            "1"
            {
                "name"          "NK57 Monospace Sc Rg"
                "Tall"          "16"
                "weight"        "0"
            }
        }
        // this is the symbol font
        "Marlett"
        {
            "1"
            {
                "name"          "Marlett"
                "tall"          "14"
                "weight"        "0"
                "symbol"        "1"
            }
        }
        "Trebuchet24"
        {
            "1"
            {
                "name"          "Trebuchet MS"
                "tall"          "24"
                "weight"        "900"
            }
        }
        "Trebuchet20"
        {
            "1"
            {
                "name"          "Trebuchet MS"
                "tall"          "20"
                "weight"        "900"
            }
        }
        "Trebuchet18"
        {
            "1"
            {
                "name"          "Trebuchet MS"
                "tall"          "18"
                "weight"        "900"
            }
        }
        // HUD numbers
        // We use multiple fonts to 'pulse' them in the HUD, hence the need for many of near size
        "HUDNumber"
        {
            "1"
            {
                "name"          "Trebuchet MS"
                "tall"          "40"
                "weight"        "900"
            }
        }
        "HUDNumber1"
        {
            "1"
            {
                "name"          "Trebuchet MS"
                "tall"          "41"
                "weight"        "900"
            }
        }
        "HUDNumber2"
        {
            "1"
            {
                "name"          "Trebuchet MS"
                "tall"          "42"
                "weight"        "900"
            }
        }
        "HUDNumber3"
        {
            "1"
            {
                "name"          "Trebuchet MS"
                "tall"          "43"
                "weight"        "900"
            }
        }
        "HUDNumber4"
        {
            "1"
            {
                "name"          "Trebuchet MS"
                "tall"          "44"
                "weight"        "900"
            }
        }
        "HUDNumber5"
        {
            "1"
            {
                "name"          "Trebuchet MS"
                "tall"          "45"
                "weight"        "900"
            }
        }
        "DefaultFixed"
        {
            "1"
            {
                "name"          "Lucida Console" [$WINDOWS]
                "name"          "Lucida Console" [$X360]
                "name"          "Verdana" [$POSIX]
                "tall"          "11" [$POSIX]
                "tall"          "10"
                "weight"        "0"
            }
            // "1"
            // {
            // "name"		"FixedSys"
            // "tall"		"20"
            // "weight"	"0"
            // }
        }
        "DefaultFixedDropShadow"
        {
            "1"
            {
                "name"              "Lucida Console" [$WINDOWS]
                "name"              "Lucida Console" [$X360]
                "name"              "Verdana" [$OSX]
                "name"              "Courier" [$LINUX]
                "tall"              "14" [$LINUX]
                "tall"              "11" [$POSIX]
                "tall"              "10"
                "weight"            "0"
                "dropshadow"        "1"
            }
            // "1"
            // {
            // "name"		"FixedSys"
            // "tall"		"20"
            // "weight"	"0"
            // }
        }
        "CloseCaption_Normal"
        {
            "1"
            {
                "name"          "Tahoma" [!$POSIX]
                "name"          "Verdana" [$POSIX]
                "tall"          "16"
                "weight"        "500"
            }
        }
        "CloseCaption_Italic"
        {
            "1"
            {
                "name"          "Tahoma" [!$OSX]
                "name"          "Verdana Italic" [$OSX]
                "tall"          "16"
                "weight"        "500"
                "italic"        "1"
            }
        }
        "CloseCaption_Bold"
        {
            "1"
            {
                "name"          "Tahoma" [!$POSIX]
                "name"          "Verdana Bold" [$POSIX]
                "tall"          "16"
                "weight"        "900"
            }
        }
        "CloseCaption_BoldItalic"
        {
            "1"
            {
                "name"          "Tahoma" [!$POSIX]
                "name"          "Verdana Bold Italic" [$POSIX]
                "tall"          "16"
                "weight"        "900"
                "italic"        "1"
            }
        }
        "TitleFont"
        {
            "1"
            {
                "name"              "HalfLife2"
                "tall"              "72"
                "weight"            "400"
                "antialias"         "1"
                "custom"            "1"
            }
        }
        "TitleFont2"
        {
            "1"
            {
                "name"              "HalfLife2"
                "tall"              "120"
                "weight"            "400"
                "antialias"         "1"
                "custom"            "1"
            }
        }
        "AppchooserGameTitleFont" [$X360]
        {
            "1"
            {
                "name"              "Trebuchet MS"
                "tall"              "16"
                "tall_hidef"        "24"
                "weight"            "900"
                "antialias"         "1"
            }
        }
        "AppchooserGameTitleFontBlur" [$X360]
        {
            "1"
            {
                "name"              "Trebuchet MS"
                "tall"              "16"
                "tall_hidef"        "24"
                "weight"            "900"
                "blur"              "3"
                "blur_hidef"        "5"
                "antialias"         "1"
            }
        }
        "StatsTitle" [$WIN32]
        {
            "1"
            {
                "name"              "Arial" [!$POSIX]
                "name"              "Verdana Bold" [$POSIX]
                "weight"            "2000"
                "tall"              "20"
                "antialias"         "1"
            }
        }
        "StatsText" [$WIN32]
        {
            "1"
            {
                "name"              "Arial" [!$POSIX]
                "name"              "Verdana Bold" [$POSIX]
                "weight"            "2000"
                "tall"              "18"
                "antialias"         "1"
            }
        }
        "AchievementItemTitle" [$WIN32]
        {
            "1"
            {
                "name"              "Arial" [!$POSIX]
                "name"              "Verdana Bold" [$POSIX]
                "weight"            "1500"
                "tall"              "16" [!$POSIX]
                "tall"              "18" [$POSIX]
                "antialias"         "1"
            }
        }
        "AchievementItemDate" [$WIN32]
        {
            "1"
            {
                "name"              "Arial" [!$POSIX]
                "name"              "Verdana Bold" [$POSIX]
                "weight"            "1500"
                "tall"              "16"
                "antialias"         "1"
            }
        }
        "StatsPageText"
        {
            "1"
            {
                "name"              "Arial" [!$POSIX]
                "name"              "Verdana Bold" [$POSIX]
                "weight"            "1500"
                "tall"              "14" [!$POSIX]
                "tall"              "16" [$POSIX]
                "antialias"         "1"
            }
        }
        "AchievementItemTitleLarge" [$WIN32]
        {
            "1"
            {
                "name"              "Arial" [!$POSIX]
                "name"              "Verdana Bold" [$POSIX]
                "weight"            "1500"
                "tall"              "18" [!$POSIX]
                "tall"              "19" [$POSIX]
                "antialias"         "1"
            }
        }
        "AchievementItemDescription" [$WIN32]
        {
            "1"
            {
                "name"              "Arial" [!$POSIX]
                "name"              "Verdana" [$POSIX]
                "weight"            "1000"
                "tall"              "14" [!$POSIX]
                "tall"              "15" [$POSIX]
                "antialias"         "1"
            }
        }
        "ServerBrowserTitle"
        {
            "1"
            {
                "name"              "Tahoma" [!$POSIX]
                "name"              "Verdana" [$POSIX]
                "tall"              "35"
                "tall_lodef"        "40"
                "weight"            "500"
                "additive"          "0"
                "antialias"         "1"
            }
        }
        "ServerBrowserSmall"
        {
            "1"
            {
                "name"          "Tahoma"
                "tall"          "16"
                "weight"        "0"
                "range"         "0x0000 0x017F"	// Basic Latin, Latin-1 Supplement, Latin Extended-A
                "yres"          "480 599"
            }
            "2"
            {
                "name"          "Tahoma"
                "tall"          "16"
                "weight"        "0"
                "range"         "0x0000 0x017F"	// Basic Latin, Latin-1 Supplement, Latin Extended-A
                "yres"          "600 767"
            }
            "3"
            {
                "name"              "Tahoma"
                "tall"              "16"
                "weight"            "0"
                "range"             "0x0000 0x017F"	// Basic Latin, Latin-1 Supplement, Latin Extended-A
                "yres"              "768 1023"
                "antialias"         "1"
            }
            "4"
            {
                "name"              "Tahoma"
                "tall"              "19"
                "weight"            "0"
                "range"             "0x0000 0x017F"	// Basic Latin, Latin-1 Supplement, Latin Extended-A
                "yres"              "1024 1199"
                "antialias"         "1"
            }
            "5"
            {
                "name"              "Tahoma"
                "tall"              "19"
                "weight"            "0"
                "range"             "0x0000 0x017F"	// Basic Latin, Latin-1 Supplement, Latin Extended-A
                "yres"              "1200 6000"
                "antialias"         "1"
            }
        }
    }
    ///////////////////////////////////////////////////////////////////////////////////////////////////
    "BaseSettings"
    {
        "Border.Bright"                                         "Blank"	// top/left borders
        "Border.Dark"                                           "Blank"	// bottom/right borders
        "Border.Selection"                                      "Blank"
        "Button.TextColor"                                      "SS_Button_Text"
        "Button.BGColor"                                        "SS_Button_BG"
        "Button.ArmedTextColor"                                 "SS_Button_Text_Armed"
        "Button.ArmedBGColor"                                   "SS_Button_BG_Armed"
        "Button.DepressedTextColor"                             "SS_Button_Text_Armed"
        "Button.DepressedBGColor"                               "SS_Button_BG"
        "Button.FocusBorderColor"                               "TransparentBlack"
        "CheckButton.TextColor"                                 "SS_CheckButton_Text"
        "CheckButton.SelectedTextColor"                         "SS_CheckButton_Text"
        "CheckButton.BGColor"                                   "SS_CheckButton_BG"
        "CheckButton.HighlightFGColor"                          "SS_CheckButton_Text_Armed"
        "CheckButton.ArmedBGColor"                              "Blank"
        "CheckButton.DepressedBGColor"                          "Blank"
        "CheckButton.Border1"                                   "SS_CheckButton_Border"	// top/left borders
        "CheckButton.Border2"                                   "SS_CheckButton_Border"	// bottom/right borders
        "CheckButton.Check"                                     "SS_CheckButton_Armed"
        "CheckButton.DisabledBGColor"                           "SS_CheckButton_BG"
        "ToggleButton.SelectedTextColor"                        "SS_CheckButton_Text"
        "ComboBoxButton.ArrowColor"                             "SS_Combobox_Arrow"
        "ComboBoxButton.ArmedArrowColor"                        "SS_Combobox_Arrow_Armed"
        "ComboBoxButton.BGColor"                                "SS_Combobox_BG"
        "ComboBoxButton.DisabledBGColor"                        "SS_Combobox_BG"
        "RadioButton.TextColor"                                 "SS_CheckButton_Text"
        "RadioButton.SelectedTextColor"                         "SS_CheckButton_Text"
        "RadioButton.ArmedTextColor"                            "SS_CheckButton_Text_Armed"
        "RichText.BGColor"                                      "SS_Console_Text_BG"
        "RichText.SelectedTextColor"                            "SS_Console_Text_Selected"
        "RichText.SelectedBGColor"                              "SS_Console_Text_BG_Selected"
        "Frame.BGColor"                                         "SS_Frame_Active"	// the well; FrameBorder draws the rim over it
        "Frame.OutOfFocusBGColor"                               "SS_Frame_Inactive"
        "FrameGrip.Color1"                                      "Blank"
        "FrameGrip.Color2"                                      "Blank"
        "FrameTitleButton.FGColor"                              "SS_CloseButton"
        "FrameTitleBar.BgColor"                                  "SS_Rim"	// the title bar: the rim, under the title (FrameBorder)
        "FrameTitleBar.DisabledBgColor"                          "SS_Rim"
        "FrameTitleBar.TextColor"                               "SS_Title"
        "FrameTitleBar.DisabledTextColor"                       "SS_Title_Disabled"
        "Label.TextDullColor"                                   "SS_Label"
        "Label.TextColor"                                       "SS_Label"
        "Label.TextBrightColor"                                 "SS_Label"
        "Label.SelectedTextColor"                               "SS_Label_Selected"
        "Label.BGColor"                                         "Blank"
        "Label.DisabledFGColor1"                                "SS_Option_Disabled"
        "Label.DisabledFGColor2"                                "Blank"
        "ListPanel.TextColor"                                   "SS_List_Text"
        "ListPanel.SelectedTextColor"                           "SS_List_Text_Armed"
        "ListPanel.BGColor"                                     "SS_List_Button"
        "ListPanel.SelectedBGColor"                             "SS_List_Button_Armed"
        "ListPanel.SelectedOutOfFocusBGColor"                   "SS_List_Button_Armed"
        "SectionedListPanel.HeaderTextColor"                    "SS_Heading"
        "SectionedListPanel.HeaderBGColor"                      "Blank"
        "SectionedListPanel.DividerColor"                       "SS_Divider"	// options menu header underline
        "SectionedListPanel.TextColor"                          "SS_List_Text"
        "SectionedListPanel.BrightTextColor"                    "SS_List_Text"
        "SectionedListPanel.BGColor"                            "SS_List_Button"
        "SectionedListPanel.SelectedTextColor"                  "SS_List_Text_Armed"
        "SectionedListPanel.SelectedBGColor"                    "SS_List_Button_Armed"
        "SectionedListPanel.OutOfFocusSelectedTextColor"        "SS_List_Text"
        "SectionedListPanel.OutOfFocusSelectedBGColor"          "SS_List_Button_Armed"
        "Tooltip.TextColor"                                     "SS_ToolTip_Text"
        "Tooltip.BGColor"                                       "SS_ToolTip_BG"
        "MainMenu.TextColor"                                    "SS_Label"
        "MainMenu.ArmedTextColor"                               "SS_Label_Selected"
        "MainMenu.Backdrop"                                     "Blank"
        "Menu.FGColor"                                          "SS_RightClick_Menu_Text"
        "Menu.BGColor"                                          "SS_RightClick_Menu_BG"
        "Menu.ArmedFGColor"                                     "SS_RightClick_Menu_Text_Armed"
        "Menu.ArmedBGColor"                                     "SS_RightClick_Menu_BG_Armed"
        "Menu.DividerColor"                                     "SS_RightClick_Menu_Divider"
        "PropertySheet.TextColor"                               "SS_Sheet_Text"
        "PropertySheet.SelectedTextColor"                       "SS_Sheet_Text_Selected"
        "ScrollBar.Wide"                					    "18"
        "ScrollBarButton.FGColor"                               "SS_ScrollBar_Button_Icon"
        "ScrollBarButton.BGColor"                               "SS_ScrollBar_Button_BG"
        "ScrollBarButton.ArmedFGColor"                          "SS_ScrollBar_Button_Icon_Armed"
        "ScrollBarButton.ArmedBGColor"                          "SS_ScrollBar_Button_BG_Armed"
        "ScrollBarButton.DepressedFGColor"                      "SS_ScrollBar_Button_Icon_Armed"
        "ScrollBarButton.DepressedBGColor"                      "SS_ScrollBar_Button_BG_Armed"
        "ScrollBarSlider.BGColor"                               "SS_ScrollBar_BG"
        "ScrollBarSlider.FGColor"                               "SS_ScrollBar"
        "Slider.NobColor"                                       "SS_Slider_Nob"
        "Slider.TextColor"                                      "SS_Slider_Text"
        "Slider.TrackColor"                                     "SS_Slider_BG"
        "Slider.DisabledTextColor1"                             "SS_Slider_Text_Disabled"
        "Slider.DisabledTextColor2"                             "Blank"
        "TextEntry.TextColor"                                   "SS_Text_Entry"
        "TextEntry.SelectedTextColor"                           "SS_Text_Entry_Selected"
        "TextEntry.DisabledTextColor"                           "SS_Text_Entry"
        "TextEntry.BGColor"                                     "SS_Text_Entry_BG"
        "TextEntry.SelectedBGColor"                             "SS_Text_Entry_BG_Selected"
        "Console.TextColor"                                     "SS_Console_User_Input"
    }
    "Borders"
    {
        // Lines match the HUD Settings menu's keys (borders_scheme.res). A line is 2 px at 1080p and each one overlaps the last by 1 px.
        // Buttons, the tabs and the dialogs are keys; text boxes, dropdowns and lists are sunk in like a pressed key; menus and tooltips are outlined.
        "ButtonBorder"                // a button: edge, highlight and shadow line (Menu_Button)
        {
            "inset"     "0 0 1 1"
            "Left"      { "1" { "color" "SS_Edge" "offset" "0 0" } }
            "Right"     { "1" { "color" "SS_Edge" "offset" "0 0" } }
            "Top"       { "1" { "color" "SS_Edge" "offset" "0 0" } "2" { "color" "SS_Bevel" "offset" "1 0" } }
            "Bottom"    { "1" { "color" "SS_Edge" "offset" "0 0" } "2" { "color" "SS_Key_Dark" "offset" "0 0" } }
        }
        "ButtonKeyFocusBorder"        // a focused button: the same
        {
            "inset"     "0 0 1 1"
            "Left"      { "1" { "color" "SS_Edge" "offset" "0 0" } }
            "Right"     { "1" { "color" "SS_Edge" "offset" "0 0" } }
            "Top"       { "1" { "color" "SS_Edge" "offset" "0 0" } "2" { "color" "SS_Bevel" "offset" "1 0" } }
            "Bottom"    { "1" { "color" "SS_Edge" "offset" "0 0" } "2" { "color" "SS_Key_Dark" "offset" "0 0" } }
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
        "PropertySheetBorder"         // a tab sheet's page: outlined
        {
            "inset"     "0 0 1 1"
            "Left"
            {
                // "1" { "color" "Blank" "offset" "0 0" }
                "1" { "color" "SS_Edge" "offset" "0 0" }
            }
            "Right"
            {
                // "1" { "color" "Blank" "offset" "0 0" }
                "1" { "color" "SS_Edge" "offset" "0 0" }
            }
            "Top"       { "1" { "color" "SS_Edge" "offset" "2 2" } }
            "Bottom"    { "1" { "color" "SS_Edge" "offset" "2 2" } }
        }
        "TabBorder"                   // a tab: a key with its bottom left open, on the page's edge
        {
            "inset"     "0 0 1 1"
            "Left"      { "1" { "color" "SS_Edge" "offset" "0 0" } }
            "Right"     { "1" { "color" "SS_Edge" "offset" "0 0" } }
            "Top"       { "1" { "color" "SS_Edge" "offset" "1 1" } "2" { "color" "SS_Bevel" "offset" "1 1" } }
            "Bottom"    { "1" { "color" "SS_Edge" "offset" "0 0" } }
        }
        "TabActiveBorder"             // the open tab: pressed in, open into its page
        {
            "inset"     "0 0 1 0"
            "Left"      { "1" { "color" "SS_Edge" "offset" "0 0" } "2" { "color" "SS_Sunk1" "offset" "0 0" } }
            "Right"     { "1" { "color" "SS_Edge" "offset" "0 0" } }
            "Top"       { "1" { "color" "SS_Edge" "offset" "0 0" } "2" { "color" "SS_Sunk1" "offset" "0 0" } "3" { "color" "SS_Sunk2" "offset" "0 0" } }
            "Bottom"    { "1" { "color" "Blank" "offset" "0 0" } }
        }
        "FrameBorder"           // every window: an Inset Well panel like the hotbar and the pause menu window. Line borders are 1 px a line in
        {                       // sourcescheme windows, which are laid out in pixels (x1.33 at 1440p), so this holds at any resolution; the old 9-slice
                                // scaled with the screen while the title didn't. Lines paint over the title, so the title bar is the caption fill
                                // (FrameTitleBar.BgColor, painted under the title: 5 to 27 px down and 7 px in at 1080p and below, 6 to 36 at 1440p),
                                // and the lines draw only what the title never reaches: the edge, the top highlight and 4 px of rim above the fill,
                                // 7 px of rim down the sides (meeting the fill), and the rim's dark line and the well's light one at the bottom.
                                // Lines paint left, top, right, bottom, each over the last, so the offsets keep the edge and the highlight. The window
                                // background is the well (Frame.BGColor). FrameBorder_Image below is the old 9-slice.
            "backgroundtype"    "0"     // square: a panel takes its border's background type, and windows' is 2 (rounded)
            "Left"      { "1" { "color" "SS_Edge" "offset" "0 0" } "2" { "color" "SS_Rim" "offset" "1 1" } "3" { "color" "SS_Rim" "offset" "1 1" } "4" { "color" "SS_Rim" "offset" "1 1" } "5" { "color" "SS_Rim" "offset" "1 1" } "6" { "color" "SS_Rim" "offset" "1 1" } "7" { "color" "SS_Rim" "offset" "1 1" } }
            "Top"       { 
                "1" { "color" "SS_Edge" "offset" "0 0" } 
                "2" { "color" "SS_Rim_Top" "offset" "1 1" } 
                "3" { "color" "SS_Rim" "offset" "1 1" } 
                "4" { "color" "SS_Rim" "offset" "1 1" } 
                "5" { "color" "SS_Rim" "offset" "1 1" } 
                "6" { "color" "SS_Rim" "offset" "1 1" } 
                // borders draw over text, so leave this area blank and use FrameTitleBar.BgColor instead
                // "7" {"color" "Blank" "offset" "0 0"}
                // "8" {"color" "Blank" "offset" "0 0"}
                // "9" {"color" "Blank" "offset" "0 0"}
                // "10" {"color" "Blank" "offset" "0 0"}
                // "11" {"color" "Blank" "offset" "0 0"}
                // "12" {"color" "Blank" "offset" "0 0"}
                // "13" {"color" "Blank" "offset" "0 0"}
                // "14" {"color" "Blank" "offset" "0 0"}
                // "15" {"color" "Blank" "offset" "0 0"}
                // "16" {"color" "Blank" "offset" "0 0"}
                // "17" {"color" "Blank" "offset" "0 0"}
                // "18" {"color" "Blank" "offset" "0 0"}
                // "19" {"color" "Blank" "offset" "0 0"}
                // "20" {"color" "Blank" "offset" "0 0"}
                // "21" {"color" "Blank" "offset" "0 0"}
                // "22" {"color" "Blank" "offset" "0 0"}
                // "23" {"color" "Blank" "offset" "0 0"}
                // "24" {"color" "Blank" "offset" "0 0"}
                // "25" {"color" "Blank" "offset" "0 0"}
                // "26" {"color" "Blank" "offset" "0 0"}
                // "27" {"color" "Blank" "offset" "0 0"}
                // "28" {"color" "Blank" "offset" "0 0"}
                // "29" {"color" "Blank" "offset" "0 0"}
                // "30" {"color" "Blank" "offset" "0 0"}
                // "31" {"color" "Blank" "offset" "0 0"}
                // "32" {"color" "Blank" "offset" "0 0"}
                // "33" {"color" "Blank" "offset" "0 0"}
                // "34" {"color" "Blank" "offset" "0 0"}
                // "35" {"color" "Blank" "offset" "0 0"}
                // "36" {"color" "Blank" "offset" "0 0"}
                // "37" {"color" "Blank" "offset" "0 0"}
                // // this only lines up at 1440p
                // "38" {"color" "SS_Rim" "offset" "1 1"}
                // "39" {"color" "SS_Rim" "offset" "1 1"}
                // "40" {"color" "SS_Rim" "offset" "1 1"}
                // "41" {"color" "SS_Rim" "offset" "1 1"}
                // "42" {"color" "SS_Rim" "offset" "1 1"}
                // "43" {"color" "SS_Rim" "offset" "1 1"}
                // "44" {"color" "SS_Rim" "offset" "1 1"}
                // "45" {"color" "SS_Rim_Bottom" "offset" "8 8"}
                // "46" {"color" "SS_Well_Shadow" "offset" "8 8"}
            }
            "Right" { 
                "1" { "color" "SS_Edge" "offset" "0 0" } 
                "2" { "color" "SS_Rim" "offset" "2 1" } 
                "3" { "color" "SS_Rim" "offset" "2 1" } 
                "4" { "color" "SS_Rim" "offset" "2 1" } 
                "5" { "color" "SS_Rim" "offset" "2 1" }
                "6" { "color" "SS_Rim" "offset" "2 1" } 
                "7" { "color" "SS_Rim" "offset" "2 1" }
            }
            "Bottom"{ 
                "1" { "color" "SS_Edge" "offset" "0 0" } 
                "2" { "color" "SS_Rim_Bottom" "offset" "1 1" } 
                "3" { "color" "SS_Rim" "offset" "1 1" } 
                "4" { "color" "SS_Rim" "offset" "1 1" } 
                "5" { "color" "SS_Rim" "offset" "1 1" } 
                "6" { "color" "SS_Rim" "offset" "1 1" } 
                "7" { "color" "SS_Rim" "offset" "1 1" } 
                "8" { "color" "SS_Rim_Top_Dim" "offset" "7 7" }
            }
        }
        "FrameBorder_Image"     // OPTION: the 9-slice (tools/make_frame_border.py), 1 px lines at 1440p. Its rim scales with the screen while the title
                                // doesn't, so it only fits at 1440p. To use it, name it FrameBorder and set Frame.BGColor and Frame.OutOfFocusBGColor to Blank.
        {
            "bordertype"            "scalable_image"
            "backgroundtype"        "0"     // square: a panel takes its border's background type, and windows' is 2 (rounded)
            "image"                 "logos/jh/settings/frame_border"
            "src_corner_width"      "15"    // at 3 px a unit: the 3-unit rim and the well's corner
            "src_corner_height"     "48"    // the 15-unit top rim (centred on the title and the close button) and the well's 1-unit top shadow
            "draw_corner_width"     "5"
            "draw_corner_height"    "16"
        }
        "FrameBorder_Lines"     // OPTION: a HUD Settings menu tile's edge as plain 1 px lines (thinner than the menu's at 1080p and up).
                                // To use it, name it FrameBorder (and the current one something else).
        {                       // Dark then light on the top and left, the next tile's dark line on the right and bottom
            "backgroundtype"    "0"     // square: a panel takes its border's background type, and windows' is 2 (rounded)
            "Left"      { "1" { "color" "SS_Grid_Dark" "offset" "0 0" } "2" { "color" "SS_Grid_Light" "offset" "0 0" } }
            "Top"       { "1" { "color" "SS_Grid_Dark" "offset" "0 0" } "2" { "color" "SS_Grid_Light" "offset" "0 0" } }
            "Right"     { "1" { "color" "SS_Grid_Dark" "offset" "0 0" } }
            "Bottom"    { "1" { "color" "SS_Grid_Dark" "offset" "0 0" } }
        }
    }
    "CustomFontFiles"
    {
        "1"
        {
            "font"          "resource/scheme/fonts/nk57-monospace.scrg-regular.otf"
            "name"          "NK57 Monospace Sc Rg"
        }
        "2"	// main hud font
        {
            "Font"          "resource/scheme/fonts/coolvetica_italic.otf"
            "name"          "Coolvetica Italic"
        }
        "99"
        {
            "Font"      "resource/scheme/fonts/IBMPlexSansCondensed-Regular.ttf"
            "name"      "IBM Plex Sans Condensed Regular" [$WINDOWS]
            "name"      "IBM Plex Sans Condensed" [$LINUX]
        }
    }
}