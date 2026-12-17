"Resource/UI/MatchmakingCategoryMapPanel.res"
{
	"MatchmakingCategoryMapPanel"
	{
		"FieldName"									"MatchmakingCategoryMapPanel"
		"XPos"										"0"
		"YPos"										"0"
		"Wide"										"p0.5"
		"Tall"										"18"
		"ProportionalToParent"						"1"

		"Skip_AutoResize"							"1"
	}
	"MapCheckbutton"
	{
		// text-less small checkbox: its box is MarlettSmall's, its text "d" the hover outline while unticked (CheckButton.HighlightFGColor, textinsetx 0)
		"ControlName"								"CExCheckButton"
		"FieldName"									"MapCheckbutton"
		"XPos"										"5"
		"YPos"										"0"
		"ZPos"										"3"
		"Wide"										"f0"
		"Tall"										"18"
		"ProportionalToParent"						"1"
		"LabelText"									"d"
		"TextAlignment"								"west"
		"Font"										"Menu_Check"
		"SmallCheckImage"							"1"

		"Sound_Depressed"							"UI/buttonclickrelease.wav"
		"button_activation_type"					"1"
		"TextInsetX"								"0"
		"FGColor"									"Blank"
		"FGColor_Override"							"Blank"
		"defaultFgColor_override"					"Blank"
		"selectedFgColor_override"					"Blank"
		"depressedFgColor_override"					"Blank"
		"disabledFgColor_override"					"Blank"
		"disabledFgColor2_override"					"Blank"
	}
	"MapNameLabel"
	{
		"ControlName"								"CExLabel"
		"FieldName"									"MapNameLabel"
		"XPos"										"5"
		"YPos"										"-1"
		"ZPos"										"3"
		"Wide"										"f0"
		"Tall"										"20"
		"ProportionalToParent"						"1"
		"LabelText"									"%title_token%"
		"TextAlignment"								"west"
		"Font"										"FontStorePrice"
		"AllCaps"									"1"
		"TextInsetX"								"20"
		"Use_Proportional_Insets"					"1"

		"MouseInputEnabled"							"0"
	}
	"HealthProgressBar"
	{
		"ControlName"								"ContinuousProgressBar"
		"FieldName"									"HealthProgressBar"
		"XPos"										"20"
		"YPos"										"3"
		"Wide"										"f20"
		"Tall"										"f6"
		"ProportionalToParent"						"1"
		"progress"									"0.5"

		"FGColor_Override"							"117 107 94 30"
		"BGColor_Override"							"Blank"
	}
}