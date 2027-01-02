# HUD Settings menu: how it's built

The menu is generated from the jumphud-svelte mockup, so layout changes there can be rebuilt instead of edited by hand.

## Rebuilding

From the HUD root:

1. `node tools/export_mockup.mjs [mockup repo]` writes `tools/mockup_settings.json` from the mockup's
   `src/lib/mockups/settings.svelte.ts`, `fonts.ts` and `m0reColors.ts`. It loads them through the mockup's own Vite
   setup, so the mockup needs `npm install`. The default repo path is `D:/Files/_DEV/jumphud-svelte`.
2. `python tools/build_settings_menu.py` writes the menu, its cfg, the tile images, the font list's fonts, and its hover
   images (`materials/vgui/logos/jh/settings/hover_menu/`). Held looks are images there too (`down_*`, `menu_kit.held_image`).
3. Restart TF2 if fonts, colours, borders or textures changed. Otherwise `hud_reloadscheme` is enough.

| File                                          | What                                                                                               |
| --------------------------------------------- | -------------------------------------------------------------------------------------------------- |
| `tools/export_mockup.mjs`                     | Mockup layout to JSON                                                                              |
| `tools/mockup_settings.json`                  | The exported layout (regenerated, don't edit)                                                      |
| `tools/settings_aliases.py`                   | What each option runs: the HUD's aliases, cvars, and the aliases the menu adds (`NEW_ALIASES`)     |
| `tools/build_settings_menu.py`                | The builder: frame, header, pages, sections, Reset All, Apply Changes, checks                      |
| `tools/build_preview.py`                      | The preview (HudScene and the world previews), its textures and its Preview_* fonts                |
| `tools/menu_controls.py`, `tools/menu_kit.py` | The controls and drawing helpers, shared with the test bed (`build_settings_test.py`)              |
| `resource/ui/mainmenu_settings.res`           | The menu: MainMenuOverride's `SafeMode` panel, which HUD SETTINGS shows (`cl_mainmenu_safemode 1`) |
| `resource/ui/hudsettings/`                    | Each open section's list, with its popovers, `#base`d by `jh_m_view` only while it's open           |
| `resource/ui/mainmenu_settings_state.res`     | `#base` lines for its logged files                                                                 |
| `tools/menu_anims.py`                         | Makes the events that show a pick without a reload (`scripts/animations/hudanimations_settings_menu.txt`) |
| `tools/check_menu_anims.py`                   | Clicks through the menu without the game, and compares every click with what a reload would show   |
| `cfg/jh/menu/settings_menu.cfg`, `cfg/jh/menu/settings_menu_logs.cfg` | Its aliases, exec'd by `cfg/jh_setup.cfg`. Two files because TF2 won't exec one over 1 MB (the builder checks) |
| `tools/build_resolution_prompt.py`            | The first-run resolution prompt (`resource/ui/mainmenu_resolution_prompt.res`), uses the menu's hover textures |
| `tools/make_frame_borders.py`                 | Display > Resolution: FrameBorder's header lines per screen height (`resource/ui/custom/frameborder/`) |
| `tools/build_demo_ui.py`                      | The demo windows (`resource/demouipanel*.res`): 1 px buttons, and Display > Resolution's offsets under the header (`resource/ui/custom/demoui/`) |

Both `.res` files are `#base`d by `resource/ui/mainmenuoverride.res` **and** `scripts/hudlayout.res`.
`hud_reloadscheme` rereads hudlayout.res but not mainmenuoverride.res, and the `SafeMode` panel only picks up its
logged files from hudlayout.res (tested in-game: without it, nothing changed until a full reload).

## Adding or changing a setting

- New or changed setting in the mockup: re-export, then add or update its entry in `settings_aliases.apply_specs`. The
  builder stops with the list of settings that have no entry, and with any alias it uses that isn't defined in `cfg/`.
- A feature the HUD doesn't have yet: point its options at a `new:` alias in `NEW_ALIASES`. That logs a file nothing
  reads yet, so the menu works and the feature can be built later.
- Tile images come from the mockup's `src/lib/assets/previews/<id>-<option>.webp`.
  The shader tiles are made from `shader-none.webp` by `python tools/make_shader_previews.py`, which runs a port of
  each shader with its VMT values; add a function there for a new shader (or after changing a VMT), then commit the
  mockup, re-export and rebuild.

## How it works in TF2

- **A setting's state.** Each setting has a logged file `jh_m_<id>` (shortened to fit the 31-character alias limit,
  `short()` in the builder). It holds which option the menu shows as picked; empty means the mockup's default. Picking
  an option runs the HUD's alias, that file's alias, `jh_m_pending_on` (lights Apply Changes) and `jh_m_pop_clear`.
  Cvar rows (CvarToggleCheckButton, CvarSlider) show the real value and don't light Apply Changes.
