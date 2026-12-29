"Resource/UI/HudDemomanPipes_base.res"
{
    "ChargeMeter"
    {
        "ControlName"                   "ContinuousProgressBar"
        "FieldName"                     "ChargeMeter"
        "XPos"                          "cs-0.5"
        "YPos"                          "r160"
        "ZPos"                          "2"
        "Wide"                          "140"
        "Tall"                          "4"
        "Visible"                       "1"
        "Enabled"                       "1"
        "ProportionalToParent"          "1"
    }
    "ChargeLabel"
    {
        "ControlName"                       "CExLabel"
        "FieldName"                         "ChargeLabel"
        "XPos"                              "0"
        "YPos"                              "0"
        "ZPos"                              "3"
        "Wide"                              "140"
        "Tall"                              "0"
        "Visible"                           "1"
        "Enabled"                           "0"
        "ProportionalToParent"              "1"
        "LabelText"                         "#TF_Charge"
        "TextAlignment"                     "south"
        "Font"                              "ScoreboardVerySmall"
        "DisabledFGColor2_Override"         "White"
        "Pin_To_Sibling"                    "ChargeMeter"
        "Pin_Corner_To_Sibling"             "PIN_CENTER_TOP"
        "Pin_To_Sibling_Corner"             "PIN_CENTER_TOP"
    }
    "PipesPresentPanel"
    {
        "ControlName"           "EditablePanel"
        "FieldName"             "PipesPresentPanel"
        "XPos"                  "-3"

        "YPos"                  "27"    // while health is hidden; custom/health/huddemomanpipes.res sets 4

        "ZPos"                  "1"
        "Wide"                  "f0"
        "Tall"                  "f0"
        "Visible"               "0"
        "NumPipesLabel"
        {
            "ControlName"                   "CExLabel"
            "FieldName"                     "NumPipesLabel"
            "XPos"                          "cs-0.5"
            "YPos"                          "c50"
            "ZPos"                          "2"
            "Wide"                          "30"
            "Tall"                          "20"
            "Visible"                       "1"
            "Enabled"                       "1"
            "ProportionalToParent"          "1"
            "LabelText"                     "%activepipes%"
            "TextAlignment"                 "center"
            "Font"                          "Ingame_Medium"
            "FGColor"                       "White"
        }
        "NumPipesLabelDropshadow"
        {
            "ControlName"                   "CExLabel"
            "FieldName"                     "NumPipesLabelDropshadow"
            "XPos"                          "-1"
            "YPos"                          "-1"
            "ZPos"                          "2"
            "Wide"                          "30"
            "Tall"                          "20"
            "Visible"                       "1"
            "Enabled"                       "1"
            "ProportionalToParent"          "1"
            "LabelText"                     "%activepipes%"
            "TextAlignment"                 "center"
            "Font"                          "Ingame_Medium_Shadow"
            "FGColor"                       "Main_Shadow_Transparent"
            "Pin_To_Sibling"                "NumPipesLabel"
        }
        "PipeIcon"
        {
            "ControlName"           "CTFImagePanel"
            "FieldName"             "PipeIcon"
            "XPos"                  "9999"
            "YPos"                  "9999"
            "Wide"                  "0"
            "Tall"                  "0"
            "Visible"               "0"
            "Enabled"               "0"
        }
    }
    // shown by the game instead of PipesPresentPanel while no stickies are out. The labels are hidden unless
    // custom/demopipes/demopipes_zero.res is logged (Show 0 Stickies). They need their own names: the arming color animates
    // NumPipesLabel by name (hudanimations_stickytimer.txt). Position overrides must cover both panels
    "NoPipesPresentPanel"
    {
        "ControlName"           "EditablePanel"
        "FieldName"             "NoPipesPresentPanel"
        "XPos"                  "-3"
        "YPos"                  "27"    // same as PipesPresentPanel
        "ZPos"                  "1"
        "Wide"                  "f0"
        "Tall"                  "f0"
        "Visible"               "0"
        "NoPipesLabel"
        {
            "ControlName"                   "CExLabel"
            "FieldName"                     "NoPipesLabel"
            "XPos"                          "cs-0.5"
            "YPos"                          "c50"
            "ZPos"                          "2"
            "Wide"                          "30"
            "Tall"                          "20"
            "Visible"                       "0"
            "Enabled"                       "1"
            "ProportionalToParent"          "1"
            "LabelText"                     "0"
            "TextAlignment"                 "center"
            "Font"                          "Ingame_Medium"
            "FGColor"                       "White"
        }
        "NoPipesLabelDropshadow"
        {
            "ControlName"                   "CExLabel"
            "FieldName"                     "NoPipesLabelDropshadow"
            "XPos"                          "-1"
            "YPos"                          "-1"
            "ZPos"                          "2"
            "Wide"                          "30"
            "Tall"                          "20"
            "Visible"                       "0"
            "Enabled"                       "1"
            "ProportionalToParent"          "1"
            "LabelText"                     "0"
            "TextAlignment"                 "center"
            "Font"                          "Ingame_Medium_Shadow"
            "FGColor"                       "Main_Shadow_Transparent"
            "Pin_To_Sibling"                "NoPipesLabel"
        }
    }
    // ==================================================================================================================================================
    // REMOVED ELEMENTS
    // ==================================================================================================================================================
    "background"
    {
        "ControlName"           "CTFImagePanel"
        "FieldName"             "background"
        "XPos"                  "9999"
        "YPos"                  "9999"
        "Wide"                  "0"
        "Tall"                  "0"
        "Visible"               "0"
        "Enabled"               "0"
    }
}