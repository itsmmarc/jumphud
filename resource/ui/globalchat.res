// The party chat on the main menu, styled like the console window: an Inset Well panel (Button_Panel_Rim, Button_Panel_Rim_Frame) with the
// log and the entry sunk into the well (Menu_Field), cream text and the mono font ("Default" follows the Mono Font setting).
"Resource/UI/GlobalChat.res"
{
	"PartyChat"
	{
		"FieldName"									"PartyChat"
		"Visible"									"1"
		"Enabled"									"1"
		"XPos"										"0"
		"YPos"										"19"	// the game overrides this: MMDashboard's Expanded_Height - 10 (matchmakingdashboard_base.res)
		"ZPos"										"9999"
		"Wide"										"228"
		"Tall"										"140"
		"ProportionalToParent"						"1"
		"KeyboardInputEnabled"						"1"
		"MouseInputEnabled"							"1"
		"PaintBorder"								"0"	// Rim draws it: an image border paints under its own panel's background
		"BGColor_Override"							"Button_Panel_Rim"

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
	"Rim"	// the panel's edge lines
	{
		"ControlName"								"EditablePanel"
		"FieldName"									"Rim"
		"XPos"										"0"
		"YPos"										"0"
		"ZPos"										"2"
		"Wide"										"f0"
		"Tall"										"f0"
		"Visible"									"1"
		"ProportionalToParent"						"1"
		"AutoResize"								"3"	// follows the panel as it opens and closes
		"KeyboardInputEnabled"						"0"
		"MouseInputEnabled"							"0"
		"PaintBackground"							"0"
		"PaintBorder"								"1"
		"Border"									"Button_Panel_Rim_Frame"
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
	"ChatLogAnchor"	// invisible, only positions ChatLog
	{
		"ControlName"								"Panel"
		"FieldName"									"ChatLogAnchor"
		"XPos"										"6"
		"YPos"										"17"
		"ZPos"										"0"
		"Wide"										"1"
		"Tall"										"1"
		"Visible"									"1"
		"ProportionalToParent"						"1"
		"KeyboardInputEnabled"						"0"
		"MouseInputEnabled"							"0"
		"PaintBackground"							"0"
		"PaintBorder"								"0"
	}
	// The game sets the log's Tall to the panel's height - YPos - 15, which would run into the entry. Pinned, YPos is
	// subtracted: the log starts at the anchor's 17 - 12 = 5 and ends 22 above the panel's bottom, inside ChatLogBox
	"ChatLog"
	{
		"FieldName"									"ChatLog"
		"XPos"										"0"
		"YPos"										"12"
		"ZPos"										"1"
		"Wide"										"f10"
		"Tall"										"f27"
		"Visible"									"1"
		"ProportionalToParent"						"1"
		"RoundedCorners"							"0"
		"Font"										"Default"

		"PaintBackground"							"0"
		"PaintBorder"								"0"

		"Pin_To_Sibling"							"ChatLogAnchor"
		"Pin_Corner_To_Sibling"						"PIN_TOPLEFT"
		"Pin_To_Sibling_Corner"						"PIN_TOPLEFT"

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
	"ChatEntry"	// becomes a popup, so an unpinned position counts from the screen: keep it pinned to the box
	{
		"FieldName"									"ChatEntry"
		"XPos"										"-2"
		"YPos"										"0"
		"ZPos"										"1"
		"Wide"										"f10"
		"Tall"										"15"
		"Visible"									"1"
		"ProportionalToParent"						"1"
		"PaintBackground"							"1"	// the typed text is drawn with the background: 0 hides it
		"BGColor_Override"							"Blank"
		"PaintBorder"								"0"
		"FGColor_Override"							"Button_Icon"
		"RoundedCorners"							"0"
		"Font"										"Default"
		"Alpha"										"0"
		"MouseInputEnabled"							"0"

		"Pin_To_Sibling"							"ChatEntryBox"
		"Pin_Corner_To_Sibling"						"PIN_TOPLEFT"
		"Pin_To_Sibling_Corner"						"PIN_TOPLEFT"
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
