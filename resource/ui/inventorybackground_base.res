"Resource/customization/inventorybackground.res"
{
	"LoadoutCustomBackground"
	{
		"ControlName"								"ImagePanel"
		"FieldName"									"LoadoutCustomBackground"
		"XPos"										"cs-0.5"
		"YPos"										"-38"   // 1080p. The subpages sit in charinfopanel's Sheet, a few units down depending on the height: cfg/jumphud/jh_inventorybg.txt (the Resolution setting, jh_resolution_<height>) sets the YPos that lines up
		"ZPos"										"-3"
		"Wide"										"1150"
		"Tall"										"647"
		"Visible"									"1"
		"Enabled"									"1"
		"Image"										"../console/items_bg.vtf"
		"ScaleImage"								"1"
	}
    "TransparentBackground"
	{
		"ControlName"								"EditablePanel"
		"FieldName"									"TransparentBackground"
		"XPos"										"0"
		"YPos"										"0"
        "ZPos"                                      "-2"
		"Wide"										"1150"
		"Tall"										"647"
        "ProportionalToParent"						"1"
		"Visible"									"1"
		"Enabled"									"1"
        "PaintBackground"							"1"
		"PaintBackgroundType"						"0"
		"BGColor_Override"							"TransparentBlack"
		"InFocus_BGColor_Override"					"TransparentBlack"
		"OutOfFocus_BGColor_Override"				"TransparentBlack"
	}
}
