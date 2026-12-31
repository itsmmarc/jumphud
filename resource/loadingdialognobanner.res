// The loading window on servers without VAC (loadingdialogvac.res is for the others), in 1080p pixels. Its place on screen is fixed.
// TF2 reuses it as the "Disconnected" window: loadingdialogerror*.res has to undo every new key in LoadingDialog.
// Everything has to be on an opaque plate: see-through pixels show the main menu, not the map.
"Resource/LoadingDialogNoBanner.res"
{
	"LoadingDialog"
	{
		"ControlName"					"Frame"
		"fieldName"						"LoadingDialog"
		"xpos"							"322"
		"ypos"							"249"
		"wide"							"424"
		"tall"							"72"
		"visible"						"1"
		"enabled"						"1"
		"setclosebuttonvisible"			"0"
		"titletextinsetX"				"2000"	// hides the title. "settitlebarvisible" "0" would hide it in the "Disconnected" window too
		"titlebarbgcolor_override"		"0 0 0 0"
		"titlebardisabledbgcolor_override"	"0 0 0 0"
		"bgcolor_override"				"0 0 0 0"
		"infocus_bgcolor_override"		"0 0 0 0"
		"outoffocus_bgcolor_override"	"0 0 0 0"
		"paintborder"					"0"
	}
	"Plate"	// has to match LoadingFade in ui/statsummary.res
	{
		"ControlName"					"ImagePanel"
		"fieldName"						"Plate"
		"xpos"							"0"
		"ypos"							"0"
		"zpos"							"-1"
		"wide"							"424"
		"tall"							"72"
		"visible"						"1"
		"enabled"						"1"
		"mouseinputenabled"				"0"
		"fillcolor"						"0 0 0 255"
	}
	"InfoLabel"
	{
		"ControlName"					"Label"
		"fieldName"						"InfoLabel"
		"xpos"							"0"
		"ypos"							"0"
		"wide"							"418"
		"tall"							"28"
		"visible"						"1"
		"enabled"						"1"
		"labelText"						"#GameUI_ParseBaseline"
		"textAlignment"					"west"
		"dulltext"						"0"
		"brighttext"					"0"
		"font"							"LoadingWindow"
	}
	"progress"
	{
		"ControlName"					"ProgressBar"
		"fieldName"						"Progress"
		"xpos"							"0"
		"ypos"							"34"
		"wide"							"320"
		"tall"							"32"
		"visible"						"1"
		"enabled"						"1"
		"fgcolor_override"				"142 194 36 255"	// progress blocks
	}
	"CancelButton"
	{
		"ControlName"					"Button"
		"fieldName"						"CancelButton"
		"xpos"							"328"
		"ypos"							"34"
		"wide"							"90"
		"tall"							"32"
		"zpos"							"1"	// or the window's hidden resize edges take its clicks
		"visible"						"1"
		"enabled"						"1"
		"labelText"						"#GameUI_Cancel"
		"textAlignment"					"center"
		"dulltext"						"0"
		"brighttext"					"0"
		"command"						"Cancel"
		"Default"						"0"
		"font"							"LoadingWindow"
	}
	// Download progress: below the window, so it stays hidden
	"Progress2"
	{
		"ControlName"					"ProgressBar"
		"fieldName"						"Progress2"
		"xpos"							"0"
		"ypos"							"114"
		"wide"							"260"
		"tall"							"24"
		"visible"						"0"
		"enabled"						"1"
	}
	"TimeRemainingLabel"
	{
		"ControlName"					"Label"
		"fieldName"						"TimeRemainingLabel"
		"xpos"							"0"
		"ypos"							"108"
		"wide"							"260"
		"tall"							"24"
		"visible"						"0"
		"enabled"						"1"
		"labelText"						""
		"textAlignment"					"west"
	}
}
