// The launcher models in Jump mode's class selection. Only loaded while 3D models are on (jh_classmodels_on in
// cfg/jh/settings/tfsettings.cfg), by classselection.res. In Casual mode it's loaded too, below classselection_casual.res.
// ui_class01.mdl is an invisible spinning "weapon_bone" (tools/build_weapon_spin.py) that the game's launchers attach to.
"Resource/UI/ClassSelection_Models.res"
{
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

    // the class icons they replace
    "Soldier"
    {
        "LabelText"                                 ""
        // an empty label keeps showing the old text without these
        "FGColor"                                   "Blank"
        "fgcolor_override"                          "Blank"
        "DefaultFGColor_Override"                   "Blank"
        "ArmedFGColor_Override"                     "Blank"
        "DepressedFGColor_Override"                 "Blank"
        "selectedFGColor_override"                  "Blank"
    }
    "SoldierShadow"
    {
        "FieldName"                                 "SoldierShadow"
        "Visible"                                   "0"
        "Enabled"                                   "0"
    }
    "Demoman"
    {
        "LabelText"                                 ""
        // an empty label keeps showing the old text without these
        "FGColor"                                   "Blank"
        "fgcolor_override"                          "Blank"
        "DefaultFGColor_Override"                   "Blank"
        "ArmedFGColor_Override"                     "Blank"
        "DepressedFGColor_Override"                 "Blank"
        "selectedFGColor_override"                  "Blank"
    }
    "DemomanShadow"
    {
        "FieldName"                                 "DemomanShadow"
        "Visible"                                   "0"
        "Enabled"                                   "0"
    }
}
