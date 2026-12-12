# Writes the HUD Settings menu's borders (menu_kit.py's B_* names) into resource/scheme/borders_scheme.res, after
# Menu_Tag_Solid, replacing the block a previous run wrote. Their colours are in colors_scheme.res; their images come from
# make_menu_textures.py. Usage, from the HUD root: python tools/make_menu_borders.py (then restart TF2)
from pathlib import Path

P = Path(__file__).resolve().parent.parent / "resource/scheme/borders_scheme.res"
E, BEVEL, DARK = "Toggle_Button_Edge", "Toggle_Button_Bevel", "Menu_Key_Dark"
SUNK_TOP = ["0 0 0 200", "0 0 0 150", "0 0 0 100", "0 0 0 60", "0 0 0 30"]   # like Button_Press
SUNK_LEFT = ["0 0 0 120", "0 0 0 60"]


def side(lines):
    if not lines:
        return '{ "1" { "color" "Blank" } }'
    return "{ " + " ".join(f'"{i}" {{ "color" "{c}" "offset" "0 0" }}' for i, c in enumerate(lines, 1)) + " }"


def lines_border(name, comment, left=(), right=(), top=(), bottom=()):
    out = [f'        "{name}"'.ljust(36) + f" // {comment}", "        {"]
    for s, lines in (("Left", left), ("Right", right), ("Top", top), ("Bottom", bottom)):
        out.append(f'            "{s}"'.ljust(24) + side(list(lines)))
    out.append("        }")
    return out


def image_border(name, comment, img, src, draw):
    return [f'        "{name}"'.ljust(36) + f" // {comment}", "        {",
            '            "bordertype"                "scalable_image"',
            '            "color"                     "White"',
            f'            "image"                     "{img}"',
            f'            "src_corner_width"          "{src}"',
            f'            "src_corner_height"         "{src}"',
            f'            "draw_corner_width"         "{draw}"',
            f'            "draw_corner_height"        "{draw}"',
            "        }"]


B = ["        // HUD Settings menu (tools/menu_kit.py, B_*). Lines are a pixel each, so they stay thin at any resolution, like",
     "        // the mockup's 1 px and 2 px lines. Their colours are opaque, worked out over what they're drawn on (colors_scheme.res).",
     "        // A key's edges are a border of their own, so keys in a strip share each edge line: a key leaves out its right or",
     "        // bottom edge when its neighbour draws one. Highlights are the line inside the edge."]
for sides in ("LT", "LTR", "LTB"):
    B += lines_border(f"Menu_Edge_{sides}", f"a key's edge on its {', '.join(sides)} sides",
                      left=[E] if "L" in sides else [], right=[E] if "R" in sides else [],
                      top=[E] if "T" in sides else [], bottom=[E] if "B" in sides else [])
B += lines_border("Menu_Raised", "a key's highlight and shadow line, inside its top and bottom edges",
                  top=["Blank", BEVEL], bottom=["Blank", DARK])
B += lines_border("Menu_Raised_Open", "the same for a key with no bottom edge (a grid key above another)",
                  top=["Blank", BEVEL], bottom=[DARK])
B += lines_border("Menu_Raised_Hover", "a hovered key's highlight. Its lamp covers the shadow line",
                  top=["Blank", "Menu_Hover_Bevel"])
B += lines_border("Menu_Button", "a standalone key: its edge, highlight and shadow line",
                  left=[E], right=[E], top=[E, BEVEL], bottom=[E, DARK])
B += lines_border("Menu_Button_Hover", "a hovered button: outlined in the hover colour",
                  left=["Menu_Hover_Edge"], right=["Menu_Hover_Edge"], top=["Menu_Hover_Edge", "Menu_Hover_Bevel"],
                  bottom=["Menu_Hover_Edge"])
B += lines_border("Menu_Danger_Hover", "a hovered danger key (Reset All, Close, a confirm button): outlined in red",
                  left=["Menu_Danger"], right=["Menu_Danger"], top=["Menu_Danger", "Menu_Danger_Bevel"],
                  bottom=["Menu_Danger"])
