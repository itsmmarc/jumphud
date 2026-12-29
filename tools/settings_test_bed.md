# HUD Settings control test bed: how it's made

The test bed is one of each HUD Settings control, built in the mockup's Dev Keys style, so the controls can be tried in TF2 before the real menu is built.

- **Mockup:** D:\Files\_DEV\jumphud-svelte. A matching page is at `/testbed` (`src/routes/testbed/+page.svelte`), for side-by-side comparison.
- **What it touches:** only test log files, except the two cvar rows, which change real cvars.
- **The real menu:** it will use the same Python kit. It replaces the old SafeMode `#customization_menu` tree in MainMenuOverride. The plan and decisions are in memory (hud-settings-menu-plan), and every setting's alias and log file is in [settings_map.md](settings_map.md).

## Building and running

Run these from the HUD root, without `python -I`, because the tools import each other:

```
python tools/make_menu_textures.py   # gradients, shadows, corner masks, glow, rainbow -> materials/vgui/logos/jh/settings/
python tools/make_menu_borders.py    # the menu's borders in resource/scheme/borders_scheme.res (restart TF2)
python tools/make_menu_font.py       # resource/scheme/fonts/jh_menu_glyphs.ttf (TF2 must be closed: it locks the file)
python tools/build_settings_test.py  # the .res files, the cfg, and the hover textures
```

`build_settings_test.py` writes:

| File | Contents |
| --- | --- |
| `resource/ui/mainmenu_settings_test.res` | every panel, with its defaults |
| `resource/ui/mainmenu_settings_test_state.res` | `#base` lines for its log files |
| `cfg/jh/dev/settings_test.cfg` | the aliases |
| `materials/vgui/logos/jh/settings/hover/*.vtf` | the hover images, one per size used |

How it's loaded and opened:

- **Loading:** `resource/ui/mainmenuoverride.res` and `scripts/hudlayout.res` `#base` the state file and then the panels file, before `mainmenu_hotbar.res`. Both lines are marked temporary.
- **Opening:** in the console, `exec jh/dev/settings_test.cfg; jh_settest_show`. The user has `jh_settest_show // TEMP` in `cfg/jh_setup.cfg`. `jh_settest_reset` clears every test log.
- **Reloading:** `.res` and VTF changes apply with `hud_reloadscheme`. Font, scheme and `font_paths.res` changes need a game restart. Claude can restart it: `quit` over RCON, then `tf_win64_claude.lnk` in the TF2 folder.
- **Previewing:** `hud_preview.py --no-reload --defer-frames 60 --run "<aliases>; hud_reloadscheme" --wait 2 --rect c-292 c-216 584 432 --pad 0 --scale 0.888889` captures the test bed at 2 px a unit (1920 x 1080), the same scale as the mockup's `/testbed` in a 1900 x 1091 browser window.

- **Comparing with the mockup:** `python tools/compare_hover.py [--state hover|rest] [--section keys|pickers] [--zoom X Y W H]` captures the test bed in TF2 and the mockup's `/testbed` (Playwright, which starts `vite dev` on port 5199), both at 2 px a unit, and writes TF2 | mockup | difference sheets to `%TEMP%/jh_compare_hover/`. For hover it rebuilds with `JH_FORCE_HOVER=1` (menu_kit's `click()` draws its hover image and border at rest) and rewrites the mockup's `:hover` selectors to match everything, so every hover style shows at once, then rebuilds normally. It runs `jh_settest_reset`, and sets the two cvar rows' cvars to the mockup's defaults for the capture and puts them back. Forced hover shows how hover looks, not whether the mouse reaches it.

Before regenerating, diff the generated `.res` against git, because the user may have tuned values by hand. Move any such values into the Python constants first.

## Files in tools/

- **`vtf.py`**: writes uncompressed VTF 7.2 (BGRA8888, one mip, clamped) and its UnlitGeneric VMT.
  - `texture(name, w, h, pixels, comment, folder=...)`.
  - It asserts that the pixels match w×h. A wrong header size draws a garbled image with no error.
