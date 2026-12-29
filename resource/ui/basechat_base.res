"Resource/UI/BaseChat.res"
{
	"HudChat"
	{
		"ControlName"								"EditablePanel"
		"FieldName"									"HudChat"
		"XPos"										"5"
		"YPos"										"25"
		"ZPos"										"9"
		"Wide"										"260"
		"Tall"										"120"
		"Visible"									"1"
		"Enabled"									"1"
		"PaintBackground"							"1"
		"PaintBackgroundType"						"2"
        "paintborder"			"0"
		"border"				"NoBorder"
        "RoundedCorners"                            "0"
		"BGColor_Override"							"Black"	// ignored: the game uses chatscheme's DullWhite
	}

	"ChatInputLine"
	{
		"ControlName"								"EditablePanel"
		"FieldName"									"ChatInputLine"
		"XPos"										"4"
		"YPos"										"rs1-2"
		"Wide"										"f8"
		"Tall"										"2"
		"Visible"									"1"
		"Enabled"									"1"
		"PaintBackground"							"0"
		"ProportionalToParent"						"1"
	}

	"ChatFiltersButton"	// the filters don't work, so the button is the chat's background: the game fades it in with typing, up to full alpha.
	{						// Mouse input off, so clicks don't open the filters
		"ControlName"								"Button"
		"FieldName"									"ChatFiltersButton"
		"XPos"										"0"
		"YPos"										"0"
		"ZPos"										"-1"
		"Wide"										"f0"
		"Tall"										"f0"
		"Visible"									"1"
		"Enabled"									"1"
		"MouseInputEnabled"							"0"
		"KeyboardInputEnabled"						"0"
		"ProportionalToParent"						"1"
		"LabelText"									""

		"PaintBackground"							"1"
		"PaintBorder"								"1"	// the window's frame (tools/make_chat_frame.py). It paints before the background, so that's Blank

		"DefaultBGColor_Override"					"Blank"
		"ArmedBGColor_Override"						"Blank"
		"DepressedBGColor_Override"					"Blank"

		"DefaultFGColor_Override"					"Blank"
		"ArmedFGColor_Override"						"Blank"
		"DepressedFGColor_Override"					"Blank"
	}

	"HudChatHistory"
	{
		"ControlName"								"RichText"
		"FieldName"									"HudChatHistory"
		"XPos"										"4"
		"YPos"										"4"
		"Wide"										"f8"
		"Tall"										"75"
		"Wrap"										"1"
		"Visible"									"1"
		"Enabled"									"1"
		"LabelText"									""
		"TextAlignment"								"south-west"
		"Font"										"DefaultVerySmall"
		"maxchars"									"-1"
		"ProportionalToParent"						"1"
		"PaintBackgroundType"						"0"
		"border"				"HistoryBorder"	// the game draws it only while typing
        "RoundedCorners"                            "0"
	}
}