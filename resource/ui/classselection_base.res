"Resource/UI/ClassSelection.res"
{
//==================================================================================================================================================
// COMMON ELEMENTS
//==================================================================================================================================================

	"Class"
	{
		"ControlName"								"Frame"
		"FieldName"									"Class"
		"XPos"										"0"
		"YPos"										"0"
		"Wide"										"f0"
		"Tall"										"480"
		"Visible"									"1"
		"Enabled"									"1"
	}
	"FullScreenBG"
	{
		"ControlName"								"Panel"
		"FieldName"									"FullScreenBG"
		"XPos"										"0"
		"YPos"										"0"
		"ZPos"										"0"
		"Wide"										"f0"
		"Tall"										"f0"
		"Visible"									"1"
		"Enabled"									"1"
		"PaintBackground"							"1"
		"BGColor_Override"							"TransparentMediumBlack"
	}
    "Void"
	{
		"ControlName"								"Panel"
		"FieldName"									"Void"
		"XPos"										"99999"
		"YPos"										"99999"
		"Wide"										"1"
		"Tall"										"1"
        //"zpos"  "10"
		"Visible"									"0"
		"Enabled"									"0"
        "bgcolor_override"  "red"
	}

	//==================================================================================================================================================
	// 3D PLAYER MODEL
	//==================================================================================================================================================
	"TFPlayerModel"
	{
		"ControlName"								"CTFPlayerModelPanel"
		"FieldName"									"TFPlayerModel"
		"XPos"										"c-318" // at 4:3, a panel that starts off screen is squashed, so this is as wide as it can be
		"YPos"										"20"
		"ZPos"										"5"
		"Wide"										"448"
		"Tall"										"480"
		"Visible"									"1"
		"Enabled"									"1"

		"render_texture"							"0"
		"fov"										"47"
		"Allow_Rot"									"0"

		"PaintBackground"							"0"
		"paintbackgroundenabled"					"0"

		"Model"
		{
			"force_pos"								"1"

			"angles_x"								"0"
			"angles_y"								"180"
			"angles_z"								"0"
			"origin_x"								"200"
			"origin_y"								"5"
			"origin_z"								"-40"
			"frame_origin_x"						"0"
			"frame_origin_y"						"0"
			"frame_origin_z"						"0"
			"spotlight"								"1"

			"modelname"								""
			"vcd"									"class_select.vcd"
		}
	}

//==================================================================================================================================================
// JUMP SPECIFIC ELEMENTS
//==================================================================================================================================================

    "ClassesAnchor"
    {
        "ControlName"								"Panel"
        "FieldName"									"ClassesAnchor"
        "XPos"										"cs-0.5"
        "YPos"										"c-70"
        "Wide"										"1"
        "Tall"										"1"
        //"zpos"  "10"
        "Visible"									"0"
        "Enabled"									"1"
        "bgcolor_override"  "blank"
    }

    //==================================================================================================================================================
    // SOLDIER
    //==================================================================================================================================================
    "Soldier"
    {
        "ControlName"								"CExImageButton"
        "FieldName"									"Soldier"
        "XPos"										"c-50"
        "YPos"										"62"
        "ZPos"										"6" // behind its launcher, so the light is too
        "Wide"										"236"
        "Tall"										"164"
        "Visible"									"1"
        "Enabled"									"1"
        "LabelText"									""
        "Command"									"joinclass soldier"
        "stayselectedonclick"						"1"
        "selectonhover"								"1"
        "KeyboardInputEnabled"						"0"

        "PaintBackground"							"0"
        "border_default"							"NoBorder"
        "border_selected"							"Class_Launcher_Light"

        "SubImage" // the game puts its own class image here while selected
        {
            "Visible"								"0"
            "Wide"									"0"
            "Tall"									"0"
        }
    }
    //==================================================================================================================================================
    // DEMOMAN
    //==================================================================================================================================================
    "Demoman"
    {
        "ControlName"								"CExImageButton"
        "FieldName"									"Demoman"
        "XPos"										"c-50"
        "YPos"										"230"
        "ZPos"										"6" // behind its launcher, so the light is too
        "Wide"										"236"
        "Tall"										"164"
        "Visible"									"1"
        "Enabled"									"1"
        "LabelText"									""
        "Command"									"joinclass demoman"
        "stayselectedonclick"						"1"
        "selectonhover"								"1"
        "KeyboardInputEnabled"						"0"

        "PaintBackground"							"0"
        "border_default"							"NoBorder"
        "border_selected"							"Class_Launcher_Light"

        "SubImage" // the game puts its own class image here while selected
        {
            "Visible"								"0"
            "Wide"									"0"
            "Tall"									"0"
        }
    }

    //==================================================================================================================================================
    // ROTATING LAUNCHERS
    // ui_class01.mdl is an invisible spinning "weapon_bone" (tools/build_weapon_spin.py) that the game's launchers attach to
    //==================================================================================================================================================
    "RocketLauncherModel"
    {
        "ControlName"								"CModelPanel"
        "FieldName"									"RocketLauncherModel"
        "XPos"										"c-50"
        "YPos"										"62"
        "ZPos"										"8"
        "Wide"										"236"
        "Tall"										"164"
        "Visible"									"1"
        "Enabled"									"1"
        "fov"										"31"
        "MouseInputEnabled"							"0"

        "Model"
        {
            "modelname"								"models/vgui/ui_class01.mdl"
            "skin"									"0"
            "angles_x"								"0"
            "angles_y"								"0"
            "angles_z"								"0"
            "origin_x"								"130"
            "origin_y"								"0"
            "origin_z"								"0"
            "spotlight"								"1"

            "animation"
            {
                "name"								"spin"
                "sequence"							"rocketlauncher"
                "default"							"1"
            }
            "attached_model"
            {
                "modelname"							"models/weapons/c_models/c_rocketlauncher/c_rocketlauncher.mdl"
                "skin"								"0"
            }
        }
    }
    "StickyLauncherModel"
    {
        "ControlName"								"CModelPanel"
        "FieldName"									"StickyLauncherModel"
        "XPos"										"c-50"
        "YPos"										"230"
        "ZPos"										"8"
        "Wide"										"236"
        "Tall"										"164"
        "Visible"									"1"
        "Enabled"									"1"
        "fov"										"31"
        "MouseInputEnabled"							"0"

        "Model"
        {
            "modelname"								"models/vgui/ui_class01.mdl"
            "skin"									"0"
            "angles_x"								"0"
            "angles_y"								"0"
            "angles_z"								"0"
            "origin_x"								"130"
            "origin_y"								"0"
            "origin_z"								"0"
            "spotlight"								"1"

            "animation"
            {
                "name"								"spin"
                "sequence"							"stickybomb_launcher"
                "default"							"1"
            }
            "attached_model"
            {
                "modelname"							"models/weapons/c_models/c_stickybomb_launcher/c_stickybomb_launcher.mdl"
                "skin"								"0"
            }
        }
    }

    //==================================================================================================================================================
    // TEAMMATES
    // The game fills these in order, and skips you
    //==================================================================================================================================================
    "countImage0"
    {
        "ControlName"								"CTFImagePanel"
        "FieldName"									"countImage0"
        "XPos"										"c53"
        "YPos"										"408"
        "ZPos"										"4"
        "Wide"										"30"
        "Tall"										"60"
        "Visible"									"0"
        "Enabled"									"1"
    }
    "countImage1"
    {
        "ControlName"								"CTFImagePanel"
        "FieldName"									"countImage1"
        "XPos"										"c73"
        "YPos"										"408"
        "ZPos"										"4"
        "Wide"										"30"
        "Tall"										"60"
        "Visible"									"0"
        "Enabled"									"1"
    }
    "countImage2"
    {
        "ControlName"								"CTFImagePanel"
        "FieldName"									"countImage2"
        "XPos"										"c33"
        "YPos"										"408"
        "ZPos"										"4"
        "Wide"										"30"
        "Tall"										"60"
        "Visible"									"0"
        "Enabled"									"1"
    }
    "countImage3"
    {
        "ControlName"								"CTFImagePanel"
        "FieldName"									"countImage3"
        "XPos"										"c93"
        "YPos"										"408"
        "ZPos"										"4"
        "Wide"										"30"
        "Tall"										"60"
        "Visible"									"0"
        "Enabled"									"1"
    }
    "countImage4"
    {
        "ControlName"								"CTFImagePanel"
        "FieldName"									"countImage4"
        "XPos"										"c13"
        "YPos"										"408"
        "ZPos"										"4"
        "Wide"										"30"
        "Tall"										"60"
        "Visible"									"0"
        "Enabled"									"1"
    }
    "countImage5"
    {
        "ControlName"								"CTFImagePanel"
        "FieldName"									"countImage5"
        "XPos"										"c113"
        "YPos"										"408"
        "ZPos"										"4"
        "Wide"										"30"
        "Tall"										"60"
        "Visible"									"0"
        "Enabled"									"1"
    }
    "countImage6"
    {
        "ControlName"								"CTFImagePanel"
        "FieldName"									"countImage6"
        "XPos"										"c-7"
        "YPos"										"408"
        "ZPos"										"4"
        "Wide"										"30"
        "Tall"										"60"
        "Visible"									"0"
        "Enabled"									"1"
    }
    "countImage7"
    {
        "ControlName"								"CTFImagePanel"
        "FieldName"									"countImage7"
        "XPos"										"c133"
        "YPos"										"408"
        "ZPos"										"4"
        "Wide"										"30"
        "Tall"										"60"
        "Visible"									"0"
        "Enabled"									"1"
    }
    "countImage8"
    {
        "ControlName"								"CTFImagePanel"
        "FieldName"									"countImage8"
        "XPos"										"c-27"
        "YPos"										"408"
        "ZPos"										"4"
        "Wide"										"30"
        "Tall"										"60"
        "Visible"									"0"
        "Enabled"									"1"
    }
    "countImage9"
    {
        "ControlName"								"CTFImagePanel"
        "FieldName"									"countImage9"
        "XPos"										"c153"
        "YPos"										"408"
        "ZPos"										"4"
        "Wide"										"30"
        "Tall"										"60"
        "Visible"									"0"
        "Enabled"									"1"
    }
    "countImage10"
    {
        "ControlName"								"CTFImagePanel"
        "FieldName"									"countImage10"
        "XPos"										"c-47"
        "YPos"										"408"
        "ZPos"										"4"
        "Wide"										"30"
        "Tall"										"60"
        "Visible"									"0"
        "Enabled"									"1"
    }

// CASUAL CLASS SELECTION
// the game selects a class when the mouse is over its button, even a hidden one. A hidden button keeps its old area after
// switching from casual, so the buttons stay visible with no size
    "Scout"
    {
        "FieldName"									"Scout"
        "XPos"										"9999"
        "YPos"										"9999"
        "Wide"										"0"
        "Tall"										"0"
        "Visible"									"1"
        "Enabled"									"0"
    }
    "NumScout"
    {
        "FieldName"									"NumScout"
        "Visible"									"0"
        "Enabled"									"0"
    }
    "NumSoldier"
    {
        "FieldName"									"NumSoldier"
        "Visible"									"0"
        "Enabled"									"0"
    }
    "Pyro"
    {
        "FieldName"									"Pyro"
        "XPos"										"9999"
        "YPos"										"9999"
        "Wide"										"0"
        "Tall"										"0"
        "Visible"									"1"
        "Enabled"									"0"
    }
    "NumPyro"
    {
        "FieldName"									"NumPyro"
        "Visible"									"0"
        "Enabled"									"0"
    }
    "NumDemoman"
    {
        "FieldName"									"NumDemoman"
        "Visible"									"0"
        "Enabled"									"0"
    }
    "HeavyWeapons"
    {
        "FieldName"									"HeavyWeapons"
        "XPos"										"9999"
        "YPos"										"9999"
        "Wide"										"0"
        "Tall"										"0"
        "Visible"									"1"
        "Enabled"									"0"
    }
    "NumHeavyWeapons"
    {
        "FieldName"									"NumHeavyWeapons"
        "Visible"									"0"
        "Enabled"									"0"
    }
    "Engineer"
    {
        "FieldName"									"Engineer"
        "XPos"										"9999"
        "YPos"										"9999"
        "Wide"										"0"
        "Tall"										"0"
        "Visible"									"1"
        "Enabled"									"0"
    }
    "NumEngineer"
    {
        "FieldName"									"NumEngineer"
        "Visible"									"0"
        "Enabled"									"0"
    }
    "Medic"
    {
        "FieldName"									"Medic"
        "XPos"										"9999"
        "YPos"										"9999"
        "Wide"										"0"
        "Tall"										"0"
        "Visible"									"1"
        "Enabled"									"0"
    }
    "NumMedic"
    {
        "FieldName"									"NumMedic"
        "Visible"									"0"
        "Enabled"									"0"
    }
    "Sniper"
    {
        "FieldName"									"Sniper"
        "XPos"										"9999"
        "YPos"										"9999"
        "Wide"										"0"
        "Tall"										"0"
        "Visible"									"1"
        "Enabled"									"0"
    }
    "NumSniper"
    {
        "FieldName"									"NumSniper"
        "Visible"									"0"
        "Enabled"									"0"
    }
    "Spy"
    {
        "FieldName"									"Spy"
        "XPos"										"9999"
        "YPos"										"9999"
        "Wide"										"0"
        "Tall"										"0"
        "Visible"									"1"
        "Enabled"									"0"
    }
    "NumSpy"
    {
        "FieldName"									"NumSpy"
        "Visible"									"0"
        "Enabled"									"0"
    }

//==================================================================================================================================================
// REMOVED ELEMENTS
//==================================================================================================================================================
    "EditLoadoutButton" // dead
        {
            "ControlName"								"CExButton"
            "FieldName"									"EditLoadoutButton"
            "XPos"										"99999"
            "YPos"										"0"
            "ZPos"										"6"
            "Wide"										"65"
            "Tall"										"10"
            "Visible"									"1"
            "Enabled"									"1"
            "LabelText"									"Loadout (&E)"
            "TextAlignment"								"west"
            "Command"									"openloadout"
            "Font"										"m0refont11"
            "stayselectedonclick"						"1"
            "selectonhover"								"1"
            "KeyboardInputEnabled"						"0"

            "PaintBackground"							"0"
            "FGColor"									"White"
            "DefaultFGColor_Override"					"White"
            "ArmedFGColor_Override"						"Class_Selection"
            "DepressedFGColor_Override"					"Class_Selection"
            "selectedFGColor_override"					"Class_Selection"

            "Pin_To_Sibling"							"ClassesAnchor"
        }
    "Random"
        {
            "XPos"										"99999"
            "YPos"										"7"
            "ZPos"										"6"
            "Wide"										"65"
            "Tall"										"11"
            "Visible"									"0"
            "Enabled"									"0"
            "LabelText"									"Random (&R)"
            "TextAlignment"								"west"
            "Command"									"joinclass random"
            "Font"										"m0refont11"
            "stayselectedonclick"						"1"
            "selectonhover"								"1"
            "KeyboardInputEnabled"						"0"

            "PaintBackground"							"0"
            "FGColor"									"White"
            "DefaultFGColor_Override"					"White"
            "ArmedFGColor_Override"						"Class_Selection"
            "DepressedFGColor_Override"					"Class_Selection"
            "selectedFGColor_override"					"Class_Selection"

            "Pin_To_Sibling"							"Void"
            "Pin_Corner_To_Sibling"						"PIN_TOPLEFT"
            "Pin_To_Sibling_Corner"						"PIN_BOTTOMLEFT"
        }
	"ResetButton"
	{
		"ControlName"								"CExButton"
		"FieldName"									"ResetButton"
		"XPos"										"9999"
		"YPos"										"9999"
		"Wide"										"0"
		"Tall"										"0"
		"Visible"									"0"
		"Enabled"									"0"
	}
	"ClassMenuSelect"
	{
		"ControlName"								"CExLabel"
		"FieldName"									"ClassMenuSelect"
		"XPos"										"9999"
		"YPos"										"9999"
		"Wide"										"0"
		"Tall"										"0"
		"Visible"									"0"
		"Enabled"									"0"
	}
	"MenuBG"
	{
		"ControlName"								"CModelPanel"
		"FieldName"									"MenuBG"
		"XPos"										"9999"
		"YPos"										"9999"
		"Wide"										"0"
		"Tall"										"0"
		"Visible"									"0"
		"Enabled"									"0"
	}
	"Hint"
	{
		"ControlName"								"CExLabel"
		"FieldName"									"Hint"
		"XPos"										"9999"
		"YPos"										"9999"
		"Wide"										"0"
		"Tall"										"0"
		"Visible"									"0"
		"Enabled"									"0"
	}
	"ShadedBar"
	{
		"ControlName"								"ImagePanel"
		"FieldName"									"ShadedBar"
		"XPos"										"9999"
		"YPos"										"9999"
		"Wide"										"0"
		"Tall"										"0"
		"Visible"									"0"
		"Enabled"									"0"
	}
	"SysMenu"
	{
		"ControlName"								"Menu"
		"FieldName"									"SysMenu"
		"XPos"										"9999"
		"YPos"										"9999"
		"Wide"										"0"
		"Tall"										"0"
		"Visible"									"0"
		"Enabled"									"0"
	}
	"localPlayerImage"
	{
		"ControlName"								"CTFImagePanel"
		"FieldName"									"localPlayerImage"
		"XPos"										"9999"
		"YPos"										"9999"
		"Wide"										"0"
		"Tall"										"0"
		"Visible"									"0"
		"Enabled"									"0"
	}
	"localPlayerBG"
	{
		"ControlName"								"CTFImagePanel"
		"FieldName"									"localPlayerBG"
		"XPos"										"9999"
		"YPos"										"9999"
		"Wide"										"0"
		"Tall"										"0"
		"Visible"									"0"
		"Enabled"									"0"
	}
	"CountLabel"
	{
		"ControlName"								"CExLabel"
		"FieldName"									"CountLabel"
		"XPos"										"9999"
		"YPos"										"9999"
		"Wide"										"0"
		"Tall"										"0"
		"Visible"									"0"
		"Enabled"									"0"
	}
	"CancelButton"
	{
		"ControlName"								"CExButton"
		"FieldName"									"CancelButton"
		"XPos"										"9999"
		"YPos"										"9999"
		"Wide"										"0"
		"Tall"										"0"
		"Visible"									"0"
		"Enabled"									"0"
	}
	"StartExplanation"
	{
		"ControlName"								"CExplanationPopup"
		"FieldName"									"StartExplanation"
		"XPos"										"9999"
		"YPos"										"9999"
		"Wide"										"0"
		"Tall"										"0"
		"Visible"									"0"
		"Enabled"									"0"
	}
	"Offense"
	{
		"ControlName"								"CExLabel"
		"FieldName"									"Offense"
		"XPos"										"9999"
		"YPos"										"9999"
		"Wide"										"0"
		"Tall"										"0"
		"Visible"									"0"
		"Enabled"									"0"
	}
	"Defense"
	{
		"ControlName"								"CExLabel"
		"FieldName"									"Defense"
		"XPos"										"9999"
		"YPos"										"9999"
		"Wide"										"0"
		"Tall"										"0"
		"Visible"									"0"
		"Enabled"									"0"
	}
	"Support"
	{
		"ControlName"								"CExLabel"
		"FieldName"									"Support"
		"XPos"										"9999"
		"YPos"										"9999"
		"Wide"										"0"
		"Tall"										"0"
		"Visible"									"0"
		"Enabled"									"0"
	}
	"ClassTipsPanel"
	{
		"ControlName"								"CTFClassTipsPanel"
		"FieldName"									"ClassTipsPanel"
		"XPos"										"9999"
		"YPos"										"9999"
		"Wide"										"0"
		"Tall"										"0"
		"Visible"									"0"
		"Enabled"									"0"
	}
	"ClassHighlightPanel"
	{
		"ControlName"								"CExplanationPopup"
		"FieldName"									"ClassHighlightPanel"
		"XPos"										"9999"
		"YPos"										"9999"
		"Wide"										"0"
		"Tall"										"0"
		"Visible"									"0"
		"Enabled"									"0"
	}
}