- **The view.** `jh_m_view` holds the page and the open section, by showing one scroll panel
  (`CExScrollingEditablePanel`): each page has one with every section closed and one per open section, so a panel's
  content never moves. Everything in a panel is in one `Content` box with **no `YPos`**: a `hud_reloadscheme` (every
  click) puts each panel back where its .res says, but the scroll bar keeps its value, so content placed directly in
  the panel jumped to the top while the bar stayed scrolled (and later scrolled above the top or not far enough). A
  panel whose block has no `YPos` keeps its position (`Panel::ApplySettings`). The scroll height is the `Content`'s
  height, at least the list's (so a short section doesn't scroll, and its popovers have room below it). `restrict_width 0`, or TF2 narrows every child by the scroll bar's width, shown or not
  (`CExScrollingEditablePanel::PerformLayout`, `tf_controls.cpp`). Each panel keeps its own scroll position. The font
  list's scroll panel works the same way.
- **Split files.** A reload reads the whole menu, so only the open section is in it. The main file keeps the frame, header,
  preview column and each page's closed list. Each open section's list, with its popovers
  (`<page>_<section>.res`), is in `resource/ui/hudsettings/`, and a logged value that shows
  one (`Visible 1`) starts with `echo #base; echo ../../custom/jumphud/resource/ui/hudsettings/<file>` (`menu_kit.SPLITS`).
  Where each was, its parent keeps a hidden stub (its ControlName and `Visible 0`): TF2 keeps a panel it made once,
  with its last settings, after its block stops loading. A split file names its parents as blocks with no keys, since a
  `#base`d file's keys outrank the menu's. `jh_m_pop` and `jh_m_view` are the state file's last `#base` lines, or the
  split files' defaults would outrank the settings' logged picks. `jh_m_pop` comes first, so an open popover outranks
  its hidden default in the list's file. The logs aimed at a list that isn't open land on its stub, which ignores them.
- **Animations instead of reloads** (`tools/menu_anims.py`, checked in-game 2026-12-31: under a frame, where a reload took
  about 840 ms). A pick logs its files as usual, then runs `testhudanim JH_M_<pick>` and `jh_m_refresh` instead of
  `hud_reloadscheme`. A popover runs `JH_M_open_<setting>` and `jh_m_repaint`.
  - The events come from the same changes as the logged files, plus the defaults of what the setting's other options change.
    They set visibility, colours, positions and sizes in whole units. The build stops if two settings change the same thing.
  - They can't set text, images, fonts, pins or positions that are a fraction of the parent. `menu_anims.stack()` replaces
    such a panel with a box (`<name>_V`) holding a copy for each value, and the options change which copy shows.
  - `RELOAD_IDS` in the builder still reload: they'd need too many copies (crosshair and hitmarker style and size, input
    display size and position, speedo sizes, font shadow). So do opening a section, which loads its file, and the Resets.
  - `testhudanim` needs `sv_cheats 1`. Opening the menu runs `jh_m_probe`: only if its event runs do `jh_m_refresh` and
    `jh_m_repaint` stop reloading.
  - The HUD behind the menu gets the settings from a reload when the menu closes (`jh_m_late`, or Apply Changes).
  - TF2 sets a panel's colours from the .res when it first shows, over what an animation set while it was hidden. So colour
    events run again after 0.01 and 0.06 s, and `jh_m_tint_<section>` repeats the colours picked since the last reload after
    each click.
  - Events find panels by name, so names on the way to an animated panel have to be unique (the build stops if not). A
    renamed panel's old logs do nothing, so those settings show their default in the menu until they're picked again.
  - After a rebuild, run `python tools/check_menu_anims.py` [clicks per section] [seed].
