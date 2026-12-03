// ==================================================================================================================================================
// MAIN MENU HOTBAR: defaults for hud_reloadscheme. The logged files (cfg/jumphud/jh_hotbar_*.txt, jh_saveloc_selected.txt, jh_teleloc_selected.txt
// and the shared jh_customization_submenu.txt) load before this, so they win.
// ==================================================================================================================================================
"Scripts/HudLayout.res"
{
    "MainMenuOverride"
    {
        "Hotbar"
        {
            "Speedos"
            {
                "Soldier"
                {
                    "Soldier_On"
                    {
                        "Visible"   "0"
                    }
                }
                "Demo"
                {
                    "Demo_On"
                    {
                        "Visible"   "0"
                    }
                }
                "Bars"
                {
                    "Bars_On"
                    {
                        "Visible"   "0"
                    }
                }
            }
            "Utilities"
            {
                "MapText"
                {
                    "MapText_On"
                    {
                        "Visible"   "1"
                    }
                }
                "Inputs"
                {
                    "Inputs_On"
                    {
                        "Visible"   "0"
                    }
                }
                "MapTime"
                {
                    "MapTime_On"
                    {
                        "Visible"   "1"
                    }
                }
            }
            "Saves"
            {
                "SaveSlot"
                {
                    "SaveSlot_Value"
                    {
                        "LabelText"   "0"
                    }
                }
                "TeleSlot"
                {
                    "TeleSlot_Value"
                    {
                        "LabelText"   "0"
                    }
                }
            }
        }
        "SaveMenu"
        {
            "Visible"   "0"
            "List"
            {
                "Selected"
                {
                    "Pin_To_Sibling"   "Item_0"
                    "Selected_Value"
                    {
                        "LabelText"   "0"
                    }
                }
            }
        }
        "TeleMenu"
        {
            "Visible"   "0"
            "List"
            {
                "Selected"
                {
                    "Pin_To_Sibling"   "Item_0"
                    "Selected_Value"
                    {
                        "LabelText"   "0"
                    }
                }
            }
        }
    }
}
