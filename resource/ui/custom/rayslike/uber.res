// New casual layout (jh_rayslike_on): Ubercharge in place of ammo. Its bar matches the main charge bar (charge.res).
"uber.res"
{
	"UberAnchor"
	{
		"xpos"	"c157"
		"YPos"	"c65"
	}
	"ChargeLabelBig"
	{
		"xpos"	"0"
		"wide"	"150"
		"textinsetx"	"0"
		"textAlignment"	"center"
		"font"	"Ingame_Huge"
	}
	"ChargeLabelBigShadow"
	{
		"wide"	"150"
		"textinsetx"	"0"
		"textAlignment"	"center"
		"font"	"Ingame_Huge_Shadow"
	}
	"ChargeMeter"
	{
		"YPos"	"r137"
		"Wide"	"120"
	}
	"ChargeMeter1" // Vaccinator: 29 + 29 + 29 + 30 and 3 gaps
	{
		"xpos"	"c-60"
		"ypos"	"r137"
		"wide"	"29"
	}
	"ChargeMeter2"
	{
		"xpos"	"-1" // a gap of 1: pinned offsets subtract
		"wide"	"29"
	}
	"ChargeMeter3"
	{
		"xpos"	"-1"
		"wide"	"29"
	}
	"ChargeMeter4"
	{
		"xpos"	"-1"
		"wide"	"30"
	}
	"ResistIconAnchor"
	{
		"xpos"	"c157"
		"ypos"	"r169"
	}
	"ResistIcon"
	{
		zpos	2
		"wide"	82
		tall	82
	}
}
