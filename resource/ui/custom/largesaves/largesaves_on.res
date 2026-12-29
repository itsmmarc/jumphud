// ==================================================================================================================================================
// USE LARGE SAVELOC HOTBAR. #based by cfg/jumphud/jh_largesaves.txt while on (jh_largesaves_on), before
// resource/ui/mainmenu_hotbar.res and mainmenu_largesaves.res, so these keys win:
// - the large bar (tools/build_large_saves.py) gets its size: it's 0 x 0 there, since the game sets a gamemenu entry's Visible.
//   Keep Wide/Tall in step with the size the script prints.
// - the hotbar's Saves group and the divider before it hide, and the hotbar narrows.
// ==================================================================================================================================================
"Resource/UI/MainMenuOverride.res"
{
	"MainMenuOverride"
	{
		"LargeSaves"
		{
			"Wide"	"337"
			"Tall"	"81"
		}
		"Hotbar"
		{
			"Wide"	"305"
			"Shade"
			{
				"Wide"	"305"
			}
			"Rim"
			{
				"Wide"	"305"
			}
			"Well"
			{
				"Wide"	"299"
			}
			"Divider2"
			{
				"Visible"	"0"
			}
			"SavesHeading"
			{
				"Visible"	"0"
			}
			"Saves"
			{
				"Visible"	"0"
				"Wide"	"0"
			}
		}
	}
}
