// ==================================================================================================================================================
// PAUSE MENU WINDOW, built by tools/build_menu_window.py from the jumphud-svelte mockup (the Header Bell layout, Inset Well panels).
// Tune values there, or note hand edits before regenerating.
// The notification tag in the window's title bar: TF2's Notifications_ShowButtonPanel. Loaded only by mainmenuoverride.res,
// because hud_reloadscheme reapplying its %noticount% text shows "%" until the next notification change.
// ==================================================================================================================================================
"Resource/UI/MainMenuOverride.res"
{
	"MainMenuOverride"
	{
		"Notifications_ShowButtonPanel"	// TF2 shows it while there's a notification: the title bar's tag
		{
			"ControlName"	"EditablePanel"
			"FieldName"	"Notifications_ShowButtonPanel"
			"XPos"	"-103"	// a pinned panel's offsets are subtracted from the sibling's corner (tested in-game)
			"YPos"	"-8"
			"ZPos"	"16"
			"Wide"	"24"
			"Tall"	"14"
			"Visible"	"1"
			"Pin_To_Sibling"	"MenuWindow"
			"Pin_Corner_To_Sibling"	"PIN_TOPLEFT"
			"Pin_To_Sibling_Corner"	"PIN_TOPLEFT"
			"Notifications_CountLabel"	// the button shows the count
			{
				"ControlName"	"CExLabel"
				"FieldName"	"Notifications_CountLabel"
				"XPos"	"0"
				"YPos"	"0"
				"ZPos"	"4"
				"Wide"	"0"
				"Tall"	"0"
				"Visible"	"0"
				"Enabled"	"1"
				"MouseInputEnabled"	"0"
				"Font"	"Menu_Count"
				"LabelText"	"%noticount%"
				"FGColor"	"Blank"
			}
			"Notifications_ShowButtonPanel_SB"	// the tag: the accent, the hover face while hovered; the bell is its image
			{
				"ControlName"	"CExImageButton"
				"FieldName"	"Notifications_ShowButtonPanel_SB"
				"XPos"	"0"
				"YPos"	"0"
				"ZPos"	"15"
				"Wide"	"f0"
				"Tall"	"f0"
				"Visible"	"1"
				"Enabled"	"1"
				"ProportionalToParent"	"1"
				"Use_Proportional_Insets"	"1"
				"TextInsetX"	"14"
				"Font"	"Menu_Count"
				"LabelText"	"%noticount%"
				"AllCaps"	"0"
				"TextAlignment"	"west"
				"Command"	"noti_show"
				"ActionSignalLevel"	"2"
				"Sound_Depressed"	"UI/buttonclick.wav"
				"PaintBackground"	"1"
				"PaintBorder"	"0"
				"DefaultFGColor_Override"	"Button_Panel_Background"
				"ArmedFGColor_Override"	"Menu_On_Hover"
				"DepressedFGColor_Override"	"Menu_On_Hover"
				"DefaultBGColor_Override"	"Toggle_Button_Lamp_On"
				"ArmedBGColor_Override"	"Menu_Hover_Background"
				"DepressedBGColor_Override"	"Menu_Hover_Background"
				"image_drawcolor"	"31 32 27 255"
				"image_armedcolor"	"233 247 196 255"
				"image_default"	"logos/jh/window/bell"
				"image_armed"	"logos/jh/window/bell"
				"image_selected"	"logos/jh/window/bell"
				"SubImage"
				{
					"ControlName"	"ImagePanel"
					"FieldName"	"SubImage"
					"XPos"	"4"
					"YPos"	"3"
					"ZPos"	"1"
					"Wide"	"8"
					"Tall"	"8"
					"Visible"	"1"
					"Enabled"	"1"
					"MouseInputEnabled"	"0"
					"ScaleImage"	"1"
				}
			}
		}
	}
}
