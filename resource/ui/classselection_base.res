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
		"BGColor_Override"							"IsItTransparentBlack"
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
        "LabelText"									"#JH_Class_Icon_Soldier" // only for when 3D models are off. A plain letter turns into the class name after Casual mode
        "TextAlignment"                             "center"
        "TextInsetX"                                "0"
        "TextInsetY"                                "0"
        "Use_Proportional_Insets"                   "1"
        "Font"                                      "ClassSymbols120"
        "Command"									"joinclass soldier"
        "stayselectedonclick"						"1"
        "selectonhover"								"1"
        "KeyboardInputEnabled"						"0"

        "FGColor"                                   "Button_Icon"
        "fgcolor_override"                          "Button_Icon"
        "DefaultFGColor_Override"                   "Button_Icon"
        "ArmedFGColor_Override"                     "Menu_Accent"
        "DepressedFGColor_Override"                 "Menu_Accent"
        "selectedFGColor_override"                  "Menu_Accent"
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
        "LabelText"									"#JH_Class_Icon_Demoman" // only for when 3D models are off. A plain letter turns into the class name after Casual mode
        "TextAlignment"                             "center"
        "TextInsetX"                                "0"
        "TextInsetY"                                "0"
        "Use_Proportional_Insets"                   "1"
        "Font"                                      "ClassSymbols120"
        "Command"									"joinclass demoman"
        "stayselectedonclick"						"1"
        "selectonhover"								"1"
        "KeyboardInputEnabled"						"0"

        "FGColor"                                   "Button_Icon"
        "fgcolor_override"                          "Button_Icon"
        "DefaultFGColor_Override"                   "Button_Icon"
        "ArmedFGColor_Override"                     "Menu_Accent"
        "DepressedFGColor_Override"                 "Menu_Accent"
        "selectedFGColor_override"                  "Menu_Accent"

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
    // CLASS COUNTS
    //==================================================================================================================================================
    "NumSoldier"
    {
        "ControlName"                               "CExLabel"
        "FieldName"                                 "NumSoldier"
        "XPos"                                      "c158"
        "YPos"                                      "62"
        "ZPos"                                      "9"
        "Wide"                                      "30"
        "Tall"                                      "164"
        "Visible"                                   "1"
        "Enabled"                                   "1"
        "MouseInputEnabled"                         "0"
        "LabelText"                                 "%numSoldier%"
        "TextAlignment"                             "center"
        "Font"                                      "m0refont16"
        "FGColor"                                   "Class_Count"
    }
    "NumSoldierShadow"
    {
        "ControlName"                               "CExLabel"
        "FieldName"                                 "NumSoldierShadow"
        "XPos"                                      "c159"
        "YPos"                                      "63"
        "ZPos"                                      "8"
        "Wide"                                      "30"
        "Tall"                                      "164"
        "Visible"                                   "1"
        "Enabled"                                   "1"
        "MouseInputEnabled"                         "0"
        "LabelText"                                 "%numSoldier%"
        "TextAlignment"                             "center"
        "TextInsetX"                                "0"
        "Use_Proportional_Insets"                   "1"
        "Font"                                      "m0refont16_Shadow"
        "FGColor"                                   "Main_Shadow_Transparent"
    }
    "NumDemoman"
    {
        "ControlName"                               "CExLabel"
        "FieldName"                                 "NumDemoman"
        "XPos"                                      "c158"
        "YPos"                                      "230"
        "ZPos"                                      "9"
        "Wide"                                      "30"
        "Tall"                                      "164"
        "Visible"                                   "1"
        "Enabled"                                   "1"
        "MouseInputEnabled"                         "0"
        "LabelText"                                 "%numDemoman%"
        "TextAlignment"                             "center"
        "Font"                                      "m0refont16"
        "FGColor"                                   "Class_Count"
    }
    "NumDemomanShadow"
    {
        "ControlName"                               "CExLabel"
        "FieldName"                                 "NumDemomanShadow"
        "XPos"                                      "c159"
        "YPos"                                      "231"
        "ZPos"                                      "8"
        "Wide"                                      "30"
        "Tall"                                      "164"
        "Visible"                                   "1"
        "Enabled"                                   "1"
        "MouseInputEnabled"                         "0"
        "LabelText"                                 "%numDemoman%"
        "TextAlignment"                             "center"
        "TextInsetX"                                "0"
        "Use_Proportional_Insets"                   "1"
        "Font"                                      "m0refont16_Shadow"
        "FGColor"                                   "Main_Shadow_Transparent"
    }

    //==================================================================================================================================================
    // TEAMMATES
    // Under the player model. The game fills these in order, and skips you
    //==================================================================================================================================================
    "countImage0"
    {
        "ControlName"								"CTFImagePanel"
        "FieldName"									"countImage0"
        "XPos"										"c-125"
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
        "XPos"										"c-105"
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
        "XPos"										"c-145"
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
        "XPos"										"c-85"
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
        "XPos"										"c-165"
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
        "XPos"										"c-65"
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
        "XPos"										"c-185"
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
        "XPos"										"c-45"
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
        "XPos"										"c-205"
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
        "XPos"										"c-25"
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
        "XPos"										"c-225"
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
    "ScoutShadow"
    {
        "FieldName"                                 "ScoutShadow"
        "Visible"                                   "0"
        "Enabled"                                   "0"
    }
    "SoldierShadow"
    {
        "ControlName"                               "CExLabel"
        "FieldName"                                 "SoldierShadow"
        "XPos"                                      "c-49"
        "YPos"                                      "63"
        "ZPos"                                      "5"
        "Wide"                                      "236"
        "Tall"                                      "164"
        "Visible"                                   "1"
        "Enabled"                                   "1"
        "MouseInputEnabled"                         "0"
        "LabelText"                                 "#JH_Class_Icon_Soldier"
        "TextAlignment"                             "center"
        "TextInsetX"                                "0"
        "Use_Proportional_Insets"                   "1"
        "Font"                                      "ClassSymbols120_Shadow"
        "FGColor"                                   "Main_Shadow_Transparent"
    }
    "PyroShadow"
    {
        "FieldName"                                 "PyroShadow"
        "Visible"                                   "0"
        "Enabled"                                   "0"
    }
    "DemomanShadow"
    {
        "ControlName"                               "CExLabel"
        "FieldName"                                 "DemomanShadow"
        "XPos"                                      "c-49"
        "YPos"                                      "231"
        "ZPos"                                      "5"
        "Wide"                                      "236"
        "Tall"                                      "164"
        "Visible"                                   "1"
        "Enabled"                                   "1"
        "MouseInputEnabled"                         "0"
        "LabelText"                                 "#JH_Class_Icon_Demoman"
        "TextAlignment"                             "center"
        "TextInsetX"                                "0"
        "Use_Proportional_Insets"                   "1"
        "Font"                                      "ClassSymbols120_Shadow"
        "FGColor"                                   "Main_Shadow_Transparent"
    }
    "HeavyWeaponsShadow"
    {
        "FieldName"                                 "HeavyWeaponsShadow"
        "Visible"                                   "0"
        "Enabled"                                   "0"
    }
    "EngineerShadow"
    {
        "FieldName"                                 "EngineerShadow"
        "Visible"                                   "0"
        "Enabled"                                   "0"
    }
    "MedicShadow"
    {
        "FieldName"                                 "MedicShadow"
        "Visible"                                   "0"
        "Enabled"                                   "0"
    }
    "SniperShadow"
    {
        "FieldName"                                 "SniperShadow"
        "Visible"                                   "0"
        "Enabled"                                   "0"
    }
    "SpyShadow"
    {
        "FieldName"                                 "SpyShadow"
        "Visible"                                   "0"
        "Enabled"                                   "0"
    }
    "NumScoutShadow"
    {
        "FieldName"                                 "NumScoutShadow"
        "Visible"                                   "0"
        "Enabled"                                   "0"
    }
    "NumPyroShadow"
    {
        "FieldName"                                 "NumPyroShadow"
        "Visible"                                   "0"
        "Enabled"                                   "0"
    }
    "NumHeavyWeaponsShadow"
    {
        "FieldName"                                 "NumHeavyWeaponsShadow"
        "Visible"                                   "0"
        "Enabled"                                   "0"
    }
    "NumEngineerShadow"
    {
        "FieldName"                                 "NumEngineerShadow"
        "Visible"                                   "0"
        "Enabled"                                   "0"
    }
    "NumMedicShadow"
    {
        "FieldName"                                 "NumMedicShadow"
        "Visible"                                   "0"
        "Enabled"                                   "0"
    }
    "NumSniperShadow"
    {
        "FieldName"                                 "NumSniperShadow"
        "Visible"                                   "0"
        "Enabled"                                   "0"
    }
    "NumSpyShadow"
    {
        "FieldName"                                 "NumSpyShadow"
        "Visible"                                   "0"
        "Enabled"                                   "0"
    }
    // the models are in classselection_models.res and classselection_models_casual.res, which are only loaded while 3D models are on
    "RocketLauncherModel"
    {
        "FieldName"                                 "RocketLauncherModel"
        "Visible"                                   "0"
        "Enabled"                                   "0"
    }
    "StickyLauncherModel"
    {
        "FieldName"                                 "StickyLauncherModel"
        "Visible"                                   "0"
        "Enabled"                                   "0"
    }
    "ScattergunModel"
    {
        "FieldName"                                 "ScattergunModel"
        "Visible"                                   "0"
        "Enabled"                                   "0"
    }
    "FlamethrowerModel"
    {
        "FieldName"                                 "FlamethrowerModel"
        "Visible"                                   "0"
        "Enabled"                                   "0"
    }
    "MinigunModel"
    {
        "FieldName"                                 "MinigunModel"
        "Visible"                                   "0"
        "Enabled"                                   "0"
    }
    "WrenchModel"
    {
        "FieldName"                                 "WrenchModel"
        "Visible"                                   "0"
        "Enabled"                                   "0"
    }
    "MedigunModel"
    {
        "FieldName"                                 "MedigunModel"
        "Visible"                                   "0"
        "Enabled"                                   "0"
    }
    "SniperRifleModel"
    {
        "FieldName"                                 "SniperRifleModel"
        "Visible"                                   "0"
        "Enabled"                                   "0"
    }
    "KnifeModel"
    {
        "FieldName"                                 "KnifeModel"
        "Visible"                                   "0"
        "Enabled"                                   "0"
    }
    "ScoutIcon"
    {
        "FieldName"                                 "ScoutIcon"
        "Visible"                                   "0"
        "Enabled"                                   "0"
    }
    "ScoutIconShadow"
    {
        "FieldName"                                 "ScoutIconShadow"
        "Visible"                                   "0"
        "Enabled"                                   "0"
    }
    "SoldierIcon"
    {
        "FieldName"                                 "SoldierIcon"
        "Visible"                                   "0"
        "Enabled"                                   "0"
    }
    "SoldierIconShadow"
    {
        "FieldName"                                 "SoldierIconShadow"
        "Visible"                                   "0"
        "Enabled"                                   "0"
    }
    "PyroIcon"
    {
        "FieldName"                                 "PyroIcon"
        "Visible"                                   "0"
        "Enabled"                                   "0"
    }
    "PyroIconShadow"
    {
        "FieldName"                                 "PyroIconShadow"
        "Visible"                                   "0"
        "Enabled"                                   "0"
    }
    "DemomanIcon"
    {
        "FieldName"                                 "DemomanIcon"
        "Visible"                                   "0"
        "Enabled"                                   "0"
    }
    "DemomanIconShadow"
    {
        "FieldName"                                 "DemomanIconShadow"
        "Visible"                                   "0"
        "Enabled"                                   "0"
    }
    "HeavyWeaponsIcon"
    {
        "FieldName"                                 "HeavyWeaponsIcon"
        "Visible"                                   "0"
        "Enabled"                                   "0"
    }
    "HeavyWeaponsIconShadow"
    {
        "FieldName"                                 "HeavyWeaponsIconShadow"
        "Visible"                                   "0"
        "Enabled"                                   "0"
    }
    "EngineerIcon"
    {
        "FieldName"                                 "EngineerIcon"
        "Visible"                                   "0"
        "Enabled"                                   "0"
    }
    "EngineerIconShadow"
    {
        "FieldName"                                 "EngineerIconShadow"
        "Visible"                                   "0"
        "Enabled"                                   "0"
    }
    "MedicIcon"
    {
        "FieldName"                                 "MedicIcon"
        "Visible"                                   "0"
        "Enabled"                                   "0"
    }
    "MedicIconShadow"
    {
        "FieldName"                                 "MedicIconShadow"
        "Visible"                                   "0"
        "Enabled"                                   "0"
    }
    "SniperIcon"
    {
        "FieldName"                                 "SniperIcon"
        "Visible"                                   "0"
        "Enabled"                                   "0"
    }
    "SniperIconShadow"
    {
        "FieldName"                                 "SniperIconShadow"
        "Visible"                                   "0"
        "Enabled"                                   "0"
    }
    "SpyIcon"
    {
        "FieldName"                                 "SpyIcon"
        "Visible"                                   "0"
        "Enabled"                                   "0"
    }
    "SpyIconShadow"
    {
        "FieldName"                                 "SpyIconShadow"
        "Visible"                                   "0"
        "Enabled"                                   "0"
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