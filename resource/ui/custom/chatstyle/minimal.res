// HUD Settings > General > Chat > Style > Minimal: the chat from before 3.0.0, without the window frame.
// #based by cfg/jumphud/jh_chat_style.txt (jh_chat_style_minimal), which resource/ui/basechat.res loads over basechat_base.res.
// The colors are in minimal_scheme.res.
"Resource/UI/BaseChat.res"
{
	"HudChat"	// first, or the panels below are sized before it is and end up too wide
	{
		"Wide"										"260"
		"RoundedCorners"							"15"	// all four
	}

	"ChatInputLine"
	{
		"XPos"										"5"
		"Wide"										"f10"
	}

	"ChatFiltersButton"	// invisible: without the Default style's frame, it draws nothing
	{
		"PaintBorder"								"0"
	}

	"HudChatHistory"
	{
		"XPos"										"0"
		"YPos"										"0"
		"Wide"										"f0"
		"border"									"FrameBorder"	// draws nothing. Its backgroundtype replaces PaintBackgroundType, and NoBorder's is square
		"PaintBackgroundType"						"2"
		"RoundedCorners"							"3"	// the top two: its fill would square off the chat box's
	}
}