B += lines_border("Menu_Button_Down", "a button sunk in: open, or held",
                  left=[E] + SUNK_LEFT, right=[E], top=[E] + SUNK_TOP, bottom=[E])
# A border line is 1.5 px at 1080p (screen height / 720, measured with tools/compare_hover.py), so one line is about the
# mockup's 2 px frame
B += lines_border("Menu_Tile", "a radio tile's frame: one line all round (2 px at 1080p)",
                  left=[E], right=[E], top=[E], bottom=[E])
B += lines_border("Menu_Tile_Hover", "a hovered tile's frame, lit dimly",
                  left=["Menu_Tile_Hover"], right=["Menu_Tile_Hover"], top=["Menu_Tile_Hover"], bottom=[E])
B += lines_border("Menu_Tile_Selected", "the selected tile's frame, lit, with the edge below its lamp",
                  left=["Toggle_Button_Lamp_On"], right=["Toggle_Button_Lamp_On"], top=["Toggle_Button_Lamp_On"],
                  bottom=[E])
B += lines_border("Menu_Bar_Highlight", "a tile's name bar: its highlight, above the click (inside the frame's sides). "
                  "The second line, which is 1 px at 1080p (the hotbar's thin highlight)", top=["Blank", BEVEL])
B += lines_border("Menu_Bar_Shade", "a tile's name bar: its shadow line, below the click so the hover lamp covers it. The "
                  "first line is under the frame's bottom edge, so the shadow is just above it", bottom=["Blank", DARK])
B += lines_border("Menu_Swatch", "a colour control: a light outline, a highlight and soft shading at the bottom",
                  left=["Menu_Control"], right=["Menu_Control"], top=["Menu_Control", "Menu_Swatch_Shine"],
                  bottom=["Menu_Control", "Menu_Swatch_Shade", "Menu_Swatch_Shade2", "Menu_Swatch_Shade3"])
B += lines_border("Menu_Swatch_Open", "a colour control while its picker is open: lit outline, sunk in",
                  left=["Toggle_Button_Lamp_On"] + SUNK_LEFT, right=["Toggle_Button_Lamp_On"],
                  top=["Toggle_Button_Lamp_On"] + SUNK_TOP, bottom=["Toggle_Button_Lamp_On"])
B += lines_border("Menu_Swatch_Hover", "a hovered colour control, on a panel 1 unit bigger: a 1-unit outline and its own line",
                  left=["Menu_Hover_Edge"] * 3, right=["Menu_Hover_Edge"] * 3, top=["Menu_Hover_Edge"] * 3,
                  bottom=["Menu_Hover_Edge"] * 3)
B += lines_border("Menu_Swatch_Small", "a list item's swatch",
                  left=["Button_Panel_Divider"], right=["Button_Panel_Divider"], top=["Button_Panel_Divider"],
                  bottom=["Button_Panel_Divider"])
B += lines_border("Menu_Check", "an unticked checkbox's outline",
                  left=["Menu_Control"], right=["Menu_Control"], top=["Menu_Control"], bottom=["Menu_Control"])
B += lines_border("Menu_Lit", "a lit key (a confirm button): edge, bright highlight and shadow line",
                  left=[E], right=[E], top=[E, "Menu_Lit_Bevel"], bottom=[E, "Menu_Lit_Dark"])
B += lines_border("Menu_Lit_Raised", "a lit key's highlight and shadow line, inside its edge (a separate border above)",
                  top=["Blank", "Menu_Lit_Bevel"], bottom=["Blank", "Menu_Lit_Dark"])
B += lines_border("Menu_Item_Hover", "a hovered list item or glyph cell: highlight and shadow line",
                  top=["Menu_Hover_Bevel"], bottom=[DARK])
B += lines_border("Menu_Line_Top", "a line under a popover's heading", top=["Button_Panel_Divider"])
B += lines_border("Menu_Line_Bottom", "a list group heading's line, flush with the item below",
                  bottom=["Button_Panel_Divider"])