- **Popovers** share `jh_m_pop`, so only one is open. Row popovers are inside their panel's `Content`, so they scroll
  with their row. A closed one is hidden at the top, and opening it logs its position. They open down unless that goes
  past the section's end or the menu's bottom (scrolled to the top), and up only if they fit in the section, like the
  mockup's Popover.svelte. The `Content` clips them, and logging a taller one while a popover is open doesn't work (TF2
  kept the grown scroll height after it closed), so one that would go past the `Content`'s end opens up if it fits
  above its control, or else sits at the end. While one is open, two `Catch` areas show: one covering the panel's whole
  content (under the popover) and one over the rest of the menu (under the lists), so a click anywhere else only closes
  it. Everything behind it dims (`Menu_Popover_Dim`): the list's Catch paints it, and since the lists are see-through
  the rest of the menu gets the frame's `PopoverDim` strips around the list instead of a dimmed frame Catch, and the
  screen around the menu gets SafeMode's `PopoverDim`. A header popover's own full-frame Catch dims the frame. The
  hotbar's slot lists' Catches dim the same way. Clicking the picked option, colour or glyph picks it again (see below), which closes it too.
- **Picking the current option again** runs it again, so a player can reapply their font (or anything else) after an
  update changed what it does, without picking something else first. A selected option's On layer takes the mouse,
  so it gets the option's own command (`menu_controls._repick`). The colour grid and the glyph picker have one
  `Picked` layer moved over the pick, so it runs `jh_m_c<k>_re` / `jh_m_<id>_re`, which opening the picker points at
  the current value's command: `jh_m_c<k>s_<colour>` (default first, then the word file's) and, for glyphs,
  `jh_m_<id>_r<i>` (picking writes it to the word file `jh_m_<id>_o`) both set it.
- **Selected options** are `selected_button()`: the face with the lamp drawn in, and a button holding the text with the
  inner shadow as its border. While hovered it looks like the hotbar's selected toggles: their green gradient (the lamp
  colour, clear at the top, 20% at the bottom), a brighter lamp and `Button_Hover_Text`. A CExImageButton draws its
  image over its own text, so a button with text can only have see-through images; a list item's lamp is in that image,
  so it stays above the shadow. On a tile the button covers the whole tile (its text moved down to the name bar with
  `TextInsetY`), so hovering the image or colour lights it too.
