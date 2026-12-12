"Resource/UI/HudItemEffectMeter_ParticleCannon.res"
{
	"HudItemEffectMeter"
	{
        "Xpos"          "cs-0.5"
        "wide"          "50"    // while health is hidden; custom/health/particlecannon.res sets the wide layout

	}
    "ItemEffectMeterLabel"  // disable mangler text
	{
		"Wide"										"0"
		"Tall"										"0"
		"Visible"									"0"
		"Enabled"									"0"
		"LabelText"									""
		"Font"										""
		"DisabledFGColor2_Override"					"blank"
	}

    "Panel1"
	{
		"ControlName"								"EditablePanel"
		"FieldName"									"Panel1"
		"XPos"				"12"

		"YPos"										"1"
        "ZPos"                                      "2"
		"Wide"										"1"
		"Tall"										"4"
        "ProportionalToParent"						"1"
		"Visible"									"1"
		"Enabled"									"1"
        
        "PaintBackground"							"1"
		"PaintBackgroundType"						"0"
		"BGColor_Override"							"TransparentLightestBlack"

        "pin_to_sibling"    "HudItemEffectMeter"
        "pin_corner_to_sibling" "PIN_CENTER_TOP"
        "pin_to_sibling_corner" "PIN_CENTER_TOP"
	}

    "Panel2"
	{
		"ControlName"								"EditablePanel"
		"FieldName"									"Panel2"
		"XPos"			    "25"

		"YPos"										"1"
        "ZPos"                                      "2"
		"Wide"										"1"
		"Tall"										"4"
        "ProportionalToParent"						"1"
		"Visible"									"1"
		"Enabled"									"1"
        
        "PaintBackground"							"1"
		"PaintBackgroundType"						"0"
		"BGColor_Override"							"TransparentLightestBlack"

        "pin_to_sibling"    "HudItemEffectMeter"
        "pin_corner_to_sibling" "PIN_CENTER_TOP"
        "pin_to_sibling_corner" "PIN_CENTER_TOP"
	}

    "Panel3"
	{
		"ControlName"								"EditablePanel"
		"FieldName"									"Panel3"
		"XPos"			    "37"

		"YPos"										"1"
        "ZPos"                                      "2"
		"Wide"										"1"
		"Tall"										"4"
        "ProportionalToParent"						"1"
		"Visible"									"1"
		"Enabled"									"1"
        
        "PaintBackground"							"1"
		"PaintBackgroundType"						"0"
		"BGColor_Override"							"TransparentLightestBlack"

        "pin_to_sibling"    "HudItemEffectMeter"
        "pin_corner_to_sibling" "PIN_CENTER_TOP"
        "pin_to_sibling_corner" "PIN_CENTER_TOP"
	}
}