// HUD Settings > General > Chat > Style > Minimal: the chat's colors from before 3.0.0. The fonts stay chatscheme_base.res's.
// #based by cfg/jumphud/jh_chat_scheme.txt (jh_chat_style_minimal), which resource/chatscheme.res loads over chatscheme_base.res.
// The layout is in minimal.res.
"Scheme"
{
    "Colors"
    {
        "DullWhite"                             "142 142 142 255"	// the chat box's background (hud_basechat.cpp fades its alpha 0-127)
        "SS_Button_Text"                        "255 255 255 255"
        "SS_Button_Text_Armed"                  "0 0 0 255"
        "SS_Button_BG"                          "0 0 0 200"
        "SS_Button_BG_Armed"                    "81 181 182 255"
        "SS_CheckButton_Text"                   "255 255 255 255"
        "SS_CheckButton_Text_Armed"             "98 219 220 255"
        "SS_CheckButton_BG"                     "0 0 0 200"
        "SS_CheckButton_Armed"                  "255 255 255 255"	// checkbox tick
        "SS_Label"                              "255 255 255 255"
        "SS_Label_Selected"                     "255 255 255 255"
        "SS_Option_Disabled"                    "150 152 154 255"
        "SS_ScrollBar"                          "255 255 255 50"
        // the borders' lines in chatscheme_base.res: none
        "SS_Edge"                               "0 0 0 0"
        "SS_Bevel"                              "0 0 0 0"
        "SS_Key_Dark"                           "0 0 0 0"
        "SS_Sunk1"                              "0 0 0 0"
        "SS_Sunk2"                              "0 0 0 0"
        "SS_Sunk3"                              "0 0 0 0"
    }
    "BaseSettings"
    {
        "Chat.TypingText"                                       "White"
        "RichText.TextColor"                                    "OffWhite"
        "TextEntry.TextColor"                                   "OffWhite"
        "TextEntry.BgColor"                                     "TransparentBlack"
        "TextEntry.CursorColor"                                 "OffWhite"
        "TFColors.ChatTextYellow"                               "White"
    }
}