- **Colour pickers are shared**: one per kind of picker in each list (its extras, a speedo's dynamic colours, the
  Default swatch's look), 13 for 33 colour settings. Opening one runs `jh_m_<id>_b` (points the picker's commands,
  `jh_m_c<k>_<colour>`, at this setting's `jh_m_<id>_p_<colour>`), its open alias (position), the picked item for the
  default (`jh_m_c<k>s_<colour>`, logs `jh_m_psel` through `jh_m_c<k>l_<colour>`
  and sets `jh_m_c<k>_re`), then `exec jumphud/jh_m_<id>_o.txt`: picking a colour writes the
  name of the alias for its real value there, so after a restart the picker still shows it. Empty means the default.
- **Font lists** show each font in itself. A list with the mockup's `optionGroups` (Mono Font) puts a small heading
  over each group: 12 units (the mockup's 11 is 24.75 px at 1080p, and items must stay whole pixels apart). Font
  items, value labels and aliases are named by the font's key (`settings_aliases.FONT_KEYS`: `Item_plexmono`,
  `jh_m_monofont_plexmono`), not its index, so a logged pick still lights the right font after the mockup reorders
  the list. The default fonts (`settings_aliases.DEFAULT_FONTS`, IBM Plex Sans Condensed and IBM Plex Mono) run
  `jh_font_prim_default` / `jh_font_mono_default`, which empty the font files: the Plex files are the fallbacks
  `#base`d after each logged font file (clientscheme, sourcescheme, the speedo `main.vmt` files, the alignment files).
- **Notes.** A setting with the mockup's `note` gets a 48-tall row: the label, then the note in `Menu_Note` (9) under
  it, centred as one block, with the checkbox centred too (`menu_controls._labels`). Its hover image is made at that
  height (`hover_image("row", (..., 48))`). So far the builder only builds notes on toggles and Move Speedo, and
  stops on any other kind.
- **Tempus Speedo** (`button_row`, `menu_controls.menu_button`, `position_aliases`, `step_slider`). The position has no row. Move
  Speedo runs `jh_m_speedomenu`, which closes this menu and the pause menu (`gameui_hide`) and opens the in-game Speedo Position
  menu (`tools/build_slot_menus.py`). Its click has no HUD reload added, as a reload could hide the menu it opens.
  `jh_m_ty_p<n>` (vertical) and `jh_m_tx_p<n>` (horizontal) pick a position: the HUD's alias, the preview's log, then
  `jh_m_ty_s<n>`, which points the in-game menu's steps (`jh_m_ty_k0` to `k3`: -.10, -.01, +.01, +.10) at the positions they'd go
  to and tells it what to show (`jh_slm_y_<n>`). `jh_m_tspeedoyoff_o.txt` holds that alias's name, and
  `jh/menu/settings_menu.cfg` execs it at its end, so a restart keeps it without sending the server a command. The horizontal default (0.4555)
  isn't one of its values, and `c` (`sm_speedo_xoff -1`) is Center. The opacity slider (`step_slider`) is a button per
  step that logs the thumb's `XPos`. Hold Time (the mockup's `steps` control) uses it too, with `show_value` for the picked value. Settings with the mockup's `appliesNow` leave out `jh_m_pending_on`. In the preview,
  the speeds are one label (`JH_Speedo_*` in `resource/chat_english.txt`, which has the line breaks; Speedo Suffix swaps the token), centered when the position is Center and left aligned otherwise, so each Main Font's own line height spaces them, Rainbow shows white and Default shows the plugin's
  own colour (`build_tempus_speedo.DEFAULT_COLOR`). Additive Color swaps to a second label per height, in the
  `Preview_CenterAdd_*` fonts. Default, and a position that was never picked, send nothing to the server; Reset runs
  `jh_tspeedo_yp_reset`, not the 0.67 pick, which saves and sends it. The HUD's
  aliases are made by `python tools/build_tempus_speedo.py`, which also holds the background's positions.
- **Auto enable speedos on spawn** (`spawn_row`, `menu_controls.speedo_toggles`). A key's command can't depend on the other two, so
  there's an alias per set: `jh_m_ts_p_<speedos>` picks one, and `jh_m_ts_s_<speedos>` points the three keys (`jh_m_ts_kh`, `kv`,
  `ka`) at the sets they'd go to, like the position's keys (`jh_m_tspeedospawn_o.txt` keeps it after a restart). It also points
  `jh_m_ts_match` at the background Height that fits, which picking a set and ticking the checkbox run. That lights Apply Changes,
  since the Height needs a reload. In the preview, the picked speeds show in the section and in the overview (no section open),
  where the background shows too. Other sections use the `other` view, without them.
