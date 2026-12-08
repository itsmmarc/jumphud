// Jump Mode's values for the panels mainmenuoverride_casual.res changes, with all their top-level keys
// (copied from matchmakingdashboard_base.res; keep them in step). The pause menu window needs nothing here: mainmenu_window.res
// holds its Jump Mode values. The hotbar's are in mainmenu_hotbar.res.
// #based from scripts/hudlayout.res after jh_mmoverride_casual.txt, so switching back to Jump Mode with hud_reloadscheme undoes Casual Mode.
"Resource/UI/mainmenuoverride_jump.res"
{
    "MainMenuOverride"
    {
        "MMDashboard"
        {
            "Visible"                       "0"
            "Enabled"                       "0"
            "XPos"                          "0"
            "YPos"                          "0"
            "ZPos"                          "10001"
            "Wide"                          "f0"
            "Tall"                          "26"
            "KeyboardInputEnabled"          "0"
            "Collapsed_Height"              "0"
            "Expanded_Height"               "26"
            "Resize_Time"                   "0"
        }
    }
}
