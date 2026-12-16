// ==================================================================================================================================================
// PAUSE MENU WINDOW, built by tools/build_menu_window.py from the jumphud-svelte mockup (the Header Bell layout, Inset Well panels).
// Tune values there, or note hand edits before regenerating.
// The friends list's window (HUD Settings > HUD > General > Miscellaneous > Friends List). #based by
// cfg/jumphud/jh_friends.txt only while the setting is on (jh_friends_on), since the list costs performance.
// ==================================================================================================================================================
"Resource/UI/MainMenuOverride.res"
{
	"MainMenuOverride"
	{
		"FriendsList"
		{
			"ControlName"	"EditablePanel"
			"XPos"	"c164"
			"YPos"	"110"
			"ZPos"	"15"
			"Wide"	"136"
			"Tall"	"200"
			"ProportionalToParent"	"1"
			"FriendsWindow"
			{
				"ControlName"	"EditablePanel"
				"XPos"	"0"
				"YPos"	"0"
				"ZPos"	"1"
				"Wide"	"136"
				"Tall"	"200"
				"Visible"	"1"
				"PaintBackground"	"1"
				"BGColor_Override"	"Button_Panel_Rim"
				"Shade"
				{
					"ControlName"	"ImagePanel"
					"XPos"	"0"
					"YPos"	"0"
					"ZPos"	"1"
					"Wide"	"136"
					"Tall"	"200"
					"MouseInputEnabled"	"0"
					"Image"	"logos/jh/hotbar/panel_shade"
					"ScaleImage"	"1"
				}
				"Rim"
				{
					"ControlName"	"EditablePanel"
					"XPos"	"0"
					"YPos"	"0"
					"ZPos"	"2"
					"Wide"	"136"
					"Tall"	"200"
					"MouseInputEnabled"	"0"
					"PaintBackground"	"0"
					"PaintBorder"	"1"
					"border"	"Button_Panel_Rim_Frame"
				}
				"Well"
				{
					"ControlName"	"EditablePanel"
					"XPos"	"3"
					"YPos"	"30"
					"ZPos"	"2"
					"Wide"	"130"
					"Tall"	"167"
					"MouseInputEnabled"	"0"
					"PaintBackground"	"0"
					"PaintBorder"	"1"
					"border"	"Button_Panel_Well_Frame"
				}
				"Header"
				{
					"ControlName"	"EditablePanel"
					"XPos"	"3"
					"YPos"	"3"
					"ZPos"	"3"
					"Wide"	"130"
					"Tall"	"24"
					"MouseInputEnabled"	"0"
					"Face"
					{
						"ControlName"	"ImagePanel"
						"XPos"	"0"
						"YPos"	"0"
						"ZPos"	"1"
						"Wide"	"130"
						"Tall"	"24"
						"MouseInputEnabled"	"0"
						"Image"	"logos/jh/settings/header"
						"ScaleImage"	"1"
					}
					"Plate"
					{
						"ControlName"	"EditablePanel"
						"XPos"	"0"
						"YPos"	"0"
						"ZPos"	"2"
						"Wide"	"130"
						"Tall"	"24"
						"MouseInputEnabled"	"0"
						"PaintBackground"	"0"
						"PaintBorder"	"1"
						"border"	"Menu_Plate_Frame"
					}
					"Title"
					{
						"ControlName"	"CExLabel"
						"XPos"	"6"
						"YPos"	"0"
						"ZPos"	"3"
						"Wide"	"118"
						"Tall"	"24"
						"MouseInputEnabled"	"0"
						"Font"	"Menu_Group"
						"LabelText"	"Friends"
						"TextAlignment"	"west"
						"FGColor"	"Button_Icon"
					}
				}
				"FriendsContainer"
				{
					"ControlName"	"EditablePanel"
					"XPos"	"7"
					"YPos"	"34"
					"ZPos"	"4"
					"Wide"	"122"
					"Tall"	"159"
					"SteamFriendsList"
					{
						"ControlName"	"CSteamFriendsListPanel"
						"XPos"	"0"
						"YPos"	"0"
						"ZPos"	"1"
						"Wide"	"f0"
						"Tall"	"f0"
						"PaintBackground"	"0"
						"columns_count"	"1"
						"inset_x"	"0"
						"inset_y"	"0"
						"row_gap"	"2"
						"column_gap"	"0"
						"restrict_width"	"0"
						"ProportionalToParent"	"1"
						"FriendPanel_KV"
						{
							"Wide"	"116"
							"Tall"	"18"
						}
						"ScrollBar"
						{
							"XPos"	"rs1"
							"YPos"	"0"
							"Wide"	"4"
							"Tall"	"f0"
							"ZPos"	"1000"
							"ProportionalToParent"	"1"
							"nobuttons"	"1"
							"Slider"
							{
								"PaintBackgroundType"	"0"
								"FGColor_Override"	"Button_Panel_Divider"
							}
						}
					}
				}
			}
		}
	}
}