B += lines_border("Menu_Line_Left", "the line between the menu's columns", left=["Button_Panel_Divider"])
B += lines_border("Menu_Header", "the menu header: a highlight inside the menu's edge, and an edge below",
                  top=["Blank", "Menu_Header_Shine"], bottom=[E])
B += lines_border("Menu_Section_Head", "a section header's highlight", top=["Menu_Section_Shine"])
B += image_border("Menu_Section_Recess", "a section header recessed like the title bar (--recess): an edge on its left, "
                  "top and bottom, the highlight inside its top. A 9-slice like Menu_Plate_Frame",
                  "logos/jh/settings/section_recess", 6, 2)
B += image_border("Menu_Column_Line", "the line between the list and the preview column: the edge colour, a texel wide "
                  "(the mockup's border-l). A 9-slice like Menu_Plate_Frame", "logos/jh/settings/column_line", 6, 2)
B += image_border("Menu_Footer_Frame", "the footer's edge all round, like the title bar's. A 9-slice like Menu_Plate_Frame",
                  "logos/jh/settings/footer_frame", 6, 2)
B += lines_border("Menu_Panels_Shadow", "the shadow line under image tiles' own panels", top=["Menu_Grid_Section_Dark"])
for kind, title in (("Frame", "the menu's background panels"), ("Section", "an open section's panels")):
    B += lines_border(f"Menu_Grid_{kind}_H", f"a gap between {title}: dark then light, on a 2-unit panel",
                      top=[f"Menu_Grid_{kind}_Dark", f"Menu_Grid_{kind}_Light"])
    B += lines_border(f"Menu_Grid_{kind}_V", "the same, upright",
                      left=[f"Menu_Grid_{kind}_Dark", f"Menu_Grid_{kind}_Light"])
B += ["        // Images drawn as 9-slice borders (make_menu_textures.py), so their corners stay the same size on any panel"]
B += image_border("Menu_Popover_Shadow", "a popover's soft shadow, on a panel 8 bigger all round and 3 lower",
                  "logos/jh/settings/shadow_popover", 64, 12)
B += image_border("Menu_Key_Shadow", "a raised button's soft shadow, on a panel 2 bigger all round and 1 lower",
                  "logos/jh/settings/shadow_key", 32, 3)
ROUNDS = [("Section", "Edge", False), ("Section", "Control", False), ("Section", "Lamp", False), ("Popover", "Edge", False),
          ("Popover", "Lamp", False), ("Header", "Edge", False), ("Section", "Edge", True), ("Section", "Control", True),
          ("Section", "Lamp_Edge", False), ("Popover", "Lamp_Edge", False), ("Section", "None", True),
          ("Popover", "None", False)]
ARC_WORDS = {"Lamp_Edge": "its edge lamp-coloured at the top and edge-coloured at the bottom (a selected tile)",
             "None": "with no edge of its own (over a control that draws its own: a checkbox glyph, a hover outline)"}
for bg, arc, small in ROUNDS:
    name = f"Menu_Round_{bg}_{arc}" + ("_Small" if small else "")
    edge = ARC_WORDS.get(arc, f"its edge in the {arc.lower()} colour")
    B += image_border(name, f"rounds a control's corners by {1.5 if small else 2} over the {bg.lower()} background, {edge}",
                      f"logos/jh/settings/round/{name[11:].lower()}", 32, 2)

t = P.read_bytes().decode("utf-8")
nl = "\r\n" if "\r\n" in t else "\n"   # keep the file's own line endings
lines = t.split(nl)
start = next(i for i, l in enumerate(lines) if '"Menu_Tag_Solid"' in l)
end = start + 1
while lines[end].strip() != "}":
    end += 1
# drop a previous run's block
old_start = next((i for i, l in enumerate(lines) if "// HUD Settings menu (tools/menu_kit.py, B_*)" in l), None)
if old_start is not None:
    old_end = next(i for i, l in enumerate(lines) if '"TransparentWhiteBorder"' in l)
    del lines[old_start:old_end]
lines[end + 1:end + 1] = B
P.write_bytes(nl.join(lines).encode("utf-8"))
print(len(B), "lines")
