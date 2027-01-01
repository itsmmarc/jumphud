// The weapon models in Casual mode's class selection. Only loaded while 3D models are on, by classselection_casual.res.
// ui_class01.mdl is an invisible spinning "weapon_bone" (tools/build_weapon_spin.py) that the game's weapons attach to.
// Every panel here also needs a hidden one in classselection_base.res, as TF2 keeps the panels it has made.
"Resource/UI/ClassSelection_Models_Casual.res"
{
    "ScattergunModel"
    {
        "ControlName"                               "CModelPanel"
        "FieldName"                                 "ScattergunModel"
        "XPos"                                      "c-14"
        "YPos"                                      "20"
        "ZPos"                                      "8"
        "Wide"                                      "120"
        "Tall"                                      "38"
        "Visible"                                   "1"
        "Enabled"                                   "1"
        "fov"                                       "31"
        "MouseInputEnabled"                         "0"

        "Model"
        {
            "modelname"                             "models/vgui/ui_class01.mdl" // tools/build_weapon_spin.py
            "skin"                                  "0"
            "angles_x"                              "0"
            "angles_y"                              "0"
            "angles_z"                              "0"
            "origin_x"                              "46.4" // how far away it is, so all the weapons look about as wide
            "origin_y"                              "0"
            "origin_z"                              "0"
            "spotlight"                             "1"

            "animation"
            {
                "name"                              "spin"
                "sequence"                          "scattergun"
                "default"                           "1"
            }
            "attached_model"
            {
                "modelname"                         "models/weapons/c_models/c_scattergun.mdl"
                "skin"                              "0"
            }
        }
    }
    "RocketLauncherModel"
    {
        "ControlName"                               "CModelPanel"
        "FieldName"                                 "RocketLauncherModel"
        "XPos"                                      "c-14"
        "YPos"                                      "58"
        "ZPos"                                      "8"
        "Wide"                                      "120"
        "Tall"                                      "38"
        "Visible"                                   "1"
        "Enabled"                                   "1"
        "fov"                                       "31"
        "MouseInputEnabled"                         "0"

        "Model"
        {
            "modelname"                             "models/vgui/ui_class01.mdl"
            "skin"                                  "0"
            "angles_x"                              "0"
            "angles_y"                              "0"
            "angles_z"                              "0"
            "origin_x"                              "80"
            "origin_y"                              "0"
            "origin_z"                              "0"
            "spotlight"                             "1"

            "animation"
            {
                "name"                              "spin"
                "sequence"                          "rocketlauncher"
                "default"                           "1"
            }
            "attached_model"
            {
                "modelname"                         "models/weapons/c_models/c_rocketlauncher/c_rocketlauncher.mdl"
                "skin"                              "0"
            }
        }
    }
    "FlamethrowerModel"
    {
        "ControlName"                               "CModelPanel"
        "FieldName"                                 "FlamethrowerModel"
        "XPos"                                      "c-14"
        "YPos"                                      "96"
        "ZPos"                                      "8"
        "Wide"                                      "120"
        "Tall"                                      "38"
        "Visible"                                   "1"
        "Enabled"                                   "1"
        "fov"                                       "31"
        "MouseInputEnabled"                         "0"

        "Model"
        {
            "modelname"                             "models/vgui/ui_class01.mdl"
            "skin"                                  "0"
            "angles_x"                              "0"
            "angles_y"                              "0"
            "angles_z"                              "0"
            "origin_x"                              "116"
            "origin_y"                              "0"
            "origin_z"                              "0"
            "spotlight"                             "1"

            "animation"
            {
                "name"                              "spin"
                "sequence"                          "flamethrower"
                "default"                           "1"
            }
            "attached_model"
            {
                "modelname"                         "models/weapons/c_models/c_flamethrower/c_flamethrower.mdl"
                "skin"                              "0"
            }
        }
    }
    "StickyLauncherModel"
    {
        "ControlName"                               "CModelPanel"
        "FieldName"                                 "StickyLauncherModel"
        "XPos"                                      "c-14"
        "YPos"                                      "154"
        "ZPos"                                      "8"
        "Wide"                                      "120"
        "Tall"                                      "38"
        "Visible"                                   "1"
        "Enabled"                                   "1"
        "fov"                                       "31"
        "MouseInputEnabled"                         "0"

        "Model"
        {
            "modelname"                             "models/vgui/ui_class01.mdl"
            "skin"                                  "0"
            "angles_x"                              "0"
            "angles_y"                              "0"
            "angles_z"                              "0"
            "origin_x"                              "51.2"
            "origin_y"                              "0"
            "origin_z"                              "0"
            "spotlight"                             "1"

            "animation"
            {
                "name"                              "spin"
                "sequence"                          "stickybomb_launcher"
                "default"                           "1"
            }
            "attached_model"
            {
                "modelname"                         "models/weapons/c_models/c_stickybomb_launcher/c_stickybomb_launcher.mdl"
                "skin"                              "0"
            }
        }
    }
    "MinigunModel"
    {
        "ControlName"                               "CModelPanel"
        "FieldName"                                 "MinigunModel"
        "XPos"                                      "c-14"
        "YPos"                                      "192"
        "ZPos"                                      "8"
        "Wide"                                      "120"
        "Tall"                                      "38"
        "Visible"                                   "1"
        "Enabled"                                   "1"
        "fov"                                       "31"
        "MouseInputEnabled"                         "0"

        "Model"
        {
            "modelname"                             "models/vgui/ui_class01.mdl"
            "skin"                                  "0"
            "angles_x"                              "0"
            "angles_y"                              "0"
            "angles_z"                              "0"
            "origin_x"                              "100.8"
            "origin_y"                              "0"
            "origin_z"                              "0"
            "spotlight"                             "1"

            "animation"
            {
                "name"                              "spin"
                "sequence"                          "minigun"
                "default"                           "1"
            }
            "attached_model"
            {
                "modelname"                         "models/weapons/c_models/c_minigun/c_minigun.mdl"
                "skin"                              "0"
            }
        }
    }
    "WrenchModel"
    {
        "ControlName"                               "CModelPanel"
        "FieldName"                                 "WrenchModel"
        "XPos"                                      "c-14"
        "YPos"                                      "230"
        "ZPos"                                      "8"
        "Wide"                                      "120"
        "Tall"                                      "38"
        "Visible"                                   "1"
        "Enabled"                                   "1"
        "fov"                                       "31"
        "MouseInputEnabled"                         "0"

        "Model"
        {
            "modelname"                             "models/vgui/ui_class01.mdl"
            "skin"                                  "0"
            "angles_x"                              "0"
            "angles_y"                              "0"
            "angles_z"                              "0"
            "origin_x"                              "43.2"
            "origin_y"                              "0"
            "origin_z"                              "0"
            "spotlight"                             "1"

            "animation"
            {
                "name"                              "spin"
                "sequence"                          "wrench"
                "default"                           "1"
            }
            "attached_model"
            {
                "modelname"                         "models/weapons/c_models/c_wrench/c_wrench.mdl"
                "skin"                              "0"
            }
        }
    }
    "MedigunModel"
    {
        "ControlName"                               "CModelPanel"
        "FieldName"                                 "MedigunModel"
        "XPos"                                      "c-14"
        "YPos"                                      "288"
        "ZPos"                                      "8"
        "Wide"                                      "120"
        "Tall"                                      "38"
        "Visible"                                   "1"
        "Enabled"                                   "1"
        "fov"                                       "31"
        "MouseInputEnabled"                         "0"

        "Model"
        {
            "modelname"                             "models/vgui/ui_class01.mdl"
            "skin"                                  "1" // the medigun without its hose
            "angles_x"                              "0"
            "angles_y"                              "0"
            "angles_z"                              "0"
            "origin_x"                              "60.8"
            "origin_y"                              "0"
            "origin_z"                              "0"
            "spotlight"                             "1"

            "animation"
            {
                "name"                              "spin"
                "sequence"                          "medigun"
                "default"                           "1"
            }
        }
    }
    "SniperRifleModel"
    {
        "ControlName"                               "CModelPanel"
        "FieldName"                                 "SniperRifleModel"
        "XPos"                                      "c-14"
        "YPos"                                      "326"
        "ZPos"                                      "8"
        "Wide"                                      "120"
        "Tall"                                      "38"
        "Visible"                                   "1"
        "Enabled"                                   "1"
        "fov"                                       "31"
        "MouseInputEnabled"                         "0"

        "Model"
        {
            "modelname"                             "models/vgui/ui_class01.mdl"
            "skin"                                  "0"
            "angles_x"                              "0"
            "angles_y"                              "0"
            "angles_z"                              "0"
            "origin_x"                              "92.8"
            "origin_y"                              "0"
            "origin_z"                              "0"
            "spotlight"                             "1"

            "animation"
            {
                "name"                              "spin"
                "sequence"                          "sniperrifle"
                "default"                           "1"
            }
            "attached_model"
            {
                "modelname"                         "models/weapons/c_models/c_sniperrifle/c_sniperrifle.mdl"
                "skin"                              "0"
            }
        }
    }
    "KnifeModel"
    {
        "ControlName"                               "CModelPanel"
        "FieldName"                                 "KnifeModel"
        "XPos"                                      "c-14"
        "YPos"                                      "364"
        "ZPos"                                      "8"
        "Wide"                                      "120"
        "Tall"                                      "38"
        "Visible"                                   "1"
        "Enabled"                                   "1"
        "fov"                                       "31"
        "MouseInputEnabled"                         "0"

        "Model"
        {
            "modelname"                             "models/vgui/ui_class01.mdl"
            "skin"                                  "0"
            "angles_x"                              "0"
            "angles_y"                              "0"
            "angles_z"                              "0"
            "origin_x"                              "23.2"
            "origin_y"                              "0"
            "origin_z"                              "0"
            "spotlight"                             "1"

            "animation"
            {
                "name"                              "spin"
                "sequence"                          "knife"
                "default"                           "1"
            }
            "attached_model"
            {
                "modelname"                         "models/weapons/c_models/c_knife/c_knife.mdl"
                "skin"                              "0"
            }
        }
    }
    // the icons they replace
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
}
