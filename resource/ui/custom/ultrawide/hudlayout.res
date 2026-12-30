// Move HUD Inward (jh_ultrawide_on): what scripts/layouts/hudlayout_main.res puts at the sides where it is on a 16:9 screen, 427 units from the middle.
// The Tempus side panel's side can be picked, so it's in left.res and right.res.
"ultrawide.res"
{
    "HudDeathNotice"
    {
        "xpos"          "c-213"
    }
    "SlotMenus"    // the slot key menus are 5 in from its left
    {
        "xpos"          "c-427"
    }
    "HudMenu"
    {
        "xpos"          "c-427"
    }
    "HudSpellMenu"
    {
        "xpos"          "c-297"
    }
    "BuildingAnchor"
    {
        "xpos"          "c-437"
    }
    "HudAchievementTracker"
    {
        "xpos"          "c-422"
    }
    "HudInspectPanel"
    {
        "xpos"          "c227"
    }
    "HudVoiceSelfStatus"
    {
        "xpos"          "c385"
    }
    "HudVoiceStatus"
    {
        "xpos"          "c282"
    }
    "QueueHUDStatus"
    {
        "xpos"          "cs-1+422"
    }
}
