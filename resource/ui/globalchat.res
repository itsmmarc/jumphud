// The party chat on the main menu, styled like the console window: an Inset Well panel (Button_Panel_Rim_Frame) with the
// log and the entry sunk into the well (Menu_Field), cream text and the mono font ("Default" follows the Mono Font setting).
"Resource/UI/GlobalChat.res"
{
	"PartyChat"
	{
		"FieldName"									"PartyChat"
		"Visible"									"1"
		"Enabled"									"1"
		"XPos"										"0"
		"YPos"										"20"
		"ZPos"										"9999"
		"Wide"										"228"
		"Tall"										"140"
		"ProportionalToParent"						"1"
		"KeyboardInputEnabled"						"1"
		"MouseInputEnabled"							"1"
		"PaintBorder"								"1"
		"Border"									"Button_Panel_Rim_Frame"
		"BGColor_Override"							"Button_Panel_Background"

		"log_font_small"							"Default"
		"log_font_medium"							"Default"
		"log_font_large"							"Default"

		"chat_color_default"						"Button_Icon"
		"chat_color_player_name"					"Highlight_Color_Bright"
		"chat_color_chat_text"						"Button_Icon"
		"chat_color_party_event"					"Button_Panel_Heading"

		"Collapsed_Height"							"0"
		"Expanded_Height"							"140"
		"Resize_Time"								"0.3"
		"invalidate_parent_on_resize"				"0"
	}
	"ChatLogBox"	// the console's text area
	{
		"ControlName"								"Panel"
		"FieldName"									"ChatLogBox"
		"XPos"										"3"
		"YPos"										"3"
		"ZPos"										"0"
		"Wide"										"f6"
		"Tall"										"f23"
		"Visible"									"1"
		"ProportionalToParent"						"1"
		"KeyboardInputEnabled"						"0"
		"MouseInputEnabled"							"0"
		"PaintBackground"							"1"
		"BGColor_Override"							"Menu_Grid_Frame_Dark"
		"PaintBorder"								"1"
		"Border"									"Menu_Field"
		"RoundedCorners"							"0"
	}
	"ChatLog"
	{
		"FieldName"									"ChatLog"
		"XPos"										"6"
		"YPos"										"5"
		"ZPos"										"1"
		"Wide"										"f10"
		"Tall"										"f27"
		"Visible"									"1"
		"ProportionalToParent"						"1"
		"RoundedCorners"							"0"
		"Font"										"Default"

		"PaintBackground"							"0"
		"PaintBorder"								"0"

		"ScrollBar"
		{
			"FieldName"								"ScrollBar"
			"XPos"									"rs1"
			"YPos"									"0"
			"Tall"									"f0"
			"Wide"									"4"
			"ZPos"									"1000"
			"nobuttons"								"1"
			"ProportionalToParent"					"1"

			"Slider"
			{
				"FGColor_Override"					"Menu_Control"
			}
			"UpButton"
			{
				"ControlName"						"Button"
				"FieldName"							"UpButton"
				"Visible"							"0"
			}
			"DownButton"
			{
				"ControlName"						"Button"
				"FieldName"							"DownButton"
				"Visible"							"0"
			}
		}
	}
	"ChatEntryBox"	// the console's input line
	{
		"ControlName"								"Panel"
		"FieldName"									"ChatEntryBox"
		"XPos"										"3"
		"YPos"										"rs1-3"
		"ZPos"										"0"
		"Wide"										"f6"
		"Tall"										"15"
		"Visible"									"1"
		"ProportionalToParent"						"1"
		"KeyboardInputEnabled"						"0"
		"MouseInputEnabled"							"0"
		"PaintBackground"							"1"
		"BGColor_Override"							"Toggle_Button_Edge"
		"PaintBorder"								"1"
		"Border"									"Menu_Field"
		"RoundedCorners"							"0"
	}
	"ChatEntry"
	{
		"FieldName"									"ChatEntry"
		"XPos"										"5"
		"YPos"										"rs1-3"
		"ZPos"										"1"
		"Wide"										"f10"
		"Tall"										"15"
		"Visible"									"1"
		"ProportionalToParent"						"1"
		"PaintBackground"							"0"
		"PaintBorder"								"0"
		"FGColor_Override"							"Button_Icon"
		"RoundedCorners"							"0"
		"Font"										"Default"
		"Alpha"										"0"
		"MouseInputEnabled"							"0"
	}
	"EntryShadow"
	{
		"ControlName"								"Panel"
		"FieldName"									"EntryShadow"
		"XPos"										"cs-0.5"
		"YPos"										"rs1"
		"ZPos"										"2"
		"Wide"										"f0"
		"Tall"										"15"
		"Visible"									"1"
		"ProportionalToParent"						"1"
		"BGColor_Override"							"Blank"
		"RoundedCorners"							"0"
		"Border"									"NoBorder"

		"KeyboardInputEnabled"						"0"
		"MouseInputEnabled"							"0"
	}
}