- **`make_menu_textures.py`**: the textures that don't depend on a control's size:
  - vertical gradients scaled by ImagePanels (key, key_down, lit, section, header, section_hover)
  - `row_hover`, `frame_shade` (the menu background darkening towards the bottom), `check_glow`
  - `lamp_on` (4×12 with the top 2 rows clear, so a 3-unit panel shows a 2.5-unit lamp, 1.5 of it above the key's bottom edge: `LAMP_HIDDEN` in menu_kit)
  - `disabled`, `rainbow`
  - `shadow_popover`, `shadow_key`: blurred boxes drawn as 9-slice borders
  - `round/*`: rounded-corner masks (the corners outside a 2-unit radius in the background colour, plus the curved edge), one per background and edge colour
- **`make_menu_borders.py`**: writes the `Menu_*` borders (menu_kit's `B_*`) into `borders_scheme.res`, replacing its earlier block.
- **`make_menu_font.py`**: the "JH Menu Glyphs" font, registered as `"110"` in `resource/scheme/font_paths.res`.
  - The mockup's thin glyphs sit on Marlett's letters: `a` ✓, `r` ✕, `6` ▼, `4` ▶.
  - Scheme fonts: Menu_Check, Menu_Arrow, Menu_Close.
  - Windows needs three things from this font, and silently falls back or garbles it without them:
    - `ulCodePageRange1` bit 0 (Latin 1), because TF2 requests the ANSI character set
    - full and PostScript names
    - each glyph's `hmtx` lsb equal to its xMin; otherwise GDI's bitmap pitch is wrong and glyphs come out as diagonal stripes
- **`menu_kit.py`**: the core.
  - Constants: ROW 24, TILE 72, CHECK 14, ITEM 20, COLOR_TILE_W 44, DROPDOWN_W 140, and others.
  - Scheme colour and border names (C_*, B_*).
  - The `Panel` class, which asserts unique sibling names and no child named like an ancestor. A panel named like an ancestor takes that ancestor's settings.
  - Primitives `fill`, `box`, `image`, `bordered`, `label`, `rounded`, `key_shadow`, `grid_lines`. `vgui_text` escapes `&` as `&&`, and `label` wraps text with an `&`, because TF2 otherwise cuts it off (`TextImage::GetTextSize` skips both `&`s, the ellipsis check counts one).
  - `vgui_color(rgb)`: the scheme value that shows as `rgb` (see "Colours" below).
  - `click`, `key`, `list_item`, `lamp_bar`, `hover_image` and `write_hover_textures`.
  - `LogFile` and the writers: `write_res` (CRLF, root MainMenuOverride, `ActionSignalLevel "AUTO"` resolved by depth), `write_cfg`, `write_state`.
- **`menu_controls.py`**: the row builders, matching the mockup's SettingRow controls: `toggle`, `cvar_toggle`, `segments`, `grid`, `tiles`, `slider`, `color` (with its picker popover), `dropdown`, `glyphs`, `tags_row`, `linux_stripe`, `reset_button`.
  - Each builder takes `(menu, name, text, w, y, ...)` and returns `(row_panel, height)`.
  - `Menu(frame, popup, prefix)` gives alias names (`menu.alias(...)`) and popovers. A popover has a full-screen Catch click with `pressed=False`, so it doesn't flash.
- **`build_settings_test.py`**:
  - The frame: 584×432 at `c-292 c-216`, z 100, hidden until `jh_settest_show`.
  - A header with a danger Close key.
  - Two accordion columns, "Keys" and "Pickers". Their state is in log `jh_settest_sec`: an empty file means Keys is open.
  - It asserts that the rows fit, warns about popover overflow, and calls `write_hover_textures()`.
- **Checks without the game:**
  - `preview_res.py <res> <png> --show SettingsTest --scale 2` renders the panels roughly.
  - `simulate_logs.py <cfg> <res> <merged.res> <alias>...` plays aliases and merges their logs, for example `jh_settest_sec_pickers` to open Pickers.
- **Other tools:** `alias_families.py` lists the existing `cfg/jh/settings` alias families. `settings_map.md` maps every setting to its alias and log file.

## Text fields

The **Text fields** key in the header (or `jh_settest_sec_text`) opens a view over both columns: ten TextEntry, RichText and label variants in a `CExScrollingEditablePanel`, like the menu's lists (`TEXT_ROWS` in `build_settings_test.py`). Each row says what to try: selecting, Ctrl+C, right-click > Copy, typing and pasting into row 1, and whether the scroll wheel over the field still scrolls the list. Clicking its section header goes back to Keys. It's there to settle whether the HUD Settings menu's commands can be copied (the Sprays page). Try it on the main menu and on the pause menu in a server. Their input may differ.

Results (user-tested 2026-12-09, the same on the main menu and the pause menu in a server):

1. TextEntry, editable: typing doesn't work, but right-click > Paste does.
2. TextEntry, read-only: its right-click menu has only Copy. It's empty, since a TextEntry ignores `text` (`TextEntry::ApplySettings`).
3. CExRichText: can't drag to select, and has no right-click menu.
4. Plain RichText: copying works by selecting the whole field, then right-click > Copy. Ctrl+C doesn't work.
5. CExRichText, double-click: no mouse or keyboard input works.
6. CExRichText with a scroll bar: the wheel scrolls its text, not the list.
7. CExRichText, mouse off: shown, and the list scrolls over it.
8. CExRichText, disabled: stops the list scrolling, and can't be selected or copied.
9. TextEntry, read-only, disabled: shown (empty), not selectable, and the list scrolls over it.

The keyboard never reaches these panels on either menu. The HUD Settings menu's commands use a button instead, which prints the command to the console and opens it (`build_settings_menu.command_field`).

## How a control works

**State is logged `#base` files.** A click runs `engine <alias>; jh_reload_keepmenu`. The alias:

1. empties `cfg/jumphud/<log>.txt` with `sixense_clear_bindings; sixense_write_bindings`
2. starts logging with `con_logfile`
3. echoes a KeyValues override
4. stops with `console_unlog`

`hud_reloadscheme` then merges the file over the panel defaults. An empty file means the default, so the default option's alias only clears the file.

`LogFile.value(alias, changes)` does all of this, and these rules apply to the echoes:

- one word per echo, with braces attached
- a value followed by another key needs its own echo
- an alias over about 500 characters is split into chained `_cN` aliases
- alias names are at most 31 characters

**Layer order.** CExImageButton draws its hover image over its own text, so every control is built as stacked layers:

| z | Layer |
| --- | --- |
| 1–3 | face (gradient image), swatch or image |
| 10 | `Click`, with no text. It's an image button whose hover SubImage is a generated `hover_image` with the lamp drawn in. Its `border_default`, `border_armed` and `border_selected` draw the highlight lines and hover outlines: vgui paints a panel's border after its children, so they go over the hover image. A click with no image is a plain CExButton. |
| 11 | label, with mouse input off |
| 12 | `On` layer, shown when selected: sunk face (`key_down` plus the `Button_Press` border), lamp, and the text in the selected colour. It takes the mouse, so a selected control doesn't light up on hover. An `Open` layer sinks a control while its popover is open; its value labels are at 13, so they stay visible. |
| 13–14 | a key's edges (`Edge`, its own border) and the rounded-corner mask (`Round`) |

On tiles, the lamp goes above the sunken border, or the border's left lines darken the lamp's end.

**Thin lines are borders.** Edges, the gaps between keys, tile frames, outlines, highlights and the background's panel gaps are line borders (`Menu_*` in `borders_scheme.res`), a pixel per line, like the mockup's 1 px and 2 px lines. A 1-unit panel would be 2.25 pixels at 1080p. Keys in a strip share edges: each key draws its left and top edges, and the last column and row also draw their right and bottom ones (`Menu_Edge_LT`, `_LTR`, `_LTB`, `Toggle_Button_Edge`).

**Colours.** TF2 draws a flat colour (a fill, a border line, text) as if it were gamma 2.2 and shows it with the sRGB curve, so dark colours come out darker: 31 shows as 25, 40 as 35. Textures are exact. The opaque Dev Keys colours in `colors_scheme.res` are raised to make up for it, with the colour that shows in each comment (worked out with `vgui_color`). This also changes the hotbar, which uses the same colours.

**Hover images** (`hover_image(kind, size)`) are generated per size, because the lamp has to stay a fixed number of units thick:

- `key` and `danger`: 4×64, with a 1.5-unit bottom lamp (dim green, red)
- `button`: a 1-unit lamp in the hover-edge green, for standalone buttons (the mockup's `.menu-button`)
- `glyph`: a 2-unit lamp, for crosshair cells
- `list`: 512×16, with a 2-unit left lamp
- `bar`: (w, h, bar_y, bar_h). See-through but for a tile's name bar, which gets the hover face and lamp. The tile's dim frame is its click's `border_armed`.

The colour swatch has no hover image: its click is 1 unit bigger all round, and its `border_armed` draws the outline outside it.

Colours are opaque and worked out over the known background, because TF2 blends translucency in linear light, which makes see-through tints much stronger than in the mockup.

**Radio groups:** each option's alias logs its own `On` layer as visible and the default's as hidden.

**Colour picker:** a single `Selected` layer is pinned to the chosen tile (`Pin_To_Sibling`). Picking a colour logs only the pin target and the name text.

**Selected tile frame:** `Menu_Tile_Selected`, one lit line on the top and sides and the edge below the lamp, with `Menu_Round_*_Lamp_Edge` corners (lit at the top, edge-coloured at the bottom). The name bar's highlight (`Menu_Bar_Highlight`) is inside the frame's sides, above the click; its shadow (`Menu_Bar_Shade`) is below the click, so the hover lamp covers it.

**Slider:** the CCvarSlider draws its track 8 units from its top and its range labels 12 units below that, regardless of its height. So its row is ROW+10 tall and the slider sits 2 units down.

**Checkboxes:** both kinds are drawn from JH Menu Glyphs (`make_menu_font.py`): box `b`, ring `c`, top shadow `i`, the lit face's gradient bands `j` to `m`, the tick `a`, and glow rings `e` to `h` (font `Menu_Check_Glow`, 22 tall). Glyphs give rounded corners and thin lines, which border lines can't, and every layer lines up because they're all text in the same cell. A logged checkbox shows them as labels in `Check_Off` and `Check_On`; a cvar checkbox draws each as a CvarToggleCheckButton's text, coloured in one state and `Blank` in the other.
- A CvarToggleCheckButton's text starts after its own check box: the letter `g` in the scheme's `Marlett`, then 6 px (`CHECK_INSET`), always west-aligned (`CheckButton::ApplySchemeSettings` overrides `TextAlignment`). With Marlett that's 64 px at 1080p and 83 at 1440p, no whole number of units, so the old fixed shift clipped the box's left edge at 1440p. Now each layer has `smallcheckimage 1`, which uses `MarlettSmall` instead (fonts_scheme.res makes it JH Menu Glyphs at 14, whose `g`, `e`, `f` and `b` are empty 1 em cells), and `textinsetx -6` (pixels, without `use_proportional_insets`) to cancel the inset. The text then starts exactly 14 units in, so the button sits at `XPos -14` in its cell at any resolution, and its own box draws nothing (checked at 1080p and 1440p).
- Tried and didn't work: `TextAlignment east` (overridden), `XPos rN` with `ProportionalToParent` on the button (landed about 23 px left of where it should at 1440p), `range` on `MarlettSmall` (TF2 still drew the `g`).
- All checkbox layers are below the row's click, whose `row_*` hover image draws the hover ring over them.

**Border lines are 2 px at 1080p**, spaced 1.5 px apart (screen height / 720), so each line overlaps the one before by a pixel and covers it: one line shows 2 px, two show 3, and a lone second line under a `Blank` one is still 2 px. A 1 px highlight needs its first pixel covered: keys and standalone buttons draw the highlight (`Menu_Raised`, `Menu_Lit_Raised`) on a panel below their edge (`raised_edge`); a tile's bar highlight is in a box that clips its first pixel (`BevelClip`); a hovered button's highlight is drawn into its hover texture, which `ring_texture` lays out on the 1080p pixel grid. **Snapping:** a strip's last key is sized with an `f` value (`key(wide=, tall=)`) so it ends exactly where the strip's rounded mask does, and a selected key's lamp sits flush with the key's bottom (`rs1`). `f`, `rs` and `c` values need `ProportionalToParent`, which `Panel` adds. **Lists** (dropdowns, a colour picker's extras, the hotbar's slot lists) are like the mockup's save/tele lists: items on the menu's dark background with a 1 px popover-coloured divider between them (`list_dividers`, the `divider` texture in a 1-unit panel above the items). Items must sit a whole number of pixels apart at 1080p for that (`ITEM` 20 = 45 px, the hotbar's 16 = 36 px). A hovered item's highlight, shadow line and lamp are in its hover image (`list_texture`, on the pixel grid), with the highlight a row lower on items under a divider. **Lamps** are all `LAMP` (2 units, 4 px at 1080p), like the hotbar's. A lamp along a bottom edge is drawn taller, since the edge covers about 2 px: `LAMP_HIDDEN` (0.8) in hover textures, `LAMP_ON_HIDDEN` (0.35) in the selected lamp image `lamp_on`. Both were calibrated by measuring 1080p screenshots to 4 px. A grid key with no bottom edge uses `key_open` and a plain 2-unit fill. List items sit inside the popover's edge, like the hotbar's.

**Hover outlines and frames** (standalone keys: `ring_*` textures; tiles: `bar_*`) are drawn into the hover image with rounded corners. The control's own edge and corner mask are below the click, so they don't cut the hover's corners.

**Forced hover** (`JH_FORCE_HOVER=1`, used by `compare_hover.py`) needs a full reload (`toggle mat_aaquality`) to show: `hud_reloadscheme` doesn't reapply a plain CExButton's `border_default`.

## Status

Confirmed in TF2 after the user's tests:

- hover and lamps on keys, list items, tiles, colour tiles and the swatch
- dropdowns matching the hotbar's lists
- no flash when clicking away from a popover
- the slider and its labels

Matched to the mockup on 2026-12-06 by comparing captures side by side: thin borders, compensated colours, background panels, rounded corners, shadows, popover list items, open controls, the Reset dialog, colour tiles, bigger arrows and close cross, and the `&` fix.

Still to confirm with the mouse: the hover outlines on buttons, tiles and the swatch, and the red hover on Close, Reset and the confirm button. Known gaps: the cvar checkbox's outline stays light when ticked (a border can't follow a cvar), a toggle row's hover doesn't light its checkbox's outline, a section header's arrow doesn't change colour on hover, and text on a red hover stays dark.

Next in the plan:

- **Step 3, the frame:** header, tabs, Close, Reset All, preview shell, Apply and the pending file, and the Linux note.
- **Step 4:** the accordion and scrolling.
- **Step 5:** the pages: Speedos, Crosshair, HUD, World.
- **Step 6:** the live preview.
- **Step 7, the cutover:** point HUD SETTINGS at the new menu, delete `#customization_menu`, and update the guides.

Reset All has to fix `jh_ammo_reset`, which calls the missing `jh_ammo_enable`.