- **Spray pickers** (the mockup's `sprays` control, `menu_controls.sprays`): a 44-unit thumbnail, two rows tall, and a
  popover with a Default item (the slot's own decal, `tempusSprayDefaults`), then a column per texture, 4 a band
  (`spray_families`, `spray_layout`): its 68 x 82 tile (image and name bar), then its FB and WH versions as tiles
  with a 20-unit strip of the same image (the full image in a box the strip's height, which clips it) over their name
  bar. The strips are short so the popover (363) fits the list's Content (387) with its shadow: at 32 it was 411 and
  sat 32 above the Content's top. Two Picked layers, one per tile size, are moved over the picked tile; picking logs
  the thumbnail's `Image`. The tile names use the 8 font (`Menu_Tag`), which fits WallhackLarge on one line. The Spray
  Binds page shows each texture's thumbnail and name once, with its three binds under it, 2 textures a row, and the
  preview's grid shows only the 7 sprays with their own image. Thumbnails are hand-made VMTs in `materials/vgui/logos/jh/settings/sprays/` (`<name in lower case>.vmt`,
  `default_<n>.vmt` for a slot's own decal): UnlitGeneric copies of each spray's texture and translucency (untiled),
  since the LightmappedGeneric decals draw black in vgui. They use the textures, not the decal materials, because
  the slot materials are overridden by the pick. `spray_image` falls back to the mockup's `spray-<name>.webp`, then
  the checkerboard (`spray_placeholder`).
- **Commands** (the mockup's CommandField) are buttons in the scheme's `Default` font, which the Mono Font setting
  sets. Clicking one runs `echo <command>; showconsole`, so the player can copy it from the console. Each has a
  colour control's hover outline. The mockup's are fields to copy from, but on these menus the keyboard never reaches a
  text panel, and the copyable panels take the list's scroll wheel (the test bed's Text fields, user-tested
  2026-12-09, results in `settings_test_bed.md`). The alias check skips `+jh_` names, since those are binds the
  buttons print.
- **Spray badges** (SprayBadge.svelte): fullbright (`FB`) and wallhack (`WH`, WallhackLarge) sprays get a 15-unit
  badge in their image's top right corner, outlined like a word tag: "F" in `Menu_Badge_Icons` (JumpHUDIcons) or "@" in
  `Menu_Badge_Symbols` (m0rehud_icons), both 10 and hand-written in `fonts_scheme.res`. The popover tiles and the Spray
  Binds thumbnails have theirs built in. A picker's thumbnail has one of each, and the picked spray's log file shows its
  kind's. The Sprays page shows a legend under the preview (`SprayLegend`, moved down under the Linux note on Linux),
  shown by `jh_m_view`. Beside a command field the badge is compact (12, fonts `*_Small` at 8): Spray Binds' FB/WH
  example row, and after each FB/WH version's bind in Tempus Spray Binds.
- **Section notes** (PreviewColumn.svelte's Info, SpeedoInfo.svelte) sit under the preview, in a `Notes` box that
  reaches the footer. `jh_m_restart_on` shrinks it to end above the restart notice. Its `Inner` box leaves room for
  the Linux note with a static `[$LINUX]` key, since a logged value can't carry one. Each note set (the three Jump sections, and the
  Soldier, Demoman, Bars and Tempus speedo sections) is its own scroll panel, shown by `jh_m_view`. Mirror World's note is
  inside `Notes_shaders`, which `jh_m_view` shows, and the shader's log shows the note itself (`TILE_EXTRAS`), so it
  needs both. The headings and values use `Menu_Info_Heading` / `Menu_Info_Value`, written by hand in `fonts_scheme.res`.
- **Depth** (themes.css, mockup 4f39c73 and a2c55bf): section headings are recessed (`Menu_Section_Recess`: an edge on
  the left, top and bottom, the shine inside the top), which replaces the line between sections. Soft shadows are
  scaled strips (`shadow_sink`, `shadow_sink_left`, from `make_menu_textures.soft_edges`): under an open section's
  heading and along its left, over its rows (`Sink`, `SinkLeft`), under the last section (`Drop`), and along the left of each column's grid. The list
  has its own 36-unit grid from the right, and the preview column has one under the preview. The footer has an
  edge all round (`Menu_Footer_Frame`). The heading and footer frames are 9-slices like the title bar's (16 px, 6 px corners drawn 2 units), since border lines are 2 px. The shadow strips' alpha is `1 - (1 - a) ** 2.2` of the mockup's, as TF2 blends in linear light.
- **The window** is an Inset Well, like the pause menu window (`build_menu_window.py`, whose rim, well and plate
  textures it uses): the header sits on a 3-unit rim, and the lists and preview column are in the well under it, with
  the grid. So the list is 298 wide, not 304.
- **Group intro and info.** A group's `intro` is a wrapped label above its settings. Its `info` (`sprayBinds`,
  `sprayMenuBind`, `tempusSprayBinds`) is a block after them (`INFO` in the builder). A section can have only info (Spray Binds).
- **Rows shown only for one value** (the mockup's `shownWhen`, `hide_row`): every other value of the setting they
  follow logs the row's `Visible 0` and moves everything under it up by its height (the rest of the body, the
  section's, body's and grid's heights, the sections after it and the Content's `Drop`). The Content's
  own height never changes: TF2 sets the scroll range before a reload applies a new height, so the list couldn't scroll
  to its end after the row showed. While it's hidden, the list scrolls that much past its end. A colour row under it
  gets a hidden copy of its click (`Click_S`) whose command opens its picker that much higher (`jh_m_opens_<id>`), and
  the log swaps the two, since a logged value can't hold a command. One per section, and only colour
  popovers under it so far: the builder stops otherwise. A row that's hidden by default (Tempus Speedo's Speedos) works the other way
  round: the file has the hidden layout, and the toggle's log the full one. Speedo Bars' Precise follows Class (Demoman).
- **Speedo swatches** show their owner's dynamic colours: each dynamic colour's file also recolours those stripes.
- **Reset All** runs `jh_customization_reset`, then every setting's default command (except the mockup's `noReset`: TF2's own cvars and crosshair, which are the player's config), then clears every
  `jh_m_*` file and runs `jh_reloadkeymaterials`, so the speedos (real and preview) drop the old colours and font. A
  section's Reset runs its HUD preset, its settings' defaults, and clears their files; it also runs `jh_m_speedo_reload`
  when one of them changes the speedos. Both reloads need `sv_cheats 1`.
- **Apply Changes** runs `jh_reloadkeymaterials`, clears `jh_m_pending` and closes the menu. Startup clears `jh_m_view` (HUD page, no section open), `jh_m_pending`, `jh_m_restart` and `jh_m_pop`.
- **Restart notice.** A setting tagged Restart (or in a Restart group or section, `RESTART_IDS`) also runs
  `jh_m_restart_on`, and so do Reset All and a section Reset that includes one. That shows "Restart game to apply all
  changes" above Apply Changes, with the Restart tag's arrow ("R" in JH Menu Glyphs, `Menu_Restart`) to explain it.
  Apply Changes doesn't clear it; only startup does (`jh_setup.cfg`). Like `jh_m_pending`, changing a setting back still
  counts.

## The preview

`tools/build_preview.py` builds the mockup's preview (Preview.svelte, HudScene.svelte) into the `Preview` box.

- **One scene, zoomed.** The HUD pages show a `Screen` box that stands for a 640 x 480 screen. Every part is placed in
  fractions of its parent (`p` positions and sizes), so a section's zoom (Preview.svelte's `views`) only moves and
  resizes the Screen. `jh_m_view` does that, and shows what only some sections show (Team Status, the damage
  indicator, the bars, the class's speedos). World and Sprays show the `World` box instead.
- **Casual.** Its section shows the HUD in Casual Mode (CasualHud.svelte, `_casual`): `jump_only` hides the jump parts, and
  sample damage and healing numbers follow Size, Edge and the colors. They always show, as the menu can't read their cvars.
- **Fonts.** Text can't scale, so `jh_m_view` also sets each label's font: `Preview_Main_<tall>` and `Preview_Mono_<tall>`
  are in a marked block at the end of every `font_prim_*.res` and `font_mono_cs_*.res` (copies of that file's
  `Ingame_Large` and `Default`), so the preview's text follows Main Font and Mono Font after a restart, like the HUD.
  `Preview_Chat_*` (Verdana) and `Preview_Glyph_*` (the crosshair font) are in `fonts_scheme.res`, and the crosshair
  edge files give the Glyph fonts the picked edge. `Preview_Damage<edge>_*` copy each file's `DamageFont` once per edge. The builder rewrites the blocks every build.
- **Settings.** Each setting's state is a function of its value (`on(sid, fn)`): the default's goes in the file, and
  every other option's log (`jh_m_<id>`) also gets what differs from it. A section and a setting never set the same
  key: where both decide whether something shows, they're nested boxes. The "nothing selected" notes (No Soldier
  speedos, both bars off, the HUD crosshair off) are a box per setting, nested, so the note shows only when all agree.
- **Speedos and bars** use the old menu's proxy materials (`materials/vgui/logos/jh/custom/speedos/`, `barspeedos/`):
  the h, v and a digits share `speedos/math.vmt` and each `main.vmt` sets the speeds that differ (heighto has its own maths);
  sample speeds cycled through the colour ranges. They `#base` the same files as the HUD's own speedo materials
  (static and dynamic colours, rounding, heighto mode and units, transparency, Rainbow, whose random walk is copied
  from the real maths), plus each speedo's `jh_rainbow_<k>.txt` (per-speedo Rainbow, which the HUD's own speedo materials read too).
  The HUD pages show still copies (`d_l_still`: `$debugSpeed` set to the 4th sample, like the clock's `$debugTime`,
  applied to `$frame` before the colour and rounding maths; the heighto's `$debugVSpeed` is used in Velocity units); only the Soldier, Demoman and Bars
  sections show the cycling ones. Shadows are their own materials (`s_l`, `s_r`, `#base`ing the font blur files), so
  Font Shadow's Blur shows. Picking a colour, Main Font or Font Shadow runs `jh_m_speedo_reload`
  (`mat_reloadmaterial` on both folders), which needs `sv_cheats 1`; without it they change at Apply Changes.
- **Speedo bars** are built from the HUD's own files (`_bars`): `speedo_b/speedo_bars_base.res` and the files the bar
  settings `#base` over it, merged in `speedo_bars.res`'s order for every combination of Horizontal, Vertical,
  Compact, Borders, Class and Markers. Each image and painted panel goes where the game puts it in the 180 x 180
  `barspeedos` box (at the game's 275, 116 on the 640 x 480 screen), as a `CTFImagePanel` with the same material: the
  overlays, and the markers, which read the Precise range file themselves (`jh_m_speedo_reload` reloads
  `speedo/bar/sweetspot_h`, so Precise moves them with `sv_cheats 1`, otherwise at Apply Changes). Only the fills
  differ: theirs read the player's speed, so the preview's copies (`logos/jh/custom/barspeedos/*_preview`, Soldier's
  `*_sol_preview`) cycle through sample speeds, with the real scales (1 / 3500, Compact's and Soldier's 1 / 4400). A
  CTFImagePanel stretches its image to the panel (it's a ScalableImagePanel), which is how the 2048 x 4 bar textures
  and their texture transforms fit. Each part's states are covered by boxes of single-setting conditions
  (`If_<setting>_<values>`, no overlaps, so see-through parts don't draw twice), shared as a tree inside each
  container's layer; the layers keep the game's draw order. About 130 panels. A change to `speedo_b/` only needs a
  rebuild. The Bars notes have a box per Class, swapped by the Class's log.
- **The input display** is read from the real `resource/ui/skeys_base.res` at build time (`_skeys_keys`): the keys'
  positions, sizes, rounded corners, arrow images and labels, so it changes with the HUD's own layout.
- **Spraypaint strokes** are a circle texture at each end and a fill between, all sized from the stroke's height:
  a rounded background has a fixed corner radius, which broke the ends of the Small and Large strokes.
- **The Crosshair section** shows two crosshairs, 22 units above and below the centre: the static crosshair on top,
  and below it one with the flash and hitmarker blinking every 0.6 s (`scripts/animations/hudanimations_settings.txt`).
  With Flash and Hitmarker both off the lower one hides and the static one moves to the centre. A box shows by one
  setting, so "flash or hit on" is two branches (`If_flashOn`, `If_flashOff > If_hitOn`), each with its own copy of
  the static and resting crosshairs; the flash and hitmarker stay single panels, since the animation finds them by name. The section points `jh_m_anim` at `jh_m_anim_on`, which every
  reload runs (the reload resets the alphas); other sections stop it. `testhudanim` needs `sv_cheats 1`: from the main
  menu's HUD Settings button the menu runs it between two `toggle sv_cheats` (restoring whatever it was); in-game it
  doesn't touch `sv_cheats`, so without server cheats the hit side stays fully shown.
- **Textures** are in `materials/vgui/logos/jh/settings/preview/`, from the mockup's background and previews. Photos are
  only converted again when their source is newer. Shaders and texture rows are uncompressed (DXT1 was too blurry at
  the preview's size).

## Textures

`tools/vtf.py` picks the format: DXT1 for the tiles' previews (photos look the same), BGR888 for other opaque textures
and BGRA8888 with alpha. DXT1 was checked on every menu texture: the dark gradients banded and shifted hue, and the
rounded-corner masks went blocky, so they stay uncompressed. Pixel-grid textures that don't change in one direction are
4 texels that way.

## Panel counts and click time

Measured at 1440p on 2026-12-11 with `tools/time_menu_reload.py 12` (median, command plus the next frame): one file of
4.4 MB took about 1030 ms a click (switch tab, open section, open popover alike). Split (a 115 KB main file and 50
files in `hudsettings/`), about 605 ms, the same as a reload with the menu closed (610 ms): the rest is the HUD.


`python tools/count_panels.py` lists the panels each row and popover type makes, to find what's worth merging.

Every click runs `hud_reloadscheme`, which rereads and reapplies the whole HUD, this menu included. `python
tools/time_menu_reload.py` times a click over RCON with the menu open (switching tabs, so the HUD doesn't change).
Measured at 1080p on 2026-12-06: about 1.15 s a click; 0.6 s with an empty menu file, so about half is the rest of the
HUD. `menu_kit._write_panel` writes the .res compactly (tab indents, no padding between keys and values) and leaves out
keys at TF2's default (`DEFAULT_KEYS`) and `FieldName`, which TF2 doesn't read: 11.9 MB down to 3.9 MB, and a click
down to about 0.96 s.

## Known limits

- The menu shows the mockup's defaults until a setting is picked in it. It can't read the HUD's current files, so a
  player who changed settings in the old menu sees defaults here until they pick again.
- Opening a section shows its panel where it was last scrolled (the top, the first time). TF2 can't set a panel's
  scroll position.
- The preview can't read cvars: TF2's crosshair is always the default (its section shows the whole HUD), viewmodels always
  show right-handed, and Draw
  World settings have no preview. Projectiles and Visibility have none either, as in the mockup (68a0a2f).
- A rebuild that renames or moves preview panels leaves earlier picks pointing at the old names. Run
  `python tools/refresh_menu_logs.py` (then `hud_reloadscheme`): it finds each jh_m_ log's pick by its control state
  and rewrites it with the current aliases. The running game also keeps the old aliases until `exec jh/menu/settings_menu.cfg; exec jh/menu/settings_menu_logs.cfg` (or a
  restart): picks made before that write the old layout. Over RCON the menu's aliases can't log (echo goes to the RCON client).
- Preview layers are siblings or sit in f0 groups: a p size inside another p-sized box came out smaller or misplaced
  in-game (input keys and their labels, charge markers, bar lines).
- The input display's key labels keep Medium's font size at every Input Size.
