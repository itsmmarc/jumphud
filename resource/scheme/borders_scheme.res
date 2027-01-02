"Scheme"
{
	"Borders"
	{
		"NoBorder"
		{
			"Left"		{ "1" { "color" "Blank" } }
			"Right"		{ "1" { "color" "Blank" } }
			"Top"		{ "1" { "color" "Blank" } }
			"Bottom"	{ "1" { "color" "Blank" } }
		}
        "Toggle_Button_Grid_Round"   // rounds the tile grid's outer corners by 2
        {                            // The colors are in the image, so it's tinted white.
            "bordertype"                "scalable_image"
            "color"                     "White"
            "image"                     "logos/jh/hotbar/grid_round"
            "src_corner_width"          "64"    // pixels in the image
            "src_corner_height"         "64"
            "draw_corner_width"         "4"     // on screen, proportional
            "draw_corner_height"        "4"
        }
        "Toggle_Button_Edge"         // Dev Keys' dark grid edge, 1 px all round, drawn above every layer
        {
            "Left"      { "1" { "color" "Toggle_Button_Edge" "offset" "0 0" } }
            "Right"     { "1" { "color" "Toggle_Button_Edge" "offset" "0 0" } }
            "Top"       { "1" { "color" "Toggle_Button_Edge" "offset" "0 0" } }
            "Bottom"    { "1" { "color" "Toggle_Button_Edge" "offset" "0 0" } }
        }
        // Inset Well panels (the hotbar, the pause menu window). 9-slices made by tools/build_menu_window.py, 1:1 at 1440p.
        "Button_Panel_Rim_Frame"     // the panel's rim
        {
            "bordertype"                "scalable_image"
            "color"                     "White"
            "image"                     "logos/jh/hotbar/panel_rim"
            "src_corner_width"          "6"
            "src_corner_height"         "6"
            "draw_corner_width"         "2"
            "draw_corner_height"        "2"
        }
        "Button_Panel_Well_Frame"    // the well inside the rim
        {
            "bordertype"                "scalable_image"
            "color"                     "White"
            "image"                     "logos/jh/hotbar/panel_well"
            "src_corner_width"          "6"
            "src_corner_height"         "6"
            "draw_corner_width"         "2"
            "draw_corner_height"        "2"
        }
        "Menu_Plate_Frame"           // a title bar on the rim
        {
            "bordertype"                "scalable_image"
            "color"                     "White"
            "image"                     "logos/jh/window/plate"
            "src_corner_width"          "6"
            "src_corner_height"         "6"
            "draw_corner_width"         "2"
            "draw_corner_height"        "2"
        }
        "Toggle_Button_Bevel"        // the key's 1 px top highlight. the Cover layer hides it while on
        {
            "Top"
            {
                "1" { "color" "Blank" "offset" "0 0" }
                "2" { "color" "Toggle_Button_Bevel" "offset" "0 0" }
            }
            "Left"      { "1" { "color" "Blank" } }
            "Right"     { "1" { "color" "Blank" } }
            "Bottom"    { "1" { "color" "Blank" } }
        }
        "Button_Hover_Lamp"          // the hover lamp. Only the image's bottom row of pieces is lamp, so draw_corner_height sets the band's height
        {
            "bordertype"                "scalable_image"
            "color"                     "White"
            "image"                     "logos/jh/hotbar/hover_lamp"
            "src_corner_width"          "32"    // pixels in the image
            "src_corner_height"         "32"
            "draw_corner_width"         "2"     // proportional
            "draw_corner_height"        "2"
        }
        "Button_Press"               // shown while the button is held
        {
            "Top"
            {
                "1" { "color" "0 0 0 200" "offset" "0 0" }
                "2" { "color" "0 0 0 150" "offset" "0 0" }
                "3" { "color" "0 0 0 100" "offset" "0 0" }
                "4" { "color" "0 0 0 60"  "offset" "0 0" }
                "5" { "color" "0 0 0 30"  "offset" "0 0" }
            }
            "Left"
            {
                "1" { "color" "0 0 0 120" "offset" "0 0" }
                "2" { "color" "0 0 0 60"  "offset" "0 0" }
            }
            "Right"     { "1" { "color" "Blank" } }
            "Bottom"    { "1" { "color" "Blank" } }
        }
        "Menu_Tag"                   // a tag's outline, such as Jump only
        {
            "Left"      { "1" { "color" "Menu_Control" "offset" "0 0" } }
            "Right"     { "1" { "color" "Menu_Control" "offset" "0 0" } }
            "Top"       { "1" { "color" "Menu_Control" "offset" "0 0" } }
            "Bottom"    { "1" { "color" "Menu_Control" "offset" "0 0" } }
        }
        "Menu_Tag_Solid"             // the Restart tag's outline, the colour of its fill
        {
            "Left"      { "1" { "color" "Button_Icon" "offset" "0 0" } }
            "Right"     { "1" { "color" "Button_Icon" "offset" "0 0" } }
            "Top"       { "1" { "color" "Button_Icon" "offset" "0 0" } }
            "Bottom"    { "1" { "color" "Button_Icon" "offset" "0 0" } }
        }
        // HUD Settings menu (tools/menu_kit.py, B_*), made by tools/make_menu_borders.py.
        // A key leaves out its right or bottom edge when its neighbour draws one.
        "Menu_Edge_LT"               // a key's edge on its L, T sides
        {
            "Left"      { "1" { "color" "Toggle_Button_Edge" "offset" "0 0" } }
            "Right"     { "1" { "color" "Blank" } }
            "Top"       { "1" { "color" "Toggle_Button_Edge" "offset" "0 0" } }
            "Bottom"    { "1" { "color" "Blank" } }
        }
        "Menu_Edge_LTR"              // a key's edge on its L, T, R sides
        {
            "Left"      { "1" { "color" "Toggle_Button_Edge" "offset" "0 0" } }
            "Right"     { "1" { "color" "Toggle_Button_Edge" "offset" "0 0" } }
            "Top"       { "1" { "color" "Toggle_Button_Edge" "offset" "0 0" } }
            "Bottom"    { "1" { "color" "Blank" } }
        }
        "Menu_Edge_LTB"              // a key's edge on its L, T, B sides
        {
            "Left"      { "1" { "color" "Toggle_Button_Edge" "offset" "0 0" } }
            "Right"     { "1" { "color" "Blank" } }
            "Top"       { "1" { "color" "Toggle_Button_Edge" "offset" "0 0" } }
            "Bottom"    { "1" { "color" "Toggle_Button_Edge" "offset" "0 0" } }
        }
        "Menu_Raised"                // a key's highlight and shadow line, inside its top and bottom edges
        {
            "Left"      { "1" { "color" "Blank" } }
            "Right"     { "1" { "color" "Blank" } }
            "Top"       { "1" { "color" "Blank" "offset" "0 0" } "2" { "color" "Toggle_Button_Bevel" "offset" "0 0" } }
            "Bottom"    { "1" { "color" "Blank" "offset" "0 0" } "2" { "color" "Menu_Key_Dark" "offset" "0 0" } }
        }
        "Menu_Raised_Open"           // the same for a key with no bottom edge (a grid key above another)
        {
            "Left"      { "1" { "color" "Blank" } }
            "Right"     { "1" { "color" "Blank" } }
            "Top"       { "1" { "color" "Blank" "offset" "0 0" } "2" { "color" "Toggle_Button_Bevel" "offset" "0 0" } }
            "Bottom"    { "1" { "color" "Menu_Key_Dark" "offset" "0 0" } }
        }
        "Menu_Raised_Hover"          // a hovered key's highlight. Its lamp covers the shadow line
        {
            "Left"      { "1" { "color" "Blank" } }
            "Right"     { "1" { "color" "Blank" } }
            "Top"       { "1" { "color" "Blank" "offset" "0 0" } "2" { "color" "Menu_Hover_Bevel" "offset" "0 0" } }
            "Bottom"    { "1" { "color" "Blank" } }
        }
        "Menu_Button"                // a standalone key: its edge, highlight and shadow line
        {
            "Left"      { "1" { "color" "Toggle_Button_Edge" "offset" "0 0" } }
            "Right"     { "1" { "color" "Toggle_Button_Edge" "offset" "0 0" } }
            "Top"       { "1" { "color" "Toggle_Button_Edge" "offset" "0 0" } "2" { "color" "Toggle_Button_Bevel" "offset" "0 0" } }
            "Bottom"    { "1" { "color" "Toggle_Button_Edge" "offset" "0 0" } "2" { "color" "Menu_Key_Dark" "offset" "0 0" } }
        }
        "Menu_Button_Hover"          // a hovered button: outlined in the hover colour
        {
            "Left"      { "1" { "color" "Menu_Hover_Edge" "offset" "0 0" } }
            "Right"     { "1" { "color" "Menu_Hover_Edge" "offset" "0 0" } }
            "Top"       { "1" { "color" "Menu_Hover_Edge" "offset" "0 0" } "2" { "color" "Menu_Hover_Bevel" "offset" "0 0" } }
            "Bottom"    { "1" { "color" "Menu_Hover_Edge" "offset" "0 0" } }
        }
        "Menu_Danger_Hover"          // a hovered danger key (Reset All, Close, a confirm button): outlined in red
        {
            "Left"      { "1" { "color" "Menu_Danger" "offset" "0 0" } }
            "Right"     { "1" { "color" "Menu_Danger" "offset" "0 0" } }
            "Top"       { "1" { "color" "Menu_Danger" "offset" "0 0" } "2" { "color" "Menu_Danger_Bevel" "offset" "0 0" } }
            "Bottom"    { "1" { "color" "Menu_Danger" "offset" "0 0" } }
        }
        "Menu_Button_Down"           // a button sunk in: open, or held
        {
            "Left"      { "1" { "color" "Toggle_Button_Edge" "offset" "0 0" } "2" { "color" "0 0 0 120" "offset" "0 0" } "3" { "color" "0 0 0 60" "offset" "0 0" } }
            "Right"     { "1" { "color" "Toggle_Button_Edge" "offset" "0 0" } }
            "Top"       { "1" { "color" "Toggle_Button_Edge" "offset" "0 0" } "2" { "color" "0 0 0 200" "offset" "0 0" } "3" { "color" "0 0 0 150" "offset" "0 0" } "4" { "color" "0 0 0 100" "offset" "0 0" } "5" { "color" "0 0 0 60" "offset" "0 0" } "6" { "color" "0 0 0 30" "offset" "0 0" } }
            "Bottom"    { "1" { "color" "Toggle_Button_Edge" "offset" "0 0" } }
        }
        "Menu_Field"                 // a text box or log sunk into a well
        {
            "Left"      { "1" { "color" "Toggle_Button_Edge" "offset" "0 0" } "2" { "color" "0 0 0 120" "offset" "0 0" } "3" { "color" "0 0 0 60" "offset" "0 0" } }
            "Right"     { "1" { "color" "Toggle_Button_Edge" "offset" "0 0" } }
            "Top"       { "1" { "color" "Toggle_Button_Edge" "offset" "0 0" } "2" { "color" "0 0 0 120" "offset" "0 0" } "3" { "color" "0 0 0 60" "offset" "0 0" } "4" { "color" "0 0 0 30" "offset" "0 0" } }
            "Bottom"    { "1" { "color" "Toggle_Button_Edge" "offset" "0 0" } }
        }
        "Menu_Tile"                  // a radio tile's frame: one line all round (2 px at 1080p)
        {
            "Left"      { "1" { "color" "Toggle_Button_Edge" "offset" "0 0" } }
            "Right"     { "1" { "color" "Toggle_Button_Edge" "offset" "0 0" } }
            "Top"       { "1" { "color" "Toggle_Button_Edge" "offset" "0 0" } }
            "Bottom"    { "1" { "color" "Toggle_Button_Edge" "offset" "0 0" } }
        }
        "Menu_Tile_Hover"            // a hovered tile's frame, lit dimly
        {
            "Left"      { "1" { "color" "Menu_Tile_Hover" "offset" "0 0" } }
            "Right"     { "1" { "color" "Menu_Tile_Hover" "offset" "0 0" } }
            "Top"       { "1" { "color" "Menu_Tile_Hover" "offset" "0 0" } }
            "Bottom"    { "1" { "color" "Toggle_Button_Edge" "offset" "0 0" } }
        }
        "Menu_Tile_Selected"         // the selected tile's frame, lit, with the edge below its lamp
        {
            "Left"      { "1" { "color" "Toggle_Button_Lamp_On" "offset" "0 0" } }
            "Right"     { "1" { "color" "Toggle_Button_Lamp_On" "offset" "0 0" } }
            "Top"       { "1" { "color" "Toggle_Button_Lamp_On" "offset" "0 0" } }
            "Bottom"    { "1" { "color" "Toggle_Button_Edge" "offset" "0 0" } }
        }
        "Menu_Bar_Highlight"         // a tile's name bar: its highlight, above the click
        {
            "Left"      { "1" { "color" "Blank" } }
            "Right"     { "1" { "color" "Blank" } }
            "Top"       { "1" { "color" "Blank" "offset" "0 0" } "2" { "color" "Toggle_Button_Bevel" "offset" "0 0" } }
            "Bottom"    { "1" { "color" "Blank" } }
        }
        "Menu_Bar_Shade"             // a tile's name bar: its shadow line, below the click so the hover lamp covers it
        {
            "Left"      { "1" { "color" "Blank" } }
            "Right"     { "1" { "color" "Blank" } }
            "Top"       { "1" { "color" "Blank" } }
            "Bottom"    { "1" { "color" "Blank" "offset" "0 0" } "2" { "color" "Menu_Key_Dark" "offset" "0 0" } }
        }
        "Menu_Swatch"                // a colour control: a light outline, a highlight and soft shading at the bottom
        {
            "Left"      { "1" { "color" "Menu_Control" "offset" "0 0" } }
            "Right"     { "1" { "color" "Menu_Control" "offset" "0 0" } }
            "Top"       { "1" { "color" "Menu_Control" "offset" "0 0" } "2" { "color" "Menu_Swatch_Shine" "offset" "0 0" } }
            "Bottom"    { "1" { "color" "Menu_Control" "offset" "0 0" } "2" { "color" "Menu_Swatch_Shade" "offset" "0 0" } "3" { "color" "Menu_Swatch_Shade2" "offset" "0 0" } "4" { "color" "Menu_Swatch_Shade3" "offset" "0 0" } }
        }
        "Menu_Swatch_Open"           // a colour control while its picker is open: lit outline, sunk in
        {
            "Left"      { "1" { "color" "Toggle_Button_Lamp_On" "offset" "0 0" } "2" { "color" "0 0 0 120" "offset" "0 0" } "3" { "color" "0 0 0 60" "offset" "0 0" } }
            "Right"     { "1" { "color" "Toggle_Button_Lamp_On" "offset" "0 0" } }
            "Top"       { "1" { "color" "Toggle_Button_Lamp_On" "offset" "0 0" } "2" { "color" "0 0 0 200" "offset" "0 0" } "3" { "color" "0 0 0 150" "offset" "0 0" } "4" { "color" "0 0 0 100" "offset" "0 0" } "5" { "color" "0 0 0 60" "offset" "0 0" } "6" { "color" "0 0 0 30" "offset" "0 0" } }
            "Bottom"    { "1" { "color" "Toggle_Button_Lamp_On" "offset" "0 0" } }
        }
        "Menu_Swatch_Hover"          // a hovered colour control, on a panel 1 unit bigger
        {
            "Left"      { "1" { "color" "Menu_Hover_Edge" "offset" "0 0" } "2" { "color" "Menu_Hover_Edge" "offset" "0 0" } "3" { "color" "Menu_Hover_Edge" "offset" "0 0" } }
            "Right"     { "1" { "color" "Menu_Hover_Edge" "offset" "0 0" } "2" { "color" "Menu_Hover_Edge" "offset" "0 0" } "3" { "color" "Menu_Hover_Edge" "offset" "0 0" } }
            "Top"       { "1" { "color" "Menu_Hover_Edge" "offset" "0 0" } "2" { "color" "Menu_Hover_Edge" "offset" "0 0" } "3" { "color" "Menu_Hover_Edge" "offset" "0 0" } }
            "Bottom"    { "1" { "color" "Menu_Hover_Edge" "offset" "0 0" } "2" { "color" "Menu_Hover_Edge" "offset" "0 0" } "3" { "color" "Menu_Hover_Edge" "offset" "0 0" } }
        }
        "Menu_Swatch_Small"          // a list item's swatch
        {
            "Left"      { "1" { "color" "Button_Panel_Divider" "offset" "0 0" } }
            "Right"     { "1" { "color" "Button_Panel_Divider" "offset" "0 0" } }
            "Top"       { "1" { "color" "Button_Panel_Divider" "offset" "0 0" } }
            "Bottom"    { "1" { "color" "Button_Panel_Divider" "offset" "0 0" } }
        }
        "Menu_Check"                 // an unticked checkbox's outline
        {
            "Left"      { "1" { "color" "Menu_Control" "offset" "0 0" } }
            "Right"     { "1" { "color" "Menu_Control" "offset" "0 0" } }
            "Top"       { "1" { "color" "Menu_Control" "offset" "0 0" } }
            "Bottom"    { "1" { "color" "Menu_Control" "offset" "0 0" } }
        }
        "Menu_Lit"                   // a lit key (a confirm button): edge, bright highlight and shadow line
        {
            "Left"      { "1" { "color" "Toggle_Button_Edge" "offset" "0 0" } }
            "Right"     { "1" { "color" "Toggle_Button_Edge" "offset" "0 0" } }
            "Top"       { "1" { "color" "Toggle_Button_Edge" "offset" "0 0" } "2" { "color" "Menu_Lit_Bevel" "offset" "0 0" } }
            "Bottom"    { "1" { "color" "Toggle_Button_Edge" "offset" "0 0" } "2" { "color" "Menu_Lit_Dark" "offset" "0 0" } }
        }
        "Menu_Lit_Raised"            // a lit key's highlight and shadow line, inside its edge (a separate border above)
        {
            "Left"      { "1" { "color" "Blank" } }
            "Right"     { "1" { "color" "Blank" } }
            "Top"       { "1" { "color" "Blank" "offset" "0 0" } "2" { "color" "Menu_Lit_Bevel" "offset" "0 0" } }
            "Bottom"    { "1" { "color" "Blank" "offset" "0 0" } "2" { "color" "Menu_Lit_Dark" "offset" "0 0" } }
        }
        "Menu_Item_Hover"            // a hovered list item or glyph cell: highlight and shadow line
        {
            "Left"      { "1" { "color" "Blank" } }
            "Right"     { "1" { "color" "Blank" } }
            "Top"       { "1" { "color" "Menu_Hover_Bevel" "offset" "0 0" } }
            "Bottom"    { "1" { "color" "Menu_Key_Dark" "offset" "0 0" } }
        }
        "Menu_Line_Top"              // a line under a popover's heading
        {
            "Left"      { "1" { "color" "Blank" } }
            "Right"     { "1" { "color" "Blank" } }
            "Top"       { "1" { "color" "Button_Panel_Divider" "offset" "0 0" } }
            "Bottom"    { "1" { "color" "Blank" } }
        }
        "Menu_Line_Bottom"           // a list group heading's line, flush with the item below
        {
            "Left"      { "1" { "color" "Blank" } }
            "Right"     { "1" { "color" "Blank" } }
            "Top"       { "1" { "color" "Blank" } }
            "Bottom"    { "1" { "color" "Button_Panel_Divider" "offset" "0 0" } }
        }
        "Menu_Line_Left"             // the line between the menu's columns
        {
            "Left"      { "1" { "color" "Button_Panel_Divider" "offset" "0 0" } }
            "Right"     { "1" { "color" "Blank" } }
            "Top"       { "1" { "color" "Blank" } }
            "Bottom"    { "1" { "color" "Blank" } }
        }
        "Menu_Header"                // the menu header: a highlight inside the menu's edge, and an edge below
        {
            "Left"      { "1" { "color" "Blank" } }
            "Right"     { "1" { "color" "Blank" } }
            "Top"       { "1" { "color" "Blank" "offset" "0 0" } "2" { "color" "Menu_Header_Shine" "offset" "0 0" } }
            "Bottom"    { "1" { "color" "Toggle_Button_Edge" "offset" "0 0" } }
        }
        "Menu_Section_Head"          // a section header's highlight
        {
            "Left"      { "1" { "color" "Blank" } }
            "Right"     { "1" { "color" "Blank" } }
            "Top"       { "1" { "color" "Menu_Section_Shine" "offset" "0 0" } }
            "Bottom"    { "1" { "color" "Blank" } }
        }
        "Menu_Section_Recess"        // a section header recessed like the title bar
        {
            "bordertype"                "scalable_image"
            "color"                     "White"
            "image"                     "logos/jh/settings/section_recess"
            "src_corner_width"          "6"
            "src_corner_height"         "6"
            "draw_corner_width"         "2"
            "draw_corner_height"        "2"
        }
        "Menu_Column_Line"           // the line between the list and the preview column
        {
            "bordertype"                "scalable_image"
            "color"                     "White"
            "image"                     "logos/jh/settings/column_line"
            "src_corner_width"          "6"
            "src_corner_height"         "6"
            "draw_corner_width"         "2"
            "draw_corner_height"        "2"
        }
        "Menu_Footer_Frame"          // the footer's edge all round
        {
            "bordertype"                "scalable_image"
            "color"                     "White"
            "image"                     "logos/jh/settings/footer_frame"
            "src_corner_width"          "6"
            "src_corner_height"         "6"
            "draw_corner_width"         "2"
            "draw_corner_height"        "2"
        }
        "Menu_Panels_Shadow"         // the shadow line under image tiles' own panels
        {
            "Left"      { "1" { "color" "Blank" } }
            "Right"     { "1" { "color" "Blank" } }
            "Top"       { "1" { "color" "Menu_Grid_Section_Dark" "offset" "0 0" } }
            "Bottom"    { "1" { "color" "Blank" } }
        }
        "Menu_Grid_Frame_H"          // a gap between the menu's background panels: dark then light, on a 2-unit panel
        {
            "Left"      { "1" { "color" "Blank" } }
            "Right"     { "1" { "color" "Blank" } }
            "Top"       { "1" { "color" "Menu_Grid_Frame_Dark" "offset" "0 0" } "2" { "color" "Menu_Grid_Frame_Light" "offset" "0 0" } }
            "Bottom"    { "1" { "color" "Blank" } }
        }
        "Menu_Grid_Frame_V"          // the same, upright
        {
            "Left"      { "1" { "color" "Menu_Grid_Frame_Dark" "offset" "0 0" } "2" { "color" "Menu_Grid_Frame_Light" "offset" "0 0" } }
            "Right"     { "1" { "color" "Blank" } }
            "Top"       { "1" { "color" "Blank" } }
            "Bottom"    { "1" { "color" "Blank" } }
        }
        "Menu_Grid_Section_H"        // a gap between an open section's panels: dark then light, on a 2-unit panel
        {
            "Left"      { "1" { "color" "Blank" } }
            "Right"     { "1" { "color" "Blank" } }
            "Top"       { "1" { "color" "Menu_Grid_Section_Dark" "offset" "0 0" } "2" { "color" "Menu_Grid_Section_Light" "offset" "0 0" } }
            "Bottom"    { "1" { "color" "Blank" } }
        }
        "Menu_Grid_Section_V"        // the same, upright
        {
            "Left"      { "1" { "color" "Menu_Grid_Section_Dark" "offset" "0 0" } "2" { "color" "Menu_Grid_Section_Light" "offset" "0 0" } }
            "Right"     { "1" { "color" "Blank" } }
            "Top"       { "1" { "color" "Blank" } }
            "Bottom"    { "1" { "color" "Blank" } }
        }
        "Class_Launcher_Light"       // behind the selected launcher in the Jump class menu (tools/make_classmenu_textures.py)
        {
            "bordertype"                "scalable_image"
            "color"                     "White"
            "image"                     "logos/jh/classmenu/launcher_light"
            "src_corner_width"          "2"
            "src_corner_height"         "2"
            "draw_corner_width"         "1"
            "draw_corner_height"        "1"
        }
        "Class_Row_Light"       // behind the selected class in the Casual class menu (tools/make_classmenu_textures.py)
        {
            "bordertype"                "scalable_image"
            "color"                     "Class_Light"
            "image"                     "logos/jh/classmenu/row_light"
            "src_corner_width"          "2"
            "src_corner_height"         "2"
            "draw_corner_width"         "1"
            "draw_corner_height"        "1"
        }
        "Team_Light"       // behind a hovered button without a slab in the team menu
        {
            "bordertype"                "scalable_image"
            "color"                     "Class_Light"
            "image"                     "logos/jh/classmenu/text_light"
            "src_corner_width"          "2"
            "src_corner_height"         "2"
            "draw_corner_width"         "1"
            "draw_corner_height"        "1"
        }
        "Team_Light_Blue"
        {
            "bordertype"                "scalable_image"
            "color"                     "Team_Blue_Light"
            "image"                     "logos/jh/classmenu/logo_light"
            "src_corner_width"          "2"
            "src_corner_height"         "2"
            "draw_corner_width"         "1"
            "draw_corner_height"        "1"
        }
        "Team_Light_Red"
        {
            "bordertype"                "scalable_image"
            "color"                     "Team_Red_Light"
            "image"                     "logos/jh/classmenu/logo_light"
            "src_corner_width"          "2"
            "src_corner_height"         "2"
            "draw_corner_width"         "1"
            "draw_corner_height"        "1"
        }
        // The MvM upgrade station's buttons (tools/build_upgrade_menu.py). The images are whole buttons, 36 tall, or 24 (_24)
        "Upgrade_Key"
        {
            "bordertype"                "scalable_image"
            "paintfirst"                "1"
            "color"                     "White"
            "image"                     "logos/jh/mvm/upgrades/key"
            "src_corner_width"          "36"
            "src_corner_height"         "36"
            "draw_corner_width"         "12"
            "draw_corner_height"        "12"
        }
        "Upgrade_Key_Hover"
        {
            "bordertype"                "scalable_image"
            "paintfirst"                "1"
            "color"                     "White"
            "image"                     "logos/jh/mvm/upgrades/key_hover"
            "src_corner_width"          "36"
            "src_corner_height"         "36"
            "draw_corner_width"         "12"
            "draw_corner_height"        "12"
        }
        "Upgrade_Key_Down"
        {
            "bordertype"                "scalable_image"
            "paintfirst"                "1"
            "color"                     "White"
            "image"                     "logos/jh/mvm/upgrades/key_down"
            "src_corner_width"          "36"
            "src_corner_height"         "36"
            "draw_corner_width"         "12"
            "draw_corner_height"        "12"
        }
        "Upgrade_Key_24"
        {
            "bordertype"                "scalable_image"
            "paintfirst"                "1"
            "color"                     "White"
            "image"                     "logos/jh/mvm/upgrades/key_24"
            "src_corner_width"          "36"
            "src_corner_height"         "36"
            "draw_corner_width"         "12"
            "draw_corner_height"        "12"
        }
        "Upgrade_Key_Hover_24"
        {
            "bordertype"                "scalable_image"
            "paintfirst"                "1"
            "color"                     "White"
            "image"                     "logos/jh/mvm/upgrades/key_hover_24"
            "src_corner_width"          "36"
            "src_corner_height"         "36"
            "draw_corner_width"         "12"
            "draw_corner_height"        "12"
        }
        "Upgrade_Key_Down_24"
        {
            "bordertype"                "scalable_image"
            "paintfirst"                "1"
            "color"                     "White"
            "image"                     "logos/jh/mvm/upgrades/key_down_24"
            "src_corner_width"          "36"
            "src_corner_height"         "36"
            "draw_corner_width"         "12"
            "draw_corner_height"        "12"
        }
        "Upgrade_Danger_Hover"
        {
            "bordertype"                "scalable_image"
            "paintfirst"                "1"
            "color"                     "White"
            "image"                     "logos/jh/mvm/upgrades/danger_hover"
            "src_corner_width"          "36"
            "src_corner_height"         "36"
            "draw_corner_width"         "12"
            "draw_corner_height"        "12"
        }
        "Upgrade_Danger_Down"
        {
            "bordertype"                "scalable_image"
            "paintfirst"                "1"
            "color"                     "White"
            "image"                     "logos/jh/mvm/upgrades/danger_down"
            "src_corner_width"          "36"
            "src_corner_height"         "36"
            "draw_corner_width"         "12"
            "draw_corner_height"        "12"
        }
        "Upgrade_Lit"
        {
            "bordertype"                "scalable_image"
            "paintfirst"                "1"
            "color"                     "White"
            "image"                     "logos/jh/mvm/upgrades/lit"
            "src_corner_width"          "36"
            "src_corner_height"         "36"
            "draw_corner_width"         "12"
            "draw_corner_height"        "12"
        }
        "Upgrade_Lit_Hover"
        {
            "bordertype"                "scalable_image"
            "paintfirst"                "1"
            "color"                     "White"
            "image"                     "logos/jh/mvm/upgrades/lit_hover"
            "src_corner_width"          "36"
            "src_corner_height"         "36"
            "draw_corner_width"         "12"
            "draw_corner_height"        "12"
        }
        "Upgrade_Lit_Down"
        {
            "bordertype"                "scalable_image"
            "paintfirst"                "1"
            "color"                     "White"
            "image"                     "logos/jh/mvm/upgrades/lit_down"
            "src_corner_width"          "36"
            "src_corner_height"         "36"
            "draw_corner_width"         "12"
            "draw_corner_height"        "12"
        }
        "Upgrade_Field"
        {
            "bordertype"                "scalable_image"
            "paintfirst"                "1"
            "color"                     "White"
            "image"                     "logos/jh/mvm/upgrades/field"
            "src_corner_width"          "18"
            "src_corner_height"         "18"
            "draw_corner_width"         "6"
            "draw_corner_height"        "6"
        }
        // The team menu's slanted slabs (tools/make_teammenu_textures.py). The slants are in the corners, so they only look right at
        // the height they're made for: 88 for Jump's Left and Right, 84 for Casual's Blue and Red
        "Team_Slab_Left"
        {
            "bordertype"                "scalable_image"
            "color"                     "White"
            "image"                     "logos/jh/teammenu/slab_left"
            "src_corner_width"          "128"
            "src_corner_height"         "96"
            "draw_corner_width"         "44"
            "draw_corner_height"        "33"
        }
        "Team_Slab_Left_Hover"
        {
            "bordertype"                "scalable_image"
            "color"                     "White"
            "image"                     "logos/jh/teammenu/slab_left_hover"
            "src_corner_width"          "128"
            "src_corner_height"         "96"
            "draw_corner_width"         "44"
            "draw_corner_height"        "33"
        }
        "Team_Slab_Right"
        {
            "bordertype"                "scalable_image"
            "color"                     "White"
            "image"                     "logos/jh/teammenu/slab_right"
            "src_corner_width"          "128"
            "src_corner_height"         "96"
            "draw_corner_width"         "44"
            "draw_corner_height"        "33"
        }
        "Team_Slab_Right_Hover"
        {
            "bordertype"                "scalable_image"
            "color"                     "White"
            "image"                     "logos/jh/teammenu/slab_right_hover"
            "src_corner_width"          "128"
            "src_corner_height"         "96"
            "draw_corner_width"         "44"
            "draw_corner_height"        "33"
        }
        "Team_Slab_Blue"
        {
            "bordertype"                "scalable_image"
            "color"                     "Team_Slab_Rest"
            "image"                     "logos/jh/teammenu/slab_blue"
            "src_corner_width"          "128"
            "src_corner_height"         "64"
            "draw_corner_width"         "42"
            "draw_corner_height"        "21"
        }
        "Team_Slab_Blue_Hover"
        {
            "bordertype"                "scalable_image"
            "color"                     "White"
            "image"                     "logos/jh/teammenu/slab_blue"
            "src_corner_width"          "128"
            "src_corner_height"         "64"
            "draw_corner_width"         "42"
            "draw_corner_height"        "21"
        }
        "Team_Slab_Blue_Held"
        {
            "bordertype"                "scalable_image"
            "color"                     "Team_Slab_Pressed"
            "image"                     "logos/jh/teammenu/slab_blue"
            "src_corner_width"          "128"
            "src_corner_height"         "64"
            "draw_corner_width"         "42"
            "draw_corner_height"        "21"
        }
        "Team_Slab_Red"
        {
            "bordertype"                "scalable_image"
            "color"                     "Team_Slab_Rest"
            "image"                     "logos/jh/teammenu/slab_red"
            "src_corner_width"          "128"
            "src_corner_height"         "64"
            "draw_corner_width"         "42"
            "draw_corner_height"        "21"
        }
        "Team_Slab_Red_Hover"
        {
            "bordertype"                "scalable_image"
            "color"                     "White"
            "image"                     "logos/jh/teammenu/slab_red"
            "src_corner_width"          "128"
            "src_corner_height"         "64"
            "draw_corner_width"         "42"
            "draw_corner_height"        "21"
        }
        "Team_Slab_Red_Held"
        {
            "bordertype"                "scalable_image"
            "color"                     "Team_Slab_Pressed"
            "image"                     "logos/jh/teammenu/slab_red"
            "src_corner_width"          "128"
            "src_corner_height"         "64"
            "draw_corner_width"         "42"
            "draw_corner_height"        "21"
        }
        // 9-slice images (tools/make_menu_textures.py)
        "Menu_Popover_Shadow"        // a popover's soft shadow, on a panel 8 bigger all round and 3 lower
        {
            "bordertype"                "scalable_image"
            "color"                     "White"
            "image"                     "logos/jh/settings/shadow_popover"
            "src_corner_width"          "64"
            "src_corner_height"         "64"
            "draw_corner_width"         "12"
            "draw_corner_height"        "12"
        }
        "Menu_Sunken"                 // a selected control's soft inner shadow (make_menu_textures.py)
        {
            "bordertype"                "scalable_image"
            "paintfirst"                "1"
            "color"                     "White"
            "image"                     "logos/jh/settings/shadow_sunken"
            "src_corner_width"          "24"
            "src_corner_height"         "24"
            "draw_corner_width"         "6"
            "draw_corner_height"        "6"
        }
        "Menu_Sunken_Key"             // the same inside the left and top edge of a key in a strip
        {
            "bordertype"                "scalable_image"
            "paintfirst"                "1"
            "color"                     "White"
            "image"                     "logos/jh/settings/shadow_sunken_key"
            "src_corner_width"          "24"
            "src_corner_height"         "24"
            "draw_corner_width"         "6"
            "draw_corner_height"        "6"
        }
        "Menu_Key_Shadow"            // a raised button's soft shadow, on a panel 2 bigger all round and 1 lower
        {
            "bordertype"                "scalable_image"
            "color"                     "White"
            "image"                     "logos/jh/settings/shadow_key"
            "src_corner_width"          "32"
            "src_corner_height"         "32"
            "draw_corner_width"         "3"
            "draw_corner_height"        "3"
        }
        "Menu_Round_Section_Edge"    // Menu_Round_<background>_<edge> rounds a control's corners by 2 (_Small by 1.5)
        {
            "bordertype"                "scalable_image"
            "color"                     "White"
            "image"                     "logos/jh/settings/round/section_edge"
            "src_corner_width"          "32"
            "src_corner_height"         "32"
            "draw_corner_width"         "2"
            "draw_corner_height"        "2"
        }
        "Menu_Round_Section_Control"
        {
            "bordertype"                "scalable_image"
            "color"                     "White"
            "image"                     "logos/jh/settings/round/section_control"
            "src_corner_width"          "32"
            "src_corner_height"         "32"
            "draw_corner_width"         "2"
            "draw_corner_height"        "2"
        }
        "Menu_Round_Section_Lamp"
        {
            "bordertype"                "scalable_image"
            "color"                     "White"
            "image"                     "logos/jh/settings/round/section_lamp"
            "src_corner_width"          "32"
            "src_corner_height"         "32"
            "draw_corner_width"         "2"
            "draw_corner_height"        "2"
        }
        "Menu_Round_Popover_Edge"
        {
            "bordertype"                "scalable_image"
            "color"                     "White"
            "image"                     "logos/jh/settings/round/popover_edge"
            "src_corner_width"          "32"
            "src_corner_height"         "32"
            "draw_corner_width"         "2"
            "draw_corner_height"        "2"
        }
        "Menu_Round_Well_Edge"
        {
            "bordertype"                "scalable_image"
            "color"                     "White"
            "image"                     "logos/jh/settings/round/well_edge"
            "src_corner_width"          "32"
            "src_corner_height"         "32"
            "draw_corner_width"         "2"
            "draw_corner_height"        "2"
        }
        "Menu_Round_Popover_Lamp"
        {
            "bordertype"                "scalable_image"
            "color"                     "White"
            "image"                     "logos/jh/settings/round/popover_lamp"
            "src_corner_width"          "32"
            "src_corner_height"         "32"
            "draw_corner_width"         "2"
            "draw_corner_height"        "2"
        }
        "Menu_Round_Header_Edge"
        {
            "bordertype"                "scalable_image"
            "color"                     "White"
            "image"                     "logos/jh/settings/round/header_edge"
            "src_corner_width"          "32"
            "src_corner_height"         "32"
            "draw_corner_width"         "2"
            "draw_corner_height"        "2"
        }
        "Menu_Round_Section_Edge_Small"
        {
            "bordertype"                "scalable_image"
            "color"                     "White"
            "image"                     "logos/jh/settings/round/section_edge_small"
            "src_corner_width"          "32"
            "src_corner_height"         "32"
            "draw_corner_width"         "2"
            "draw_corner_height"        "2"
        }
        "Menu_Round_Section_Control_Small"
        {
            "bordertype"                "scalable_image"
            "color"                     "White"
            "image"                     "logos/jh/settings/round/section_control_small"
            "src_corner_width"          "32"
            "src_corner_height"         "32"
            "draw_corner_width"         "2"
            "draw_corner_height"        "2"
        }
        "Menu_Round_Section_Lamp_Edge"
        {
            "bordertype"                "scalable_image"
            "color"                     "White"
            "image"                     "logos/jh/settings/round/section_lamp_edge"
            "src_corner_width"          "32"
            "src_corner_height"         "32"
            "draw_corner_width"         "2"
            "draw_corner_height"        "2"
        }
        "Menu_Round_Popover_Lamp_Edge"
        {
            "bordertype"                "scalable_image"
            "color"                     "White"
            "image"                     "logos/jh/settings/round/popover_lamp_edge"
            "src_corner_width"          "32"
            "src_corner_height"         "32"
            "draw_corner_width"         "2"
            "draw_corner_height"        "2"
        }
        "Menu_Round_Section_None_Small"
        {
            "bordertype"                "scalable_image"
            "color"                     "White"
            "image"                     "logos/jh/settings/round/section_none_small"
            "src_corner_width"          "32"
            "src_corner_height"         "32"
            "draw_corner_width"         "2"
            "draw_corner_height"        "2"
        }
        "Menu_Round_Popover_None"
        {
            "bordertype"                "scalable_image"
            "color"                     "White"
            "image"                     "logos/jh/settings/round/popover_none"
            "src_corner_width"          "32"
            "src_corner_height"         "32"
            "draw_corner_width"         "2"
            "draw_corner_height"        "2"
        }
        "TransparentWhiteBorder"
		{
			"Left"		{ "1" { "color" "TransparentWhite" } }
			"Right"		{ "1" { "color" "TransparentWhite" } }
			"Top"		{ "1" { "color" "TransparentWhite" } }
			"Bottom"	{ "1" { "color" "TransparentWhite" } }
		}
		"BorderSelectionBlack"
		{
			"Left"		{ "1" { "color" "Black" } "2" { "color" "Black" } }
			"Right"		{ "1" { "color" "Black" } "2" { "color" "Black" } }
			"Top"		{ "1" { "color" "Black" } "2" { "color" "Black" } }
			"Bottom"	{ "1" { "color" "Black" } "2" { "color" "Black" } }
		}
		"BorderSelectionWhite"
		{
			"Left"		{ "1" { "color" "White" } "2" { "color" "White" } }
			"Right"		{ "1" { "color" "White" } "2" { "color" "White" } }
			"Top"		{ "1" { "color" "White" } "2" { "color" "White" } }
			"Bottom"	{ "1" { "color" "White" } "2" { "color" "White" } }
		}
		"BorderSelectionGray"
		{
			"Left"		{ "1" { "color" "Gray" } "2" { "color" "Gray" } "3" { "color" "Gray" } }
			"Right"		{ "1" { "color" "Gray" } "2" { "color" "Gray" } "3" { "color" "Gray" } }
			"Top"		{ "1" { "color" "Gray" } "2" { "color" "Gray" } "3" { "color" "Gray" } }
			"Bottom"	{ "1" { "color" "Gray" } "2" { "color" "Gray" } "3" { "color" "Gray" } }
		}
		"TeamMenuBorder"
		{
			"Left"		{ "1" { "color" "Black" } }
			"Right"		{ "1" { "color" "Black" } }
			"Top"		{ "1" { "color" "Black" } }
			"Bottom"	{ "1" { "color" "Black" } }
		}
		"ScrollBarButtonBorder"
		{
			"backgroundtype" "0"
		}
		"ScrollBarButtonDepressedBorder"
		{
			"backgroundtype" "0"
		}
		"ButtonBorder"
		{
			"backgroundtype" "0"
		}
		"ButtonKeyFocusBorder"
		{
			"backgroundtype" "0"
		}
		"ButtonDepressedBorder"
		{
			"backgroundtype" "0"
		}
		"ComboBoxBorder"	// a dropdown: the menu's control outline
		{
			"Left"		{ "1" { "color" "Menu_Control" } }
			"Right"		{ "1" { "color" "Menu_Control" } }
			"Top"		{ "1" { "color" "Menu_Control" } }
			"Bottom"	{ "1" { "color" "Menu_Control" } }
		}
		"DarkComboBoxBorder"
		{
			"Left"		{ "1" { "color" "TanDark" } }
			"Right"		{ "1" { "color" "TanDark" } }
			"Top"		{ "1" { "color" "TanDark" } }
			"Bottom"	{ "1" { "color" "TanDark" } }
		}
		"SalePriceBorder"
		{
			"Left"		{ "1" { "color" "SaleGreen" } }
			"Right"		{ "1" { "color" "SaleGreen" } }
			"Top"		{ "1" { "color" "SaleGreen" } }
			"Bottom"	{ "1" { "color" "SaleGreen" } }
		}
		"CrosshatchedBackground"
		{
			"Image" "White" "color" "Background_Main" "bordertype" "scalable_image"
		}
		"OutlinedGreyBox"
		{
			"Image" "White" "color" "Background_Darkest" "bordertype" "scalable_image"
		}
		"OutlinedDullGreyBox"
		{
			"Image" "White" "color" "Background_Darkest" "bordertype" "scalable_image"
		}
		"TFThinLineBorder"
		{
			"Image" "White" "color" "Background_Dark" "bordertype" "scalable_image"
		}
		"TFFatLineBorderOpaque"
		{
			"Image" "White" "color" "Background_Dark" "bordertype" "scalable_image"
		}
		"TFFatLineBorder"
		{
			"Image" "White" "color" "TransparentLightBlack" "bordertype" "scalable_image"
		}
		"TFFatLineBorderRedBGOpaque"
		{
			"Image" "White" "color" "HUDRedTeam" "bordertype" "scalable_image"
		}
		"TFFatLineBorderRedBGOpaque_Store"
		{
			"Image" "White" "color" "HUDRedTeam" "bordertype" "scalable_image"
		}
		"TFFatLineBorderRedBG"
		{
			"Image" "White" "color" "HUDRedTeam" "bordertype" "scalable_image"
		}
		"TFFatLineBorderRedBGMoreOpaque"
		{
			"Image" "White" "color" "HUDRedTeam" "bordertype" "scalable_image"
		}
		"TFFatLineBorderBlueBG"
		{
			"Image" "White" "color" "HUDBlueTeam" "bordertype" "scalable_image"
		}
		"TFFatLineBorderBlueBGMoreOpaque"
		{
			"Image" "White" "color" "HUDBlueTeam" "bordertype" "scalable_image"
		}
		"TFFatLineBorderBlueBGOpaque"
		{
			"Image" "White" "color" "HUDBlueTeam" "bordertype" "scalable_image"
		}
		"TFFatLineBorderClearBG"
		{
			"Left"		{ "1" { "color" "White" } "2" { "color" "White" } }
			"Right"		{ "1" { "color" "White" } "2" { "color" "White" } }
			"Top"		{ "1" { "color" "White" } "2" { "color" "White" } }
			"Bottom"	{ "1" { "color" "White" } "2" { "color" "White" } }
		}
		"ToolTipBorder"
		{
			"Left"		{ "1" { "color" "Background_Main" } }
			"Right"		{ "1" { "color" "Background_Main" } }
			"Top"		{ "1" { "color" "Background_Main" } }
			"Bottom"	{ "1" { "color" "Background_Main" } }
		}
		"Menu_Tooltip"	// the pause menu's tooltip (tools/make_menu_textures.py). The image is the panel's whole 32-unit height,
		{				// so only its middle columns stretch with the text.
			"bordertype"				"scalable_image"
			"color"						"White"
			"image"						"logos/jh/settings/tooltip"
			"src_corner_width"			"36"	// pixels in the image
			"src_corner_height"			"48"
			"draw_corner_width"			"12"	// proportional
			"draw_corner_height"		"16"
		}
		"OptionsCategoryBorder"	// a heading's line in the Advanced Options dialog: the HUD Settings menu's divider
		{
			"Bottom"	{ "1" { "color" "Button_Panel_Divider" } }
		}
		"GrayDialogBorder"
		{
			"Image" "White" "color" "Background_Darkest" "bordertype" "scalable_image"
		}
		"StoreFreeTrialBorder"
		{
			"Image" "White" "color" "ItemRarityAncient" "bordertype" "scalable_image"
		}
		"EconItemBorder"
		{
			"Image" "White" "color" "Background_Dark" "bordertype" "scalable_image"
		}
		"Econ.Button.Border.Default"
		{
			"backgroundtype" "0"
		}
		"Econ.Button.Border.Armed"
		{
			"backgroundtype" "0"
		}
		"LoadoutItemMouseOverBorder"
		{
			"Image" "White" "color" "Gray" "bordertype" "scalable_image"
		}
		"LoadoutItemPopupBorder"
		{
			"Image" "White" "color" "Background_Darkest" "bordertype" "scalable_image"
		}
		"BackpackItemGrayedOut"
		{
			"Left"		{ "1" { "color" "Black" } "2" { "color" "Black" } }
			"Right"		{ "1" { "color" "Black" } "2" { "color" "Black" } }
			"Top"		{ "1" { "color" "Black" } "2" { "color" "Black" } }
			"Bottom"	{ "1" { "color" "Black" } "2" { "color" "Black" } }
		}
		"BackpackItemGrayedOut_Selected"
		{
			"Left"		{ "1" { "color" "White" } "2" { "color" "White" } }
			"Right"		{ "1" { "color" "White" } "2" { "color" "White" } }
			"Top"		{ "1" { "color" "White" } "2" { "color" "White" } }
			"Bottom"	{ "1" { "color" "White" } "2" { "color" "White" } }
		}
		// Standard ------------------------------------------------------------------------------------------------
		"BackpackItemBorder"
		{
			"Left"		{ "1" { "color" "LighterDarkBrown" } "2" { "color" "LighterDarkBrown" } }
			"Right"		{ "1" { "color" "LighterDarkBrown" } "2" { "color" "LighterDarkBrown" } }
			"Top"		{ "1" { "color" "LighterDarkBrown" } "2" { "color" "LighterDarkBrown" } }
			"Bottom"	{ "1" { "color" "LighterDarkBrown" } "2" { "color" "LighterDarkBrown" } }
		}
		"BackpackItemMouseOverBorder"
		{
			"Left"		{ "1" { "color" "LighterDarkBrown" } "2" { "color" "LighterDarkBrown" } }
			"Right"		{ "1" { "color" "LighterDarkBrown" } "2" { "color" "LighterDarkBrown" } }
			"Top"		{ "1" { "color" "LighterDarkBrown" } "2" { "color" "LighterDarkBrown" } }
			"Bottom"	{ "1" { "color" "LighterDarkBrown" } "2" { "color" "LighterDarkBrown" } }
		}
		"BackpackItemSelectedBorder"
		{
			"Left"		{ "1" { "color" "White" } "2" { "color" "White" } }
			"Right"		{ "1" { "color" "White" } "2" { "color" "White" } }
			"Top"		{ "1" { "color" "White" } "2" { "color" "White" } }
			"Bottom"	{ "1" { "color" "White" } "2" { "color" "White" } }
		}
		"BackpackItemGreyedOutBorder"
		{
			"Left"		{ "1" { "color" "HudBlack" } "2" { "color" "HudBlack" } }
			"Right"		{ "1" { "color" "HudBlack" } "2" { "color" "HudBlack" } }
			"Top"		{ "1" { "color" "HudBlack" } "2" { "color" "HudBlack" } }
			"Bottom"	{ "1" { "color" "HudBlack" } "2" { "color" "HudBlack" } }
		}
		"BackpackItemGreyedOutSelectedBorder"
		{
			"Left"		{ "1" { "color" "White" } "2" { "color" "White" } }
			"Right"		{ "1" { "color" "White" } "2" { "color" "White" } }
			"Top"		{ "1" { "color" "White" } "2" { "color" "White" } }
			"Bottom"	{ "1" { "color" "White" } "2" { "color" "White" } }
		}
		// Unique ------------------------------------------------------------------------------------------------
		"BackpackItemBorder_Unique"
		{
			"Left"		{ "1" { "color" "QualityColorUnique" } "2" { "color" "QualityColorUnique" } }
			"Right"		{ "1" { "color" "QualityColorUnique" } "2" { "color" "QualityColorUnique" } }
			"Top"		{ "1" { "color" "QualityColorUnique" } "2" { "color" "QualityColorUnique" } }
			"Bottom"	{ "1" { "color" "QualityColorUnique" } "2" { "color" "QualityColorUnique" } }
		}
		"BackpackItemMouseOverBorder_Unique"
		{
			"Left"		{ "1" { "color" "QualityColorUnique_GreyedOut" } "2" { "color" "QualityColorUnique_GreyedOut" } }
			"Right"		{ "1" { "color" "QualityColorUnique_GreyedOut" } "2" { "color" "QualityColorUnique_GreyedOut" } }
			"Top"		{ "1" { "color" "QualityColorUnique_GreyedOut" } "2" { "color" "QualityColorUnique_GreyedOut" } }
			"Bottom"	{ "1" { "color" "QualityColorUnique_GreyedOut" } "2" { "color" "QualityColorUnique_GreyedOut" } }
		}
		"BackpackItemGreyedOutBorder_Unique"
		{
			"Left"		{ "1" { "color" "QualityColorUnique_GreyedOut" } "2" { "color" "QualityColorUnique_GreyedOut" } }
			"Right"		{ "1" { "color" "QualityColorUnique_GreyedOut" } "2" { "color" "QualityColorUnique_GreyedOut" } }
			"Top"		{ "1" { "color" "QualityColorUnique_GreyedOut" } "2" { "color" "QualityColorUnique_GreyedOut" } }
			"Bottom"	{ "1" { "color" "QualityColorUnique_GreyedOut" } "2" { "color" "QualityColorUnique_GreyedOut" } }
		}
		"BackpackItemGreyedOutSelectedBorder_Unique"
		{
			"Left"		{ "1" { "color" "QualityColorUnique_GreyedOut" } "2" { "color" "QualityColorUnique_GreyedOut" } }
			"Right"		{ "1" { "color" "QualityColorUnique_GreyedOut" } "2" { "color" "QualityColorUnique_GreyedOut" } }
			"Top"		{ "1" { "color" "QualityColorUnique_GreyedOut" } "2" { "color" "QualityColorUnique_GreyedOut" } }
			"Bottom"	{ "1" { "color" "QualityColorUnique_GreyedOut" } "2" { "color" "QualityColorUnique_GreyedOut" } }
		}
		// Rarity1 ------------------------------------------------------------------------------------------------
		"BackpackItemBorder_1"
		{
			"Left"		{ "1" { "color" "QualityColorrarity1" } "2" { "color" "QualityColorrarity1" } }
			"Right"		{ "1" { "color" "QualityColorrarity1" } "2" { "color" "QualityColorrarity1" } }
			"Top"		{ "1" { "color" "QualityColorrarity1" } "2" { "color" "QualityColorrarity1" } }
			"Bottom"	{ "1" { "color" "QualityColorrarity1" } "2" { "color" "QualityColorrarity1" } }
		}
		"BackpackItemMouseOverBorder_1"
		{
			"Left"		{ "1" { "color" "QualityColorrarity1_GreyedOut" } "2" { "color" "QualityColorrarity1_GreyedOut" } }
			"Right"		{ "1" { "color" "QualityColorrarity1_GreyedOut" } "2" { "color" "QualityColorrarity1_GreyedOut" } }
			"Top"		{ "1" { "color" "QualityColorrarity1_GreyedOut" } "2" { "color" "QualityColorrarity1_GreyedOut" } }
			"Bottom"	{ "1" { "color" "QualityColorrarity1_GreyedOut" } "2" { "color" "QualityColorrarity1_GreyedOut" } }
		}
		"BackpackItemGreyedOutBorder_1"
		{
			"Left"		{ "1" { "color" "QualityColorrarity1_GreyedOut" } "2" { "color" "QualityColorrarity1_GreyedOut" } }
			"Right"		{ "1" { "color" "QualityColorrarity1_GreyedOut" } "2" { "color" "QualityColorrarity1_GreyedOut" } }
			"Top"		{ "1" { "color" "QualityColorrarity1_GreyedOut" } "2" { "color" "QualityColorrarity1_GreyedOut" } }
			"Bottom"	{ "1" { "color" "QualityColorrarity1_GreyedOut" } "2" { "color" "QualityColorrarity1_GreyedOut" } }
		}
		"BackpackItemGreyedOutSelectedBorder_1"
		{
			"Left"		{ "1" { "color" "QualityColorrarity1_GreyedOut" } "2" { "color" "QualityColorrarity1_GreyedOut" } }
			"Right"		{ "1" { "color" "QualityColorrarity1_GreyedOut" } "2" { "color" "QualityColorrarity1_GreyedOut" } }
			"Top"		{ "1" { "color" "QualityColorrarity1_GreyedOut" } "2" { "color" "QualityColorrarity1_GreyedOut" } }
			"Bottom"	{ "1" { "color" "QualityColorrarity1_GreyedOut" } "2" { "color" "QualityColorrarity1_GreyedOut" } }
		}
		// Rarity2 ------------------------------------------------------------------------------------------------
		"BackpackItemBorder_2"
		{
			"Left"		{ "1" { "color" "QualityColorrarity2" } "2" { "color" "QualityColorrarity2" } }
			"Right"		{ "1" { "color" "QualityColorrarity2" } "2" { "color" "QualityColorrarity2" } }
			"Top"		{ "1" { "color" "QualityColorrarity2" } "2" { "color" "QualityColorrarity2" } }
			"Bottom"	{ "1" { "color" "QualityColorrarity2" } "2" { "color" "QualityColorrarity2" } }
		}
		"BackpackItemMouseOverBorder_2"
		{
			"Left"		{ "1" { "color" "QualityColorrarity2_GreyedOut" } "2" { "color" "QualityColorrarity2_GreyedOut" } }
			"Right"		{ "1" { "color" "QualityColorrarity2_GreyedOut" } "2" { "color" "QualityColorrarity2_GreyedOut" } }
			"Top"		{ "1" { "color" "QualityColorrarity2_GreyedOut" } "2" { "color" "QualityColorrarity2_GreyedOut" } }
			"Bottom"	{ "1" { "color" "QualityColorrarity2_GreyedOut" } "2" { "color" "QualityColorrarity2_GreyedOut" } }
		}
		"BackpackItemGreyedOutBorder_2"
		{
			"Left"		{ "1" { "color" "QualityColorrarity2_GreyedOut" } "2" { "color" "QualityColorrarity2_GreyedOut" } }
			"Right"		{ "1" { "color" "QualityColorrarity2_GreyedOut" } "2" { "color" "QualityColorrarity2_GreyedOut" } }
			"Top"		{ "1" { "color" "QualityColorrarity2_GreyedOut" } "2" { "color" "QualityColorrarity2_GreyedOut" } }
			"Bottom"	{ "1" { "color" "QualityColorrarity2_GreyedOut" } "2" { "color" "QualityColorrarity2_GreyedOut" } }
		}
		"BackpackItemGreyedOutSelectedBorder_2"
		{
			"Left"		{ "1" { "color" "QualityColorrarity2_GreyedOut" } "2" { "color" "QualityColorrarity2_GreyedOut" } }
			"Right"		{ "1" { "color" "QualityColorrarity2_GreyedOut" } "2" { "color" "QualityColorrarity2_GreyedOut" } }
			"Top"		{ "1" { "color" "QualityColorrarity2_GreyedOut" } "2" { "color" "QualityColorrarity2_GreyedOut" } }
			"Bottom"	{ "1" { "color" "QualityColorrarity2_GreyedOut" } "2" { "color" "QualityColorrarity2_GreyedOut" } }
		}
		// Rarity3 ------------------------------------------------------------------------------------------------
		"BackpackItemBorder_3"
		{
			"Left"		{ "1" { "color" "QualityColorrarity3" } "2" { "color" "QualityColorrarity3" } }
			"Right"		{ "1" { "color" "QualityColorrarity3" } "2" { "color" "QualityColorrarity3" } }
			"Top"		{ "1" { "color" "QualityColorrarity3" } "2" { "color" "QualityColorrarity3" } }
			"Bottom"	{ "1" { "color" "QualityColorrarity3" } "2" { "color" "QualityColorrarity3" } }
		}
		"BackpackItemMouseOverBorder_3"
		{
			"Left"		{ "1" { "color" "QualityColorrarity3_GreyedOut" } "2" { "color" "QualityColorrarity3_GreyedOut" } }
			"Right"		{ "1" { "color" "QualityColorrarity3_GreyedOut" } "2" { "color" "QualityColorrarity3_GreyedOut" } }
			"Top"		{ "1" { "color" "QualityColorrarity3_GreyedOut" } "2" { "color" "QualityColorrarity3_GreyedOut" } }
			"Bottom"	{ "1" { "color" "QualityColorrarity3_GreyedOut" } "2" { "color" "QualityColorrarity3_GreyedOut" } }
		}
		"BackpackItemGreyedOutBorder_3"
		{
			"Left"		{ "1" { "color" "QualityColorrarity3_GreyedOut" } "2" { "color" "QualityColorrarity3_GreyedOut" } }
			"Right"		{ "1" { "color" "QualityColorrarity3_GreyedOut" } "2" { "color" "QualityColorrarity3_GreyedOut" } }
			"Top"		{ "1" { "color" "QualityColorrarity3_GreyedOut" } "2" { "color" "QualityColorrarity3_GreyedOut" } }
			"Bottom"	{ "1" { "color" "QualityColorrarity3_GreyedOut" } "2" { "color" "QualityColorrarity3_GreyedOut" } }
		}
		"BackpackItemGreyedOutSelectedBorder_3"
		{
			"Left"		{ "1" { "color" "QualityColorrarity3_GreyedOut" } "2" { "color" "QualityColorrarity3_GreyedOut" } }
			"Right"		{ "1" { "color" "QualityColorrarity3_GreyedOut" } "2" { "color" "QualityColorrarity3_GreyedOut" } }
			"Top"		{ "1" { "color" "QualityColorrarity3_GreyedOut" } "2" { "color" "QualityColorrarity3_GreyedOut" } }
			"Bottom"	{ "1" { "color" "QualityColorrarity3_GreyedOut" } "2" { "color" "QualityColorrarity3_GreyedOut" } }
		}
		// Rarity4 ------------------------------------------------------------------------------------------------
		"BackpackItemBorder_4"
		{
			"Left"		{ "1" { "color" "QualityColorrarity4" } "2" { "color" "QualityColorrarity4" } }
			"Right"		{ "1" { "color" "QualityColorrarity4" } "2" { "color" "QualityColorrarity4" } }
			"Top"		{ "1" { "color" "QualityColorrarity4" } "2" { "color" "QualityColorrarity4" } }
			"Bottom"	{ "1" { "color" "QualityColorrarity4" } "2" { "color" "QualityColorrarity4" } }
		}
		"BackpackItemMouseOverBorder_4"
		{
			"Left"		{ "1" { "color" "QualityColorrarity4_GreyedOut" } "2" { "color" "QualityColorrarity4_GreyedOut" } }
			"Right"		{ "1" { "color" "QualityColorrarity4_GreyedOut" } "2" { "color" "QualityColorrarity4_GreyedOut" } }
			"Top"		{ "1" { "color" "QualityColorrarity4_GreyedOut" } "2" { "color" "QualityColorrarity4_GreyedOut" } }
			"Bottom"	{ "1" { "color" "QualityColorrarity4_GreyedOut" } "2" { "color" "QualityColorrarity4_GreyedOut" } }
		}
		"BackpackItemGreyedOutBorder_4"
		{
			"Left"		{ "1" { "color" "QualityColorrarity4_GreyedOut" } "2" { "color" "QualityColorrarity4_GreyedOut" } }
			"Right"		{ "1" { "color" "QualityColorrarity4_GreyedOut" } "2" { "color" "QualityColorrarity4_GreyedOut" } }
			"Top"		{ "1" { "color" "QualityColorrarity4_GreyedOut" } "2" { "color" "QualityColorrarity4_GreyedOut" } }
			"Bottom"	{ "1" { "color" "QualityColorrarity4_GreyedOut" } "2" { "color" "QualityColorrarity4_GreyedOut" } }
		}
		"BackpackItemGreyedOutSelectedBorder_4"
		{
			"Left"		{ "1" { "color" "QualityColorrarity4_GreyedOut" } "2" { "color" "QualityColorrarity4_GreyedOut" } }
			"Right"		{ "1" { "color" "QualityColorrarity4_GreyedOut" } "2" { "color" "QualityColorrarity4_GreyedOut" } }
			"Top"		{ "1" { "color" "QualityColorrarity4_GreyedOut" } "2" { "color" "QualityColorrarity4_GreyedOut" } }
			"Bottom"	{ "1" { "color" "QualityColorrarity4_GreyedOut" } "2" { "color" "QualityColorrarity4_GreyedOut" } }
		}
		// Haunted ------------------------------------------------------------------------------------------------
		"BackpackItemBorder_Haunted"
		{
			"Left"		{ "1" { "color" "QualityColorHaunted" } "2" { "color" "QualityColorHaunted" } }
			"Right"		{ "1" { "color" "QualityColorHaunted" } "2" { "color" "QualityColorHaunted" } }
			"Top"		{ "1" { "color" "QualityColorHaunted" } "2" { "color" "QualityColorHaunted" } }
			"Bottom"	{ "1" { "color" "QualityColorHaunted" } "2" { "color" "QualityColorHaunted" } }
		}
		"BackpackItemMouseOverBorder_Haunted"
		{
			"Left"		{ "1" { "color" "QualityColorHaunted_GreyedOut" } "2" { "color" "QualityColorHaunted_GreyedOut" } }
			"Right"		{ "1" { "color" "QualityColorHaunted_GreyedOut" } "2" { "color" "QualityColorHaunted_GreyedOut" } }
			"Top"		{ "1" { "color" "QualityColorHaunted_GreyedOut" } "2" { "color" "QualityColorHaunted_GreyedOut" } }
			"Bottom"	{ "1" { "color" "QualityColorHaunted_GreyedOut" } "2" { "color" "QualityColorHaunted_GreyedOut" } }
		}
		"BackpackItemGreyedOutBorder_Haunted"
		{
			"Left"		{ "1" { "color" "QualityColorHaunted_GreyedOut" } "2" { "color" "QualityColorHaunted_GreyedOut" } }
			"Right"		{ "1" { "color" "QualityColorHaunted_GreyedOut" } "2" { "color" "QualityColorHaunted_GreyedOut" } }
			"Top"		{ "1" { "color" "QualityColorHaunted_GreyedOut" } "2" { "color" "QualityColorHaunted_GreyedOut" } }
			"Bottom"	{ "1" { "color" "QualityColorHaunted_GreyedOut" } "2" { "color" "QualityColorHaunted_GreyedOut" } }
		}
		"BackpackItemGreyedOutSelectedBorder_Haunted"
		{
			"Left"		{ "1" { "color" "QualityColorHaunted_GreyedOut" } "2" { "color" "QualityColorHaunted_GreyedOut" } }
			"Right"		{ "1" { "color" "QualityColorHaunted_GreyedOut" } "2" { "color" "QualityColorHaunted_GreyedOut" } }
			"Top"		{ "1" { "color" "QualityColorHaunted_GreyedOut" } "2" { "color" "QualityColorHaunted_GreyedOut" } }
			"Bottom"	{ "1" { "color" "QualityColorHaunted_GreyedOut" } "2" { "color" "QualityColorHaunted_GreyedOut" } }
		}
		// PaintkitWeapon ------------------------------------------------------------------------------------------------
		"BackpackItemBorder_PaintkitWeapon"
		{
			"Left"		{ "1" { "color" "QualityColorPaintkitWeapon" } "2" { "color" "QualityColorPaintkitWeapon" } }
			"Right"		{ "1" { "color" "QualityColorPaintkitWeapon" } "2" { "color" "QualityColorPaintkitWeapon" } }
			"Top"		{ "1" { "color" "QualityColorPaintkitWeapon" } "2" { "color" "QualityColorPaintkitWeapon" } }
			"Bottom"	{ "1" { "color" "QualityColorPaintkitWeapon" } "2" { "color" "QualityColorPaintkitWeapon" } }
		}
		"BackpackItemMouseOverBorder_PaintkitWeapon"
		{
			"Left"		{ "1" { "color" "QualityColorPaintkitWeapon_GreyedOut" } "2" { "color" "QualityColorPaintkitWeapon_GreyedOut" } }
			"Right"		{ "1" { "color" "QualityColorPaintkitWeapon_GreyedOut" } "2" { "color" "QualityColorPaintkitWeapon_GreyedOut" } }
			"Top"		{ "1" { "color" "QualityColorPaintkitWeapon_GreyedOut" } "2" { "color" "QualityColorPaintkitWeapon_GreyedOut" } }
			"Bottom"	{ "1" { "color" "QualityColorPaintkitWeapon_GreyedOut" } "2" { "color" "QualityColorPaintkitWeapon_GreyedOut" } }
		}
		"BackpackItemGreyedOutBorder_PaintkitWeapon"
		{
			"Left"		{ "1" { "color" "QualityColorPaintkitWeapon_GreyedOut" } "2" { "color" "QualityColorPaintkitWeapon_GreyedOut" } }
			"Right"		{ "1" { "color" "QualityColorPaintkitWeapon_GreyedOut" } "2" { "color" "QualityColorPaintkitWeapon_GreyedOut" } }
			"Top"		{ "1" { "color" "QualityColorPaintkitWeapon_GreyedOut" } "2" { "color" "QualityColorPaintkitWeapon_GreyedOut" } }
			"Bottom"	{ "1" { "color" "QualityColorPaintkitWeapon_GreyedOut" } "2" { "color" "QualityColorPaintkitWeapon_GreyedOut" } }
		}
		"BackpackItemGreyedOutSelectedBorder_PaintkitWeapon"
		{
			"Left"		{ "1" { "color" "QualityColorPaintkitWeapon_GreyedOut" } "2" { "color" "QualityColorPaintkitWeapon_GreyedOut" } }
			"Right"		{ "1" { "color" "QualityColorPaintkitWeapon_GreyedOut" } "2" { "color" "QualityColorPaintkitWeapon_GreyedOut" } }
			"Top"		{ "1" { "color" "QualityColorPaintkitWeapon_GreyedOut" } "2" { "color" "QualityColorPaintkitWeapon_GreyedOut" } }
			"Bottom"	{ "1" { "color" "QualityColorPaintkitWeapon_GreyedOut" } "2" { "color" "QualityColorPaintkitWeapon_GreyedOut" } }
		}
		// Collector's ------------------------------------------------------------------------------------------------
		"BackpackItemBorder_Collectors"
		{
			"Left"		{ "1" { "color" "QualityColorCollectors" } "2" { "color" "QualityColorCollectors" } }
			"Right"		{ "1" { "color" "QualityColorCollectors" } "2" { "color" "QualityColorCollectors" } }
			"Top"		{ "1" { "color" "QualityColorCollectors" } "2" { "color" "QualityColorCollectors" } }
			"Bottom"	{ "1" { "color" "QualityColorCollectors" } "2" { "color" "QualityColorCollectors" } }
		}
		"BackpackItemMouseOverBorder_Collectors"
		{
			"Left"		{ "1" { "color" "QualityColorCollectors_GreyedOut" } "2" { "color" "QualityColorCollectors_GreyedOut" } }
			"Right"		{ "1" { "color" "QualityColorCollectors_GreyedOut" } "2" { "color" "QualityColorCollectors_GreyedOut" } }
			"Top"		{ "1" { "color" "QualityColorCollectors_GreyedOut" } "2" { "color" "QualityColorCollectors_GreyedOut" } }
			"Bottom"	{ "1" { "color" "QualityColorCollectors_GreyedOut" } "2" { "color" "QualityColorCollectors_GreyedOut" } }
		}
		"BackpackItemGreyedOutBorder_Collectors"
		{
			"Left"		{ "1" { "color" "QualityColorCollectors_GreyedOut" } "2" { "color" "QualityColorCollectors_GreyedOut" } }
			"Right"		{ "1" { "color" "QualityColorCollectors_GreyedOut" } "2" { "color" "QualityColorCollectors_GreyedOut" } }
			"Top"		{ "1" { "color" "QualityColorCollectors_GreyedOut" } "2" { "color" "QualityColorCollectors_GreyedOut" } }
			"Bottom"	{ "1" { "color" "QualityColorCollectors_GreyedOut" } "2" { "color" "QualityColorCollectors_GreyedOut" } }
		}
		"BackpackItemGreyedOutSelectedBorder_Collectors"
		{
			"Left"		{ "1" { "color" "QualityColorCollectors_GreyedOut" } "2" { "color" "QualityColorCollectors_GreyedOut" } }
			"Right"		{ "1" { "color" "QualityColorCollectors_GreyedOut" } "2" { "color" "QualityColorCollectors_GreyedOut" } }
			"Top"		{ "1" { "color" "QualityColorCollectors_GreyedOut" } "2" { "color" "QualityColorCollectors_GreyedOut" } }
			"Bottom"	{ "1" { "color" "QualityColorCollectors_GreyedOut" } "2" { "color" "QualityColorCollectors_GreyedOut" } }
		}
		// Vintage ------------------------------------------------------------------------------------------------
		"BackpackItemBorder_Vintage"
		{
			"Left"		{ "1" { "color" "QualityColorVintage" } "2" { "color" "QualityColorVintage" } }
			"Right"		{ "1" { "color" "QualityColorVintage" } "2" { "color" "QualityColorVintage" } }
			"Top"		{ "1" { "color" "QualityColorVintage" } "2" { "color" "QualityColorVintage" } }
			"Bottom"	{ "1" { "color" "QualityColorVintage" } "2" { "color" "QualityColorVintage" } }
		}
		"BackpackItemMouseOverBorder_Vintage"
		{
			"Left"		{ "1" { "color" "QualityColorVintage_GreyedOut" } "2" { "color" "QualityColorVintage_GreyedOut" } }
			"Right"		{ "1" { "color" "QualityColorVintage_GreyedOut" } "2" { "color" "QualityColorVintage_GreyedOut" } }
			"Top"		{ "1" { "color" "QualityColorVintage_GreyedOut" } "2" { "color" "QualityColorVintage_GreyedOut" } }
			"Bottom"	{ "1" { "color" "QualityColorVintage_GreyedOut" } "2" { "color" "QualityColorVintage_GreyedOut" } }
		}
		"BackpackItemGreyedOutBorder_Vintage"
		{
			"Left"		{ "1" { "color" "QualityColorVintage_GreyedOut" } "2" { "color" "QualityColorVintage_GreyedOut" } }
			"Right"		{ "1" { "color" "QualityColorVintage_GreyedOut" } "2" { "color" "QualityColorVintage_GreyedOut" } }
			"Top"		{ "1" { "color" "QualityColorVintage_GreyedOut" } "2" { "color" "QualityColorVintage_GreyedOut" } }
			"Bottom"	{ "1" { "color" "QualityColorVintage_GreyedOut" } "2" { "color" "QualityColorVintage_GreyedOut" } }
		}
		"BackpackItemGreyedOutSelectedBorder_Vintage"
		{
			"Left"		{ "1" { "color" "QualityColorVintage_GreyedOut" } "2" { "color" "QualityColorVintage_GreyedOut" } }
			"Right"		{ "1" { "color" "QualityColorVintage_GreyedOut" } "2" { "color" "QualityColorVintage_GreyedOut" } }
			"Top"		{ "1" { "color" "QualityColorVintage_GreyedOut" } "2" { "color" "QualityColorVintage_GreyedOut" } }
			"Bottom"	{ "1" { "color" "QualityColorVintage_GreyedOut" } "2" { "color" "QualityColorVintage_GreyedOut" } }
		}
		// Community ------------------------------------------------------------------------------------------------
		"BackpackItemBorder_Community"
		{
			"Left"		{ "1" { "color" "QualityColorCommunity" } "2" { "color" "QualityColorCommunity" } }
			"Right"		{ "1" { "color" "QualityColorCommunity" } "2" { "color" "QualityColorCommunity" } }
			"Top"		{ "1" { "color" "QualityColorCommunity" } "2" { "color" "QualityColorCommunity" } }
			"Bottom"	{ "1" { "color" "QualityColorCommunity" } "2" { "color" "QualityColorCommunity" } }
		}
		"BackpackItemMouseOverBorder_Community"
		{
			"Left"		{ "1" { "color" "QualityColorCommunity_GreyedOut" } "2" { "color" "QualityColorCommunity_GreyedOut" } }
			"Right"		{ "1" { "color" "QualityColorCommunity_GreyedOut" } "2" { "color" "QualityColorCommunity_GreyedOut" } }
			"Top"		{ "1" { "color" "QualityColorCommunity_GreyedOut" } "2" { "color" "QualityColorCommunity_GreyedOut" } }
			"Bottom"	{ "1" { "color" "QualityColorCommunity_GreyedOut" } "2" { "color" "QualityColorCommunity_GreyedOut" } }
		}
		"BackpackItemGreyedOutBorder_Community"
		{
			"Left"		{ "1" { "color" "QualityColorCommunity_GreyedOut" } "2" { "color" "QualityColorCommunity_GreyedOut" } }
			"Right"		{ "1" { "color" "QualityColorCommunity_GreyedOut" } "2" { "color" "QualityColorCommunity_GreyedOut" } }
			"Top"		{ "1" { "color" "QualityColorCommunity_GreyedOut" } "2" { "color" "QualityColorCommunity_GreyedOut" } }
			"Bottom"	{ "1" { "color" "QualityColorCommunity_GreyedOut" } "2" { "color" "QualityColorCommunity_GreyedOut" } }
		}
		"BackpackItemGreyedOutSelectedBorder_Community"
		{
			"Left"		{ "1" { "color" "QualityColorCommunity_GreyedOut" } "2" { "color" "QualityColorCommunity_GreyedOut" } }
			"Right"		{ "1" { "color" "QualityColorCommunity_GreyedOut" } "2" { "color" "QualityColorCommunity_GreyedOut" } }
			"Top"		{ "1" { "color" "QualityColorCommunity_GreyedOut" } "2" { "color" "QualityColorCommunity_GreyedOut" } }
			"Bottom"	{ "1" { "color" "QualityColorCommunity_GreyedOut" } "2" { "color" "QualityColorCommunity_GreyedOut" } }
		}
		// Developer ------------------------------------------------------------------------------------------------
		"BackpackItemBorder_Developer"
		{
			"Left"		{ "1" { "color" "QualityColorDeveloper" } "2" { "color" "QualityColorDeveloper" } }
			"Right"		{ "1" { "color" "QualityColorDeveloper" } "2" { "color" "QualityColorDeveloper" } }
			"Top"		{ "1" { "color" "QualityColorDeveloper" } "2" { "color" "QualityColorDeveloper" } }
			"Bottom"	{ "1" { "color" "QualityColorDeveloper" } "2" { "color" "QualityColorDeveloper" } }
		}
		"BackpackItemMouseOverBorder_Developer"
		{
			"Left"		{ "1" { "color" "QualityColorDeveloper_GreyedOut" } "2" { "color" "QualityColorDeveloper_GreyedOut" } }
			"Right"		{ "1" { "color" "QualityColorDeveloper_GreyedOut" } "2" { "color" "QualityColorDeveloper_GreyedOut" } }
			"Top"		{ "1" { "color" "QualityColorDeveloper_GreyedOut" } "2" { "color" "QualityColorDeveloper_GreyedOut" } }
			"Bottom"	{ "1" { "color" "QualityColorDeveloper_GreyedOut" } "2" { "color" "QualityColorDeveloper_GreyedOut" } }
		}
		"BackpackItemGreyedOutBorder_Developer"
		{
			"Left"		{ "1" { "color" "QualityColorDeveloper_GreyedOut" } "2" { "color" "QualityColorDeveloper_GreyedOut" } }
			"Right"		{ "1" { "color" "QualityColorDeveloper_GreyedOut" } "2" { "color" "QualityColorDeveloper_GreyedOut" } }
			"Top"		{ "1" { "color" "QualityColorDeveloper_GreyedOut" } "2" { "color" "QualityColorDeveloper_GreyedOut" } }
			"Bottom"	{ "1" { "color" "QualityColorDeveloper_GreyedOut" } "2" { "color" "QualityColorDeveloper_GreyedOut" } }
		}
		"BackpackItemGreyedOutSelectedBorder_Developer"
		{
			"Left"		{ "1" { "color" "QualityColorDeveloper_GreyedOut" } "2" { "color" "QualityColorDeveloper_GreyedOut" } }
			"Right"		{ "1" { "color" "QualityColorDeveloper_GreyedOut" } "2" { "color" "QualityColorDeveloper_GreyedOut" } }
			"Top"		{ "1" { "color" "QualityColorDeveloper_GreyedOut" } "2" { "color" "QualityColorDeveloper_GreyedOut" } }
			"Bottom"	{ "1" { "color" "QualityColorDeveloper_GreyedOut" } "2" { "color" "QualityColorDeveloper_GreyedOut" } }
		}
		// SelfMade ------------------------------------------------------------------------------------------------
		"BackpackItemBorder_SelfMade"
		{
			"Left"		{ "1" { "color" "QualityColorSelfMade" } "2" { "color" "QualityColorSelfMade" } }
			"Right"		{ "1" { "color" "QualityColorSelfMade" } "2" { "color" "QualityColorSelfMade" } }
			"Top"		{ "1" { "color" "QualityColorSelfMade" } "2" { "color" "QualityColorSelfMade" } }
			"Bottom"	{ "1" { "color" "QualityColorSelfMade" } "2" { "color" "QualityColorSelfMade" } }
		}
		"BackpackItemMouseOverBorder_SelfMade"
		{
			"Left"		{ "1" { "color" "QualityColorSelfMade_GreyedOut" } "2" { "color" "QualityColorSelfMade_GreyedOut" } }
			"Right"		{ "1" { "color" "QualityColorSelfMade_GreyedOut" } "2" { "color" "QualityColorSelfMade_GreyedOut" } }
			"Top"		{ "1" { "color" "QualityColorSelfMade_GreyedOut" } "2" { "color" "QualityColorSelfMade_GreyedOut" } }
			"Bottom"	{ "1" { "color" "QualityColorSelfMade_GreyedOut" } "2" { "color" "QualityColorSelfMade_GreyedOut" } }
		}
		"BackpackItemGreyedOutBorder_SelfMade"
		{
			"Left"		{ "1" { "color" "QualityColorSelfMade_GreyedOut" } "2" { "color" "QualityColorSelfMade_GreyedOut" } }
			"Right"		{ "1" { "color" "QualityColorSelfMade_GreyedOut" } "2" { "color" "QualityColorSelfMade_GreyedOut" } }
			"Top"		{ "1" { "color" "QualityColorSelfMade_GreyedOut" } "2" { "color" "QualityColorSelfMade_GreyedOut" } }
			"Bottom"	{ "1" { "color" "QualityColorSelfMade_GreyedOut" } "2" { "color" "QualityColorSelfMade_GreyedOut" } }
		}
		"BackpackItemGreyedOutSelectedBorder_SelfMade"
		{
			"Left"		{ "1" { "color" "QualityColorSelfMade_GreyedOut" } "2" { "color" "QualityColorSelfMade_GreyedOut" } }
			"Right"		{ "1" { "color" "QualityColorSelfMade_GreyedOut" } "2" { "color" "QualityColorSelfMade_GreyedOut" } }
			"Top"		{ "1" { "color" "QualityColorSelfMade_GreyedOut" } "2" { "color" "QualityColorSelfMade_GreyedOut" } }
			"Bottom"	{ "1" { "color" "QualityColorSelfMade_GreyedOut" } "2" { "color" "QualityColorSelfMade_GreyedOut" } }
		}
		// Customized ------------------------------------------------------------------------------------------------
		"BackpackItemBorder_Customized"
		{
			"Left"		{ "1" { "color" "QualityColorCustomized" } "2" { "color" "QualityColorCustomized" } }
			"Right"		{ "1" { "color" "QualityColorCustomized" } "2" { "color" "QualityColorCustomized" } }
			"Top"		{ "1" { "color" "QualityColorCustomized" } "2" { "color" "QualityColorCustomized" } }
			"Bottom"	{ "1" { "color" "QualityColorCustomized" } "2" { "color" "QualityColorCustomized" } }
		}
		"BackpackItemMouseOverBorder_Customized"
		{
			"Left"		{ "1" { "color" "QualityColorCustomized_GreyedOut" } "2" { "color" "QualityColorCustomized_GreyedOut" } }
			"Right"		{ "1" { "color" "QualityColorCustomized_GreyedOut" } "2" { "color" "QualityColorCustomized_GreyedOut" } }
			"Top"		{ "1" { "color" "QualityColorCustomized_GreyedOut" } "2" { "color" "QualityColorCustomized_GreyedOut" } }
			"Bottom"	{ "1" { "color" "QualityColorCustomized_GreyedOut" } "2" { "color" "QualityColorCustomized_GreyedOut" } }
		}
		"BackpackItemGreyedOutBorder_Customized"
		{
			"Left"		{ "1" { "color" "QualityColorCustomized_GreyedOut" } "2" { "color" "QualityColorCustomized_GreyedOut" } }
			"Right"		{ "1" { "color" "QualityColorCustomized_GreyedOut" } "2" { "color" "QualityColorCustomized_GreyedOut" } }
			"Top"		{ "1" { "color" "QualityColorCustomized_GreyedOut" } "2" { "color" "QualityColorCustomized_GreyedOut" } }
			"Bottom"	{ "1" { "color" "QualityColorCustomized_GreyedOut" } "2" { "color" "QualityColorCustomized_GreyedOut" } }
		}
		"BackpackItemGreyedOutSelectedBorder_Customized"
		{
			"Left"		{ "1" { "color" "QualityColorCustomized_GreyedOut" } "2" { "color" "QualityColorCustomized_GreyedOut" } }
			"Right"		{ "1" { "color" "QualityColorCustomized_GreyedOut" } "2" { "color" "QualityColorCustomized_GreyedOut" } }
			"Top"		{ "1" { "color" "QualityColorCustomized_GreyedOut" } "2" { "color" "QualityColorCustomized_GreyedOut" } }
			"Bottom"	{ "1" { "color" "QualityColorCustomized_GreyedOut" } "2" { "color" "QualityColorCustomized_GreyedOut" } }
		}
		// Strange ------------------------------------------------------------------------------------------------
		"BackpackItemBorder_Strange"
		{
			"Left"		{ "1" { "color" "QualityColorStrange" } "2" { "color" "QualityColorStrange" } }
			"Right"		{ "1" { "color" "QualityColorStrange" } "2" { "color" "QualityColorStrange" } }
			"Top"		{ "1" { "color" "QualityColorStrange" } "2" { "color" "QualityColorStrange" } }
			"Bottom"	{ "1" { "color" "QualityColorStrange" } "2" { "color" "QualityColorStrange" } }
		}
		"BackpackItemMouseOverBorder_Strange"
		{
			"Left"		{ "1" { "color" "QualityColorStrange_GreyedOut" } "2" { "color" "QualityColorStrange_GreyedOut" } }
			"Right"		{ "1" { "color" "QualityColorStrange_GreyedOut" } "2" { "color" "QualityColorStrange_GreyedOut" } }
			"Top"		{ "1" { "color" "QualityColorStrange_GreyedOut" } "2" { "color" "QualityColorStrange_GreyedOut" } }
			"Bottom"	{ "1" { "color" "QualityColorStrange_GreyedOut" } "2" { "color" "QualityColorStrange_GreyedOut" } }
		}
		"BackpackItemGreyedOutBorder_Strange"
		{
			"Left"		{ "1" { "color" "QualityColorStrange_GreyedOut" } "2" { "color" "QualityColorStrange_GreyedOut" } }
			"Right"		{ "1" { "color" "QualityColorStrange_GreyedOut" } "2" { "color" "QualityColorStrange_GreyedOut" } }
			"Top"		{ "1" { "color" "QualityColorStrange_GreyedOut" } "2" { "color" "QualityColorStrange_GreyedOut" } }
			"Bottom"	{ "1" { "color" "QualityColorStrange_GreyedOut" } "2" { "color" "QualityColorStrange_GreyedOut" } }
		}
		"BackpackItemGreyedOutSelectedBorder_Strange"
		{
			"Left"		{ "1" { "color" "QualityColorStrange_GreyedOut" } "2" { "color" "QualityColorStrange_GreyedOut" } }
			"Right"		{ "1" { "color" "QualityColorStrange_GreyedOut" } "2" { "color" "QualityColorStrange_GreyedOut" } }
			"Top"		{ "1" { "color" "QualityColorStrange_GreyedOut" } "2" { "color" "QualityColorStrange_GreyedOut" } }
			"Bottom"	{ "1" { "color" "QualityColorStrange_GreyedOut" } "2" { "color" "QualityColorStrange_GreyedOut" } }
		}
		// Completed ------------------------------------------------------------------------------------------------
		"BackpackItemBorder_Completed"
		{
			"Left"		{ "1" { "color" "QualityColorCompleted" } "2" { "color" "QualityColorCompleted" } }
			"Right"		{ "1" { "color" "QualityColorCompleted" } "2" { "color" "QualityColorCompleted" } }
			"Top"		{ "1" { "color" "QualityColorCompleted" } "2" { "color" "QualityColorCompleted" } }
			"Bottom"	{ "1" { "color" "QualityColorCompleted" } "2" { "color" "QualityColorCompleted" } }
		}
		"BackpackItemMouseOverBorder_Completed"
		{
			"Left"		{ "1" { "color" "QualityColorCompleted_GreyedOut" } "2" { "color" "QualityColorCompleted_GreyedOut" } }
			"Right"		{ "1" { "color" "QualityColorCompleted_GreyedOut" } "2" { "color" "QualityColorCompleted_GreyedOut" } }
			"Top"		{ "1" { "color" "QualityColorCompleted_GreyedOut" } "2" { "color" "QualityColorCompleted_GreyedOut" } }
			"Bottom"	{ "1" { "color" "QualityColorCompleted_GreyedOut" } "2" { "color" "QualityColorCompleted_GreyedOut" } }
		}
		"BackpackItemGreyedOutBorder_Completed"
		{
			"Left"		{ "1" { "color" "QualityColorCompleted_GreyedOut" } "2" { "color" "QualityColorCompleted_GreyedOut" } }
			"Right"		{ "1" { "color" "QualityColorCompleted_GreyedOut" } "2" { "color" "QualityColorCompleted_GreyedOut" } }
			"Top"		{ "1" { "color" "QualityColorCompleted_GreyedOut" } "2" { "color" "QualityColorCompleted_GreyedOut" } }
			"Bottom"	{ "1" { "color" "QualityColorCompleted_GreyedOut" } "2" { "color" "QualityColorCompleted_GreyedOut" } }
		}
		"BackpackItemGreyedOutSelectedBorder_Completed"
		{
			"Left"		{ "1" { "color" "QualityColorCompleted_GreyedOut" } "2" { "color" "QualityColorCompleted_GreyedOut" } }
			"Right"		{ "1" { "color" "QualityColorCompleted_GreyedOut" } "2" { "color" "QualityColorCompleted_GreyedOut" } }
			"Top"		{ "1" { "color" "QualityColorCompleted_GreyedOut" } "2" { "color" "QualityColorCompleted_GreyedOut" } }
			"Bottom"	{ "1" { "color" "QualityColorCompleted_GreyedOut" } "2" { "color" "QualityColorCompleted_GreyedOut" } }
		}
		// ***************************************************************************
		// Rarity Default
		"BackpackItemBorder_RarityDefault"
		{
			"Left"		{ "1" { "color" "ItemRarityDefault" } "2" { "color" "ItemRarityDefault" } }
			"Right"		{ "1" { "color" "ItemRarityDefault" } "2" { "color" "ItemRarityDefault" } }
			"Top"		{ "1" { "color" "ItemRarityDefault" } "2" { "color" "ItemRarityDefault" } }
			"Bottom"	{ "1" { "color" "ItemRarityDefault" } "2" { "color" "ItemRarityDefault" } }
		}
		"BackpackItemMouseOverBorder_RarityDefault"
		{
			"Left"		{ "1" { "color" "ItemRarityDefault_GreyedOut" } "2" { "color" "ItemRarityDefault_GreyedOut" } }
			"Right"		{ "1" { "color" "ItemRarityDefault_GreyedOut" } "2" { "color" "ItemRarityDefault_GreyedOut" } }
			"Top"		{ "1" { "color" "ItemRarityDefault_GreyedOut" } "2" { "color" "ItemRarityDefault_GreyedOut" } }
			"Bottom"	{ "1" { "color" "ItemRarityDefault_GreyedOut" } "2" { "color" "ItemRarityDefault_GreyedOut" } }
		}
		"BackpackItemGreyedOutBorder_RarityDefault"
		{
			"Left"		{ "1" { "color" "ItemRarityDefault_GreyedOut" } "2" { "color" "ItemRarityDefault_GreyedOut" } }
			"Right"		{ "1" { "color" "ItemRarityDefault_GreyedOut" } "2" { "color" "ItemRarityDefault_GreyedOut" } }
			"Top"		{ "1" { "color" "ItemRarityDefault_GreyedOut" } "2" { "color" "ItemRarityDefault_GreyedOut" } }
			"Bottom"	{ "1" { "color" "ItemRarityDefault_GreyedOut" } "2" { "color" "ItemRarityDefault_GreyedOut" } }
		}
		"BackpackItemGreyedOutSelectedBorder_RarityDefault"
		{
			"Left"		{ "1" { "color" "ItemRarityDefault_GreyedOut" } "2" { "color" "ItemRarityDefault_GreyedOut" } }
			"Right"		{ "1" { "color" "ItemRarityDefault_GreyedOut" } "2" { "color" "ItemRarityDefault_GreyedOut" } }
			"Top"		{ "1" { "color" "ItemRarityDefault_GreyedOut" } "2" { "color" "ItemRarityDefault_GreyedOut" } }
			"Bottom"	{ "1" { "color" "ItemRarityDefault_GreyedOut" } "2" { "color" "ItemRarityDefault_GreyedOut" } }
		}
		// ***************************************************
		"BackpackItemBorder_RarityCommon"
		{
			"Left"		{ "1" { "color" "ItemRarityCommon" } "2" { "color" "ItemRarityCommon" } }
			"Right"		{ "1" { "color" "ItemRarityCommon" } "2" { "color" "ItemRarityCommon" } }
			"Top"		{ "1" { "color" "ItemRarityCommon" } "2" { "color" "ItemRarityCommon" } }
			"Bottom"	{ "1" { "color" "ItemRarityCommon" } "2" { "color" "ItemRarityCommon" } }
		}
		"BackpackItemMouseOverBorder_RarityCommon"
		{
			"Left"		{ "1" { "color" "ItemRarityCommon_GreyedOut" } "2" { "color" "ItemRarityCommon_GreyedOut" } }
			"Right"		{ "1" { "color" "ItemRarityCommon_GreyedOut" } "2" { "color" "ItemRarityCommon_GreyedOut" } }
			"Top"		{ "1" { "color" "ItemRarityCommon_GreyedOut" } "2" { "color" "ItemRarityCommon_GreyedOut" } }
			"Bottom"	{ "1" { "color" "ItemRarityCommon_GreyedOut" } "2" { "color" "ItemRarityCommon_GreyedOut" } }
		}
		"BackpackItemGreyedOutBorder_RarityCommon"
		{
			"Left"		{ "1" { "color" "ItemRarityCommon_GreyedOut" } "2" { "color" "ItemRarityCommon_GreyedOut" } }
			"Right"		{ "1" { "color" "ItemRarityCommon_GreyedOut" } "2" { "color" "ItemRarityCommon_GreyedOut" } }
			"Top"		{ "1" { "color" "ItemRarityCommon_GreyedOut" } "2" { "color" "ItemRarityCommon_GreyedOut" } }
			"Bottom"	{ "1" { "color" "ItemRarityCommon_GreyedOut" } "2" { "color" "ItemRarityCommon_GreyedOut" } }
		}
		"BackpackItemGreyedOutSelectedBorder_RarityCommon"
		{
			"Left"		{ "1" { "color" "ItemRarityCommon_GreyedOut" } "2" { "color" "ItemRarityCommon_GreyedOut" } }
			"Right"		{ "1" { "color" "ItemRarityCommon_GreyedOut" } "2" { "color" "ItemRarityCommon_GreyedOut" } }
			"Top"		{ "1" { "color" "ItemRarityCommon_GreyedOut" } "2" { "color" "ItemRarityCommon_GreyedOut" } }
			"Bottom"	{ "1" { "color" "ItemRarityCommon_GreyedOut" } "2" { "color" "ItemRarityCommon_GreyedOut" } }
		}
		//
		"BackpackItemBorder_RarityUncommon"
		{
			"Left"		{ "1" { "color" "ItemRarityUncommon" } "2" { "color" "ItemRarityUncommon" } }
			"Right"		{ "1" { "color" "ItemRarityUncommon" } "2" { "color" "ItemRarityUncommon" } }
			"Top"		{ "1" { "color" "ItemRarityUncommon" } "2" { "color" "ItemRarityUncommon" } }
			"Bottom"	{ "1" { "color" "ItemRarityUncommon" } "2" { "color" "ItemRarityUncommon" } }
		}
		"BackpackItemMouseOverBorder_RarityUncommon"
		{
			"Left"		{ "1" { "color" "ItemRarityUncommon_GreyedOut" } "2" { "color" "ItemRarityUncommon_GreyedOut" } }
			"Right"		{ "1" { "color" "ItemRarityUncommon_GreyedOut" } "2" { "color" "ItemRarityUncommon_GreyedOut" } }
			"Top"		{ "1" { "color" "ItemRarityUncommon_GreyedOut" } "2" { "color" "ItemRarityUncommon_GreyedOut" } }
			"Bottom"	{ "1" { "color" "ItemRarityUncommon_GreyedOut" } "2" { "color" "ItemRarityUncommon_GreyedOut" } }
		}
		"BackpackItemGreyedOutBorder_RarityUncommon"
		{
			"Left"		{ "1" { "color" "ItemRarityUncommon_GreyedOut" } "2" { "color" "ItemRarityUncommon_GreyedOut" } }
			"Right"		{ "1" { "color" "ItemRarityUncommon_GreyedOut" } "2" { "color" "ItemRarityUncommon_GreyedOut" } }
			"Top"		{ "1" { "color" "ItemRarityUncommon_GreyedOut" } "2" { "color" "ItemRarityUncommon_GreyedOut" } }
			"Bottom"	{ "1" { "color" "ItemRarityUncommon_GreyedOut" } "2" { "color" "ItemRarityUncommon_GreyedOut" } }
		}
		"BackpackItemGreyedOutSelectedBorder_RarityUncommon"
		{
			"Left"		{ "1" { "color" "ItemRarityUncommon_GreyedOut" } "2" { "color" "ItemRarityUncommon_GreyedOut" } }
			"Right"		{ "1" { "color" "ItemRarityUncommon_GreyedOut" } "2" { "color" "ItemRarityUncommon_GreyedOut" } }
			"Top"		{ "1" { "color" "ItemRarityUncommon_GreyedOut" } "2" { "color" "ItemRarityUncommon_GreyedOut" } }
			"Bottom"	{ "1" { "color" "ItemRarityUncommon_GreyedOut" } "2" { "color" "ItemRarityUncommon_GreyedOut" } }
		}
		//**************
		"BackpackItemBorder_RarityRare"
		{
			"Left"		{ "1" { "color" "ItemRarityRare" } "2" { "color" "ItemRarityRare" } }
			"Right"		{ "1" { "color" "ItemRarityRare" } "2" { "color" "ItemRarityRare" } }
			"Top"		{ "1" { "color" "ItemRarityRare" } "2" { "color" "ItemRarityRare" } }
			"Bottom"	{ "1" { "color" "ItemRarityRare" } "2" { "color" "ItemRarityRare" } }
		}
		"BackpackItemMouseOverBorder_RarityRare"
		{
			"Left"		{ "1" { "color" "ItemRarityRare_GreyedOut" } "2" { "color" "ItemRarityRare_GreyedOut" } }
			"Right"		{ "1" { "color" "ItemRarityRare_GreyedOut" } "2" { "color" "ItemRarityRare_GreyedOut" } }
			"Top"		{ "1" { "color" "ItemRarityRare_GreyedOut" } "2" { "color" "ItemRarityRare_GreyedOut" } }
			"Bottom"	{ "1" { "color" "ItemRarityRare_GreyedOut" } "2" { "color" "ItemRarityRare_GreyedOut" } }
		}
		"BackpackItemGreyedOutBorder_RarityRare"
		{
			"Left"		{ "1" { "color" "ItemRarityRare_GreyedOut" } "2" { "color" "ItemRarityRare_GreyedOut" } }
			"Right"		{ "1" { "color" "ItemRarityRare_GreyedOut" } "2" { "color" "ItemRarityRare_GreyedOut" } }
			"Top"		{ "1" { "color" "ItemRarityRare_GreyedOut" } "2" { "color" "ItemRarityRare_GreyedOut" } }
			"Bottom"	{ "1" { "color" "ItemRarityRare_GreyedOut" } "2" { "color" "ItemRarityRare_GreyedOut" } }
		}
		"BackpackItemGreyedOutSelectedBorder_RarityRare"
		{
			"Left"		{ "1" { "color" "ItemRarityRare_GreyedOut" } "2" { "color" "ItemRarityRare_GreyedOut" } }
			"Right"		{ "1" { "color" "ItemRarityRare_GreyedOut" } "2" { "color" "ItemRarityRare_GreyedOut" } }
			"Top"		{ "1" { "color" "ItemRarityRare_GreyedOut" } "2" { "color" "ItemRarityRare_GreyedOut" } }
			"Bottom"	{ "1" { "color" "ItemRarityRare_GreyedOut" } "2" { "color" "ItemRarityRare_GreyedOut" } }
		}
		//******************
		"BackpackItemBorder_RarityMythical"
		{
			"Left"		{ "1" { "color" "ItemRarityMythical" } "2" { "color" "ItemRarityMythical" } }
			"Right"		{ "1" { "color" "ItemRarityMythical" } "2" { "color" "ItemRarityMythical" } }
			"Top"		{ "1" { "color" "ItemRarityMythical" } "2" { "color" "ItemRarityMythical" } }
			"Bottom"	{ "1" { "color" "ItemRarityMythical" } "2" { "color" "ItemRarityMythical" } }
		}
		"BackpackItemMouseOverBorder_RarityMythical"
		{
			"Left"		{ "1" { "color" "ItemRarityMythical_GreyedOut" } "2" { "color" "ItemRarityMythical_GreyedOut" } }
			"Right"		{ "1" { "color" "ItemRarityMythical_GreyedOut" } "2" { "color" "ItemRarityMythical_GreyedOut" } }
			"Top"		{ "1" { "color" "ItemRarityMythical_GreyedOut" } "2" { "color" "ItemRarityMythical_GreyedOut" } }
			"Bottom"	{ "1" { "color" "ItemRarityMythical_GreyedOut" } "2" { "color" "ItemRarityMythical_GreyedOut" } }
		}
		"BackpackItemGreyedOutBorder_RarityMythical"
		{
			"Left"		{ "1" { "color" "ItemRarityMythical_GreyedOut" } "2" { "color" "ItemRarityMythical_GreyedOut" } }
			"Right"		{ "1" { "color" "ItemRarityMythical_GreyedOut" } "2" { "color" "ItemRarityMythical_GreyedOut" } }
			"Top"		{ "1" { "color" "ItemRarityMythical_GreyedOut" } "2" { "color" "ItemRarityMythical_GreyedOut" } }
			"Bottom"	{ "1" { "color" "ItemRarityMythical_GreyedOut" } "2" { "color" "ItemRarityMythical_GreyedOut" } }
		}
		"BackpackItemGreyedOutSelectedBorder_RarityMythical"
		{
			"Left"		{ "1" { "color" "ItemRarityMythical_GreyedOut" } "2" { "color" "ItemRarityMythical_GreyedOut" } }
			"Right"		{ "1" { "color" "ItemRarityMythical_GreyedOut" } "2" { "color" "ItemRarityMythical_GreyedOut" } }
			"Top"		{ "1" { "color" "ItemRarityMythical_GreyedOut" } "2" { "color" "ItemRarityMythical_GreyedOut" } }
			"Bottom"	{ "1" { "color" "ItemRarityMythical_GreyedOut" } "2" { "color" "ItemRarityMythical_GreyedOut" } }
		}
		// ***************************************************
		"BackpackItemBorder_RarityLegendary"
		{
			"Left"		{ "1" { "color" "ItemRarityLegendary" } "2" { "color" "ItemRarityLegendary" } }
			"Right"		{ "1" { "color" "ItemRarityLegendary" } "2" { "color" "ItemRarityLegendary" } }
			"Top"		{ "1" { "color" "ItemRarityLegendary" } "2" { "color" "ItemRarityLegendary" } }
			"Bottom"	{ "1" { "color" "ItemRarityLegendary" } "2" { "color" "ItemRarityLegendary" } }
		}
		"BackpackItemMouseOverBorder_RarityLegendary"
		{
			"Left"		{ "1" { "color" "ItemRarityLegendary_GreyedOut" } "2" { "color" "ItemRarityLegendary_GreyedOut" } }
			"Right"		{ "1" { "color" "ItemRarityLegendary_GreyedOut" } "2" { "color" "ItemRarityLegendary_GreyedOut" } }
			"Top"		{ "1" { "color" "ItemRarityLegendary_GreyedOut" } "2" { "color" "ItemRarityLegendary_GreyedOut" } }
			"Bottom"	{ "1" { "color" "ItemRarityLegendary_GreyedOut" } "2" { "color" "ItemRarityLegendary_GreyedOut" } }
		}
		"BackpackItemGreyedOutBorder_RarityLegendary"
		{
			"Left"		{ "1" { "color" "ItemRarityLegendary_GreyedOut" } "2" { "color" "ItemRarityLegendary_GreyedOut" } }
			"Right"		{ "1" { "color" "ItemRarityLegendary_GreyedOut" } "2" { "color" "ItemRarityLegendary_GreyedOut" } }
			"Top"		{ "1" { "color" "ItemRarityLegendary_GreyedOut" } "2" { "color" "ItemRarityLegendary_GreyedOut" } }
			"Bottom"	{ "1" { "color" "ItemRarityLegendary_GreyedOut" } "2" { "color" "ItemRarityLegendary_GreyedOut" } }
		}
		"BackpackItemGreyedOutSelectedBorder_RarityLegendary"
		{
			"Left"		{ "1" { "color" "ItemRarityLegendary_GreyedOut" } "2" { "color" "ItemRarityLegendary_GreyedOut" } }
			"Right"		{ "1" { "color" "ItemRarityLegendary_GreyedOut" } "2" { "color" "ItemRarityLegendary_GreyedOut" } }
			"Top"		{ "1" { "color" "ItemRarityLegendary_GreyedOut" } "2" { "color" "ItemRarityLegendary_GreyedOut" } }
			"Bottom"	{ "1" { "color" "ItemRarityLegendary_GreyedOut" } "2" { "color" "ItemRarityLegendary_GreyedOut" } }
		}
		//*********************************************
		"BackpackItemBorder_RarityAncient"
		{
			"Left"		{ "1" { "color" "ItemRarityAncient" } "2" { "color" "ItemRarityAncient" } }
			"Right"		{ "1" { "color" "ItemRarityAncient" } "2" { "color" "ItemRarityAncient" } }
			"Top"		{ "1" { "color" "ItemRarityAncient" } "2" { "color" "ItemRarityAncient" } }
			"Bottom"	{ "1" { "color" "ItemRarityAncient" } "2" { "color" "ItemRarityAncient" } }
		}
		"BackpackItemMouseOverBorder_RarityAncient"
		{
			"Left"		{ "1" { "color" "ItemRarityAncient_GreyedOut" } "2" { "color" "ItemRarityAncient_GreyedOut" } }
			"Right"		{ "1" { "color" "ItemRarityAncient_GreyedOut" } "2" { "color" "ItemRarityAncient_GreyedOut" } }
			"Top"		{ "1" { "color" "ItemRarityAncient_GreyedOut" } "2" { "color" "ItemRarityAncient_GreyedOut" } }
			"Bottom"	{ "1" { "color" "ItemRarityAncient_GreyedOut" } "2" { "color" "ItemRarityAncient_GreyedOut" } }
		}
		"BackpackItemGreyedOutBorder_RarityAncient"
		{
			"Left"		{ "1" { "color" "ItemRarityAncient_GreyedOut" } "2" { "color" "ItemRarityAncient_GreyedOut" } }
			"Right"		{ "1" { "color" "ItemRarityAncient_GreyedOut" } "2" { "color" "ItemRarityAncient_GreyedOut" } }
			"Top"		{ "1" { "color" "ItemRarityAncient_GreyedOut" } "2" { "color" "ItemRarityAncient_GreyedOut" } }
			"Bottom"	{ "1" { "color" "ItemRarityAncient_GreyedOut" } "2" { "color" "ItemRarityAncient_GreyedOut" } }
		}
		"BackpackItemGreyedOutSelectedBorder_RarityAncient"
		{
			"Left"		{ "1" { "color" "ItemRarityAncient_GreyedOut" } "2" { "color" "ItemRarityAncient_GreyedOut" } }
			"Right"		{ "1" { "color" "ItemRarityAncient_GreyedOut" } "2" { "color" "ItemRarityAncient_GreyedOut" } }
			"Top"		{ "1" { "color" "ItemRarityAncient_GreyedOut" } "2" { "color" "ItemRarityAncient_GreyedOut" } }
			"Bottom"	{ "1" { "color" "ItemRarityAncient_GreyedOut" } "2" { "color" "ItemRarityAncient_GreyedOut" } }
		}
		"StoreItemBorder"
		{
			"Left"		{ "1" { "color" "ItemRarityDefault" } "2" { "color" "ItemRarityDefault" } }
			"Right"		{ "1" { "color" "ItemRarityDefault" } "2" { "color" "ItemRarityDefault" } }
			"Top"		{ "1" { "color" "ItemRarityDefault" } "2" { "color" "ItemRarityDefault" } }
			"Bottom"	{ "1" { "color" "ItemRarityDefault" } "2" { "color" "ItemRarityDefault" } }
		}
		"StoreItemBorderMouseOver"
		{
			"Left"		{ "1" { "color" "Gray" } "2" { "color" "Gray" } }
			"Right"		{ "1" { "color" "Gray" } "2" { "color" "Gray" } }
			"Top"		{ "1" { "color" "Gray" } "2" { "color" "Gray" } }
			"Bottom"	{ "1" { "color" "Gray" } "2" { "color" "Gray" } }
		}
		"StoreItemBorderSelected"
		{
			"Left"		{ "1" { "color" "White" } "2" { "color" "White" } }
			"Right"		{ "1" { "color" "White" } "2" { "color" "White" } }
			"Top"		{ "1" { "color" "White" } "2" { "color" "White" } }
			"Bottom"	{ "1" { "color" "White" } "2" { "color" "White" } }
		}
		"MainMenuButtonGlow"
		{
			"Image" "White" "color" "Gray" "bordertype" "scalable_image"
		}
		"MainMenuButtonGlow2"
		{
			"Image" "White" "color" "Gray" "bordertype" "scalable_image"
		}
		"NotificationDefault"
		{
			"Image" "White" "color" "Button_Bright" "bordertype" "scalable_image"
		}
		"NotificationHighPriority"
		{
			"Image" "White" "color" "Button_Bright" "bordertype" "scalable_image"
		}
		"MainMenuButtonDepressed"
		{
			"Image" "White" "color" "Button_Bright" "bordertype" "scalable_image"
		}
		"MainMenuButtonDepressedArmed"
		{
			"Image" "White" "color" "Button_Hover" "bordertype" "scalable_image"
		}
		"MainMenuButtonDefault"
		{
			"Image" "White" "color" "Button_Bright" "bordertype" "scalable_image"
		}
		"MainMenuButtonArmed"
		{
			"Image" "White" "color" "Button_Hover" "bordertype" "scalable_image"
		}
		"MainMenuButtonDisabled"
		{
			"Image" "White" "color" "Button_Dark" "bordertype" "scalable_image"
		}
		"MainMenuMiniButtonDefault"
		{
			"Image" "White" "color" "Button_Bright" "bordertype" "scalable_image"
		}
		"MainMenuMiniButtonArmed"
		{
			"Image" "White" "color" "Button_Hover" "bordertype" "scalable_image"
		}
		"MainMenuBGBorder"
		{
			"Image" "White" "color" "Background_Dark" "bordertype" "scalable_image"
		}
		"MainMenuBGBorderAlpha"
		{
			"Image" "White" "color" "Background_Dark" "bordertype" "scalable_image"
		}
		"MainMenuBlogTabBG"
		{
			"Image" "White" "color" "Background_Dark" "bordertype" "scalable_image"
		}
		"MainMenuHighlightBorder"
		{
			"Image" "White" "color" "Background_Bright" "bordertype" "scalable_image"
		}
		"TrainingResultsBG"
		{
			"Image" "White" "color" "Background_Dark" "bordertype" "scalable_image"
		}
		"StoreInnerShadowBorder"
		{
			"Image" "White" "color" "Blank" "bordertype" "scalable_image"
		}
		"StoreNewBorder"
		{
			"Image" "White" "color" "QualityColorUnique" "bordertype" "scalable_image"
		}
		"StoreHighlightedBorder"
		{
			"Image" "White" "color" "245 130 10 255" "bordertype" "scalable_image"
		}
		"StoreHighlightedBackgroundBorder"
		{
			"Image" "White" "color" "Gray" "bordertype" "scalable_image"
		}
		"StoreDiscountBorder"
		{
			"Image" "White" "color" "CreditsGreen" "bordertype" "scalable_image"
		}
		"StorePreviewBorder"
		{
			"Image" "White" "color" "Background_Dark" "bordertype" "scalable_image"
		}
		"StoreAddToCart"
		{
			"Image" "White" "color" "Button_Bright" "bordertype" "scalable_image"
		}
		"StorePreviewTabSelected"
		{
			"Image" "White" "color" "Button_Hover" "bordertype" "scalable_image"
		}
		"StorePreviewTabUnselected"
		{
			"Image" "White" "color" "Button_Bright" "bordertype" "scalable_image"
		}
		"StorePromotion"
		{
			"Image" "White" "color" "Gray" "bordertype" "scalable_image"
		}
		"ArmoryScrollbarBox"
		{
			"Image" "White" "color" "Blank" "bordertype" "scalable_image"
		}
		"ArmoryScrollbarWell"
		{
			"Image" "White" "color" "Black" "bordertype" "scalable_image"
		}
		"QuickplayBorder"
		{
			"Left"		{ "1" { "color" "White" } "2" { "color" "White" } }
			"Right"		{ "1" { "color" "White" } "2" { "color" "White" } }
			"Top"		{ "1" { "color" "White" } "2" { "color" "White" } }
			"Bottom"	{ "1" { "color" "White" } "2" { "color" "White" } }
		}
		"SortCategoryBorder"
		{
			"Right"		{ "1" { "color" "Background_Bright" } }
		}
		"SteamWorkshopBorder"
		{
			"Left"		{ "1" { "color" "Background_Bright" } "2" { "color" "Background_Bright" } }
			"Right"		{ "1" { "color" "Background_Bright" } "2" { "color" "Background_Bright" } }
			"Top"		{ "1" { "color" "Background_Bright" } "2" { "color" "Background_Bright" } }
			"Bottom"	{ "1" { "color" "Background_Bright" } "2" { "color" "Background_Bright" } }
		}
		"ReplayFatLineBorderRedBGOpaque"
		{
			"Image" "White" "color" "Red" "bordertype" "scalable_image"
		}
		"ReplayFatLineBorderOpaque"
		{
			"Image" "White" "color" "Background_Dark" "bordertype" "scalable_image"
		}
		"ReplayGrayDialogBorder"
		{
			"Image" "White" "color" "Background_Dark" "bordertype" "scalable_image"
		}
		"ReplayOutlinedGreyBox"
		{
			"Image" "White" "color" "Background_Dark" "bordertype" "scalable_image"
		}
		"ReplayOutlinedDullGreyBox"
		{
			"Image" "White" "color" "Background_Dark" "bordertype" "scalable_image"
		}
		"ReplayThinLineBorder"
		{
			"Image" "White" "color" "Background_Dark" "bordertype" "scalable_image"
		}
		"ReplayDefaultBorder"
		{
			"Image" "White" "color" "Background_Dark" "bordertype" "scalable_image"
		}
		"ReplayHighlightBorder"
		{
			"Image" "White" "color" "Background_Dark" "bordertype" "scalable_image"
		}
		"ReplayBalloonBorder"
		{
			"Image" "White" "color" "Black" "bordertype" "scalable_image"
		}
		"ReplayBrowser.ScrollBar.SliderButton.Border"
		{
		}
		"QuestStatusBorder"
		{
			"Image" "White" "color" "TransparentBlack" "bordertype" "scalable_image"
		}
		"RedWithThinBorder"
		{
			"Image" "White" "color" "Red" "bordertype" "scalable_image"
		}
		"BlueWithThinBorder"
		{
			"Image" "White" "color" "Blue" "bordertype" "scalable_image"
		}
		"InnerShadowBorder"
		{
			"bordertype"									"scalable_image"
			"backgroundtype"								"2"

			"Image"											"inner_shadow_border"
			"src_corner_height"								"5"
			"src_corner_width"								"5"
			"draw_corner_width"								"5"
			"draw_corner_height"							"5"
		}
		"InnerShadowBorderThin"
		{
			"bordertype"									"scalable_image"
			"backgroundtype"								"2"

			"Image"											"inner_shadow_border"
			"src_corner_height"								"5"
			"src_corner_width"								"5"
			"draw_corner_width"								"4"
			"draw_corner_height"							"4"
		}
		"OuterShadowBorder"
		{
			"bordertype"									"scalable_image"
			"backgroundtype"								"2"

			"Image"											"outer_shadow_border"
			"src_corner_height"								"8"
			"src_corner_width"								"8"
			"draw_corner_width"								"8"
			"draw_corner_height"							"8"
		}
		"OuterShadowBorderThin"
		{
			"bordertype"									"scalable_image"
			"backgroundtype"								"2"

			"Image"											"outer_shadow_border"
			"src_corner_height"								"8"
			"src_corner_width"								"8"
			"draw_corner_width"								"4"
			"draw_corner_height"							"4"
		}
		"CYOAScreenBorder"
		{
			"Image" "White" "color" "Background_Dark" "bordertype" "scalable_image"
		}
		"CYOANodeViewBorder"
		{
			"Image" "White" "color" "Background_Dark" "bordertype" "scalable_image"
		}
		"CYOANodeViewBorder_Active"
		{
			"Left"		{ "1" { "color" "QuestMap_ActiveOrange" } "2" { "color" "QuestMap_ActiveOrange" } }
			"Right"		{ "1" { "color" "QuestMap_ActiveOrange" } "2" { "color" "QuestMap_ActiveOrange" } }
			"Top"		{ "1" { "color" "QuestMap_ActiveOrange" } "2" { "color" "QuestMap_ActiveOrange" } }
			"Bottom"	{ "1" { "color" "QuestMap_ActiveOrange" } "2" { "color" "QuestMap_ActiveOrange" } }
		}
		"CYOANodeViewBorder_Inactive"
		{
			"Left"		{ "1" { "color" "Background_Main" } "2" { "color" "Background_Main" } }
			"Right"		{ "1" { "color" "Background_Main" } "2" { "color" "Background_Main" } }
			"Top"		{ "1" { "color" "Background_Main" } "2" { "color" "Background_Main" } }
			"Bottom"	{ "1" { "color" "Background_Main" } "2" { "color" "Background_Main" } }
		}
		"CYOANodeViewBorder_TurnIn"
		{
			"Left"		{ "1" { "color" "GreenSolid" } "2" { "color" "GreenSolid" } }
			"Right"		{ "1" { "color" "GreenSolid" } "2" { "color" "GreenSolid" } }
			"Top"		{ "1" { "color" "GreenSolid" } "2" { "color" "GreenSolid" } }
			"Bottom"	{ "1" { "color" "GreenSolid" } "2" { "color" "GreenSolid" } }
		}
		"CYOAPopupBorder"
		{
			"Left"		{ "1" { "color" "QuestMap_ActiveOrange" } "2" { "color" "QuestMap_ActiveOrange" } }
			"Right"		{ "1" { "color" "QuestMap_ActiveOrange" } "2" { "color" "QuestMap_ActiveOrange" } }
			"Top"		{ "1" { "color" "QuestMap_ActiveOrange" } "2" { "color" "QuestMap_ActiveOrange" } }
			"Bottom"	{ "1" { "color" "QuestMap_ActiveOrange" } "2" { "color" "QuestMap_ActiveOrange" } }
		}
		"FriendHighlightBorder"
		{
			"Left"		{ "1" { "color" "CreditsGreen" } "2" { "color" "CreditsGreen" } }
			"Right"		{ "1" { "color" "CreditsGreen" } "2" { "color" "CreditsGreen" } }
			"Top"		{ "1" { "color" "CreditsGreen" } "2" { "color" "CreditsGreen" } }
			"Bottom"	{ "1" { "color" "CreditsGreen" } "2" { "color" "CreditsGreen" } }
		}
		"FriendHighlightBorderThick"
		{
			"Left"		{ "1" { "color" "CreditsGreen" } "2" { "color" "CreditsGreen" } }
			"Right"		{ "1" { "color" "CreditsGreen" } "2" { "color" "CreditsGreen" } }
			"Top"		{ "1" { "color" "CreditsGreen" } "2" { "color" "CreditsGreen" } }
			"Bottom"	{ "1" { "color" "CreditsGreen" } "2" { "color" "CreditsGreen" } }
		}
	}
}
