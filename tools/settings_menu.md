# HUD Settings menu: how it's built

The menu is generated from the jumphud-svelte mockup, so layout changes there can be rebuilt instead of edited by hand.

## Rebuilding

From the HUD root:

1. `node tools/export_mockup.mjs [mockup repo]` writes `tools/mockup_settings.json` from the mockup's
   `src/lib/mockups/settings.svelte.ts`, `fonts.ts` and `m0reColors.ts`. It loads them through the mockup's own Vite
   setup, so the mockup needs `npm install`. The default repo path is `D:/Files/_DEV/jumphud-svelte`.
2. `python tools/build_settings_menu.py` writes the menu, its cfg, the tile images, the font list's fonts, and its hover
   images (`materials/vgui/logos/jh/settings/hover_menu/`).
3. Restart TF2 if fonts, colours, borders or textures changed. Otherwise `hud_reloadscheme` is enough.

| File | What |
| --- | --- |
| `tools/export_mockup.mjs` | Mockup layout to JSON |
| `tools/mockup_settings.json` | The exported layout (regenerated, don't edit) |
| `tools/settings_aliases.py` | What each option runs: the HUD's aliases, cvars, and the aliases the menu adds (`NEW_ALIASES`) |
| `tools/build_settings_menu.py` | The builder: frame, header, pages, sections, Reset All, Apply Changes, checks |
| `tools/menu_controls.py`, `tools/menu_kit.py` | The controls and drawing helpers, shared with the test bed (`build_settings_test.py`) |
| `resource/ui/mainmenu_settings.res` | The menu: MainMenuOverride's `SafeMode` panel, which HUD SETTINGS shows (`cl_mainmenu_safemode 1`) |
| `resource/ui/mainmenu_settings_state.res` | `#base` lines for its logged files |
| `cfg/jh_settings_menu.cfg` | Its aliases, exec'd by `cfg/jh_setup.cfg` |

Both `.res` files are `#base`d by `resource/ui/mainmenuoverride.res` **and** `scripts/hudlayout.res`.
`hud_reloadscheme` rereads hudlayout.res but not mainmenuoverride.res, and the `SafeMode` panel only picks up its
logged files from hudlayout.res (tested in-game: without it, nothing changed until a full reload).

## Adding or changing a setting

- New or changed setting in the mockup: re-export, then add or update its entry in `settings_aliases.apply_specs`. The
  builder stops with the list of settings that have no entry, and with any alias it uses that isn't defined in `cfg/`.
- A feature the HUD doesn't have yet: point its options at a `new:` alias in `NEW_ALIASES`. That logs a file nothing
  reads yet, so the menu works and the feature can be built later.
- Tile images come from the mockup's `src/lib/assets/previews/<id>-<option>.webp`.

## How it works in TF2

- **A setting's state.** Each setting has a logged file `jh_m_<id>` (shortened to fit the 31-character alias limit,
  `short()` in the builder). It holds which option the menu shows as picked; empty means the mockup's default. Picking
  an option runs the HUD's alias, that file's alias, `jh_m_pending_on` (lights Apply Changes) and `jh_m_pop_clear`.
  Cvar rows (CvarToggleCheckButton, CvarSlider) show the real value and don't light Apply Changes.
- **The view.** `jh_m_view` holds the page and the open section. A page is a `CExScrollingEditablePanel`. Hidden
  children count towards its scroll height (tested in-game), so a closed section is only its 28-unit header, and an open
  one logs its height and moves the sections below it.
- **Popovers** share `jh_m_pop`, so only one is open. Row popovers are inside the page, so they scroll with their row. A
  closed one sits at the page's top with no height, and opening it logs its position. They open down unless that goes
  past the section's end or the menu's bottom (scrolled to the top), and up only if they fit in the section, like the
  mockup's Popover.svelte. Clicking anything in the menu or the dimmed screen closes one. Clicking empty list space
  doesn't.
- **Speedo swatches** show their owner's dynamic colours: each dynamic colour's file also recolours those stripes.
- **Reset All** runs `jh_customization_reset`, then every setting's default command (cvars included), then clears every
  `jh_m_*` file. A section's Reset runs its HUD preset, its settings' defaults, and clears their files.
- **Apply Changes** runs `jh_reloadkeymaterials` and clears `jh_m_pending`. Startup clears `jh_m_pending` and `jh_m_pop`.

## Known limits

- The menu shows the mockup's defaults until a setting is picked in it. It can't read the HUD's current files, so a
  player who changed settings in the old menu sees defaults here until they pick again.
- The page reserves the scroll bar's 4 units on the right even when it doesn't scroll, so section headers stop 4 units
  short of the preview column.
- The preview column is a placeholder (the live HUD preview is a later step).
