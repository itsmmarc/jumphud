// The scoreboard in Casual Mode. jh_mode_casual (cfg/jh/modes/switch.cfg) logs the #base line that adds it to scoreboard.res.
// jh_scoreboard_stack_c.txt: scoreboard_stacked_casual.res in the Screen Edge layout (cfg/jh/settings/scoreboard.cfg)
// jh_scoreboard_simple.txt: scoreboard_simple.res without Detailed Player Stats
"#base" "../../../../cfg/jumphud/jh_scoreboard_stack_c.txt"
"#base" "../../../../cfg/jumphud/jh_scoreboard_simple.txt"
"#base" "scoreboard_casual_base.res"
"Resource/UI/Scoreboard_Casual.res"
{
    // LocalPlayerStatsPanel is pinned by its top left corner to StatsTop, or in the Screen Edge layout by its bottom right one to
    // StatsBottom. So without the detailed stats (scoreboard_simple.res), only Screen Edge's moves.
    // They have to be in this file: a pin only works if the panel it's pinned to comes first, and the #base files come after this.
    "StatsTop" // LocalPlayerStatsPanel's top left corner
    {
        "ControlName"                       "EditablePanel"
        "FieldName"                         "StatsTop"
        "XPos"                              "c72"
        "YPos"                              "319"
        "Wide"                              "1"
        "Tall"                              "1"
        "Visible"                           "0"
        "if_mvm"
        {
            "XPos"                              "c72"
            "YPos"                              "242"
        }
    }
    "StatsBottom" // LocalPlayerStatsPanel's bottom right corner
    {
        "ControlName"                       "EditablePanel"
        "FieldName"                         "StatsBottom"
        "XPos"                              "r12"
        "YPos"                              "473"
        "Wide"                              "1"
        "Tall"                              "1"
        "Visible"                           "0"
    }
}
