# JumpHUD Customization Guide

This guide lists the customization options in JumpHUD and where to find them.

For binds and config files, see the [config guide](CONFIG_GUIDE.md). For options that don't work from the menu on Linux, see the [Linux customization guide](LINUX_CUSTOMIZATION_GUIDE.md).

## Contents

- [Getting started](#getting-started)
- [Colors](#colors)
- [Soldier Speedos](#soldier-speedos)
- [Demo Speedos](#demo-speedos)
- [Bar Speedos](#bar-speedos)
- [Dynamic color ranges](#dynamic-color-ranges)
- [Crosshair](#crosshair)
- [Resolution](#resolution)
- [Main Font and Mono Font](#main-font-and-mono-font)
- [Jump Settings](#jump-settings)
- [TF2 Settings](#tf2-settings)
- [Shaders](#shaders)
- [Pause menu](#pause-menu)
- [Binds](#binds)
- [Options set outside the menu](#options-set-outside-the-menu)
- [Resetting the HUD](#resetting-the-hud)

# Getting started

## Jump Mode and Casual Mode

Click the JumpHUD logo on the main menu to switch to Casual Mode. Click the TF2 logo to switch back to Jump Mode. Switching to Casual Mode turns off the HUD speedos and input display.

Each mode has its own config files. See the [config guide](CONFIG_GUIDE.md).

## Customization menu

Click **HUD Settings** on the main menu, then choose a category. When you're done, click **Reload to Apply Changes**.

The menu uses these markers:

| Marker           | Meaning                                                  |
| ---------------- | -------------------------------------------------------- |
| Reload symbol    | Restart the game to fully apply the option               |
| Explosion symbol | Only affects Jump Mode                                   |
| TF2 logo         | Only affects Casual Mode                                 |
| Large cross      | Can't be changed from the menu on Linux (shown on Linux) |

In this guide, **Restart**, **Jump**, **Casual** and **No Linux** stand for these markers. You can restart using the **Restart TF2** button in the menu.

Your choices are saved in `tf/cfg/jumphud/`, separate from the HUD's own files.

# Colors

Options that offer the **standard colors** use these 20:

White, Tan, Grey, Black, Maroon, Red, Salmon, Orange, Yellow, Olive, Green, Forest, Teal, Cyan, Blue, Navy, Purple, Violet, Pink, Magenta

Speedo colors can be either:

- **Dynamic:** the color changes with your speed or height
- **Static:** always the standard color you choose

# Soldier Speedos

**Jump.** To show these speedos, use **Toggle Soldier Speedos** on the pause menu.

| Option                | Choices                                                                                      | Default                           |
| --------------------- | -------------------------------------------------------------------------------------------- | --------------------------------- |
| Presets               | JumpHUD (restores the defaults on this page)                                                 |                                   |
| Active Speedos        | 4 slots: None, Heighto, Horizontal Speedo, Vertical Speedo or Absolute Speedo                 | None, Horizontal, Heighto, None   |
| Rounding              | Enabled, Disabled                                                                            | Enabled                           |
| Size                  | Small, Medium, Large                                                                         | Medium                            |
| Shadows               | Enabled, Disabled                                                                            | Enabled                           |
| Speedo Dynamic Colors | Main, Close and Sweetspot: standard colors (**No Linux**)                                    | White, light blue, bright green   |

The horizontal, vertical and absolute speedos each have their own **Color** option: Dynamic (default) or Static. **No Linux**

## Heighto

| Option                 | Choices                                                                   | Default                               |
| ---------------------- | ------------------------------------------------------------------------- | ------------------------------------- |
| Units                  | Peak Height, Peak Velocity                                                | Peak Height                           |
| Color                  | Dynamic, Static (**No Linux**)                                            | Dynamic                               |
| Heighto Dynamic Colors | Main, Double, Triple and Max Velocity: standard colors (**No Linux**)     | White, light blue, bright green, gold |

The default dynamic colors (apart from white) aren't standard colors. To get them back, use the JumpHUD preset, which also resets the rest of the page.

# Demo Speedos

**Jump.** To show these speedos, use **Toggle Demo Speedos** on the pause menu.

| Option         | Choices                                                              | Default                         |
| -------------- | -------------------------------------------------------------------- | ------------------------------- |
| Presets        | JumpHUD (restores the defaults on this page)                         |                                 |
| Active Speedos | 3 slots: None, Horizontal Speedo, Vertical Speedo or Absolute Speedo | Horizontal, Vertical, None      |
| Rounding       | Enabled, Disabled                                                    | Enabled                         |
| Size           | Small, Medium, Large                                                 | Medium                          |
| Shadows        | Enabled, Disabled                                                    | Enabled                         |
| Dynamic Colors | Main, Close and Sweetspot: standard colors (**No Linux**)            | White, light blue, bright green |

The horizontal, vertical and absolute speedos each have their own **Color** option: Dynamic (default) or Static. **No Linux**

For a narrower horizontal sweetspot, see [Demo HSpeedos](#demo-hspeedos).

# Bar Speedos

**Jump.** These speedos are designed to help with demoman airpogo. To show them, use **Toggle Bar Speedos** on the pause menu.

| Option            | Choices                                                   | Default                        |
| ----------------- | --------------------------------------------------------- | ------------------------------ |
| Presets           | JumpHUD (restores the defaults on this page)              |                                |
| Transparency      | Transparent, Opaque (**No Linux**)                        | Opaque                         |
| Overlay Type      | None, Minimal, Outlined                                   | Minimal                        |
| Sweetspot Markers | Enabled, Disabled                                         | Enabled                        |
| Dynamic Colors    | Main, Close and Sweetspot: standard colors (**No Linux**) | Grey, light blue, bright green |

The horizontal and vertical bars each have these options:

| Option     | Choices                        | Default |
| ---------- | ------------------------------ | ------- |
| Visibility | Enabled, Disabled              | Enabled |
| Color      | Dynamic, Static (**No Linux**) | Dynamic |

The sweetspot markers show:

| Bar        | Speed       | Use                              |
| ---------- | ----------- | -------------------------------- |
| Horizontal | 850-900 u/s | Uncharged horizontal airpogo     |
| Vertical   | 1100 u/s    | Crouched vertical airpogo timing |
| Vertical   | 450 u/s     | Downair timing                   |

# Dynamic color ranges

Dynamic speedos use the **Close** and **Sweetspot** colors in the ranges below, and the **Main** color the rest of the time. "None" means the speedo always uses its main color.

| Speedo             | Close                      | Sweetspot     | Used for                     |
| ------------------ | -------------------------- | ------------- | ---------------------------- |
| Soldier horizontal | 850-1050 and 1150-1350 u/s | 1050-1150 u/s | Rocket speed                 |
| Soldier vertical   | None                       | None          |                              |
| Soldier absolute   | 850-1050 and 1150-1350 u/s | 1050-1150 u/s | Rocket speed                 |
| Demo horizontal    | 700-850 and 900-1200 u/s   | 850-900 u/s   | Uncharged horizontal airpogo |
| Demo vertical      | 800-1100 and 1200-1500 u/s | 1100-1200 u/s | Crouched vertical airpogo    |
| Demo absolute      | None                       | None          |                              |

For crouched vertical airpogo, aim to fire at 1100 u/s, slightly after the speedo changes to the sweetspot color.

Heighto uses these height ranges:

| Color        | Height               |
| ------------ | -------------------- |
| Double       | 1260-2160 units      |
| Triple       | 2160-7500 units      |
| Max Velocity | 7700 units and above |

## Changing the ranges

Edit the files in `jumphud/materials/speedo/colors/ranges/`, then click **Reload to Apply Changes**:

| File                       | Controls                                                     |
| -------------------------- | ------------------------------------------------------------ |
| `hspeedo_sol.vmt`          | Soldier horizontal, also used for absolute by default        |
| `vspeedo_sol.vmt`          | Soldier vertical (no ranges by default)                      |
| `aspeedo_sol.vmt`          | Soldier absolute (uses `hspeedo_sol.vmt` by default)         |
| `hspeedo_demo_base.vmt`    | Demo horizontal with **Good Highlight Range** set to Default |
| `hspeedo_demo_precise.vmt` | Demo horizontal with **Good Highlight Range** set to Precise |
| `vspeedo_demo.vmt`         | Demo vertical                                                |
| `aspeedo_demo.vmt`         | Demo absolute (no ranges by default)                         |
| `heighto_ranges.vmt`       | Heighto                                                      |

In the speedo files, `$closeMin`/`$closeMax` set the range below the sweetspot, `$goodMin`/`$goodMax` set the sweetspot, and `$closeMinB`/`$closeMaxB` set the range above it. Heighto has its own `Min` and `Max` values for each color. Only change the numbers under `RANGES`.

Don't edit `hspeedo_demo.vmt`, `none.vmt` or `conditionals.vmt` to change a range. Back up your edited files before updating the HUD, as an update can replace them.

# Crosshair

## HUD crosshair

| Option                 | Choices                                                              | Default  |
| ---------------------- | -------------------------------------------------------------------- | -------- |
| Crosshair Visibility   | Enabled, Disabled                                                    | Disabled |
| Crosshair Colors       | HUD Crosshairs, HUD Crosshairs Flash and Hitmarkers: standard colors |          |
| Crosshair Style        | Choose from the styles shown in the menu                             |          |
| Crosshair Size         | Even sizes from 10 to 32                                             | 18       |
| Crosshair Edge Style   | No Edge, Add Outline, Add Shadow (**Restart**)                       | No Edge  |
| Crosshair Flash On Hit | Enabled, Disabled                                                    | Disabled |

## Hitmarkers

| Option               | Choices                  | Default  |
| -------------------- | ------------------------ | -------- |
| Hitmarker Visibility | Enabled, Disabled        | Disabled |
| Hitmarker Style      | 22 styles                |          |
| Hitmarker Size       | Even sizes from 10 to 32 | 18       |

Crosshair flash and hitmarkers can't be used together. Enabling one disables the other.

## Default TF2 crosshair

You can also show or hide the game's own crosshair, and change its color (red, green and blue sliders), style and size. These are normal TF2 settings and work separately from the HUD crosshair. If you see two crosshairs, turn one of them off.

# Resolution

**Restart.** This fixes a misaligned inventory background. It doesn't change your game resolution.

| Aspect ratio | Choices                                                                                            |
| ------------ | -------------------------------------------------------------------------------------------------- |
| 16:9         | 3840x2160, 2560x1440, 1920x1080, 1600x900, 1366x768, 1280x720, 1176x664                            |
| 4:3          | 2880x2160, 1920x1440, 1600x1200, 1440x1080, 1280x1024, 1280x960, 1152x864, 1024x768, 800x600        |

If yours isn't listed, choose the one with the closest height. For example, use 2560x1440 for 3440x1440.

# Main Font and Mono Font

**Restart.**

| Category  | Affects                                                                 | Default                          |
| --------- | ----------------------------------------------------------------------- | -------------------------------- |
| Main Font | Speedos, health, ammo, player names and many other parts of the HUD     | Coolvetica Italic and Steelfish  |
| Mono Font | Console, Tempus panels, scoreboard, `cl_showpos` and `net_graph`        | NK57                             |

Both categories include:

- Coolvetica Italic
- Coolvetica Regular Bold
- Roboto
- Renogare
- Bahnschrift (**No Linux**)
- Montserrat (**No Linux**)
- HandelGothic (Quake)
- NK57
- Poppins
- Surface (m0rehud)
- Square
- Eternal (Doom)
- Minecraft
- TF2
- Freeman
- Comfortaa
- Space Grotesk
- Chivo Mono
- Kodchasan
- Comic Sans

Main Font also has **Steelfish** on its own.

On Linux, install the fonts in `resource/scheme/fonts/` first.

# Jump Settings

## Ammo and stickies

| Option                        | Choices                                       | Default          |
| ----------------------------- | --------------------------------------------- | ---------------- |
| Ammo Count Style (**Jump**)   | Clip Only, Clip and Reserve (hide it with the hotbar's Ammo key) | Clip Only        |
| Sticky Count (**Jump**)       | Disabled, Enabled                             | Enabled          |
| Sticky Charge Meter > Markers | Disabled, Enabled                             | Disabled         |

## Projectiles and damage indicator

**No Linux**

| Option              | Choices                                     | Default |
| ------------------- | ------------------------------------------- | ------- |
| Stickybombs > Color | Default, Rainbow, standard colors           | Default |
| Rockets > Color     | Default, Rainbow, standard colors           | Default |
| DMG Indicator       | Default, Rainbow, Disabled, standard colors | Default |

The Stickybombs option changes both the stickybombs and their trails. To color them separately, see [Console commands](#console-commands).

## Map textures

**Jump, No Linux**

| Option         | Choices            | Default |
| -------------- | ------------------ | ------- |
| Triggers       | Default, Hex       | Hex     |
| Tools Textures | Default, Tile      | Default |
| Luxels         | Grid, Glass, Clear | Grid    |

**Tools Textures** changes both toolsblack and toolswhite. Use the pause menu to show triggers and luxels.

Custom trigger and tools textures don't work on maps that include their own versions. After leaving one of these maps, click **Reload to Apply Changes** to get your textures back. They can also cause errors when packing a map in Hammer. See the known issues in the [README](README.md) for a fix.

## Spraypaint

**Jump**

| Option | Choices                              | Default |
| ------ | ------------------------------------ | ------- |
| Size   | Small, Medium, Large (**No Linux**)  | Medium  |
| Color  | Standard colors                      | Blue    |

The color applies to the **Spraypaint (change color in hud settings)** bind. The rainbow, red, green and blue spraypaint binds always use their own colors.

## Weapon Sprays

**HUD Settings > Sprays** (if a pick has no effect on Linux, see the [Linux guide](LINUX_CUSTOMIZATION_GUIDE.md))

| Option          | Choices                                  | Default            |
| --------------- | ---------------------------------------- | ------------------ |
| Primary Spray   | Default, the sprays in `jh_spraylist`    | Blue Circle        |
| Secondary Spray | Default, the sprays in `jh_spraylist`    | Tools Hint         |
| Melee Spray     | Default, the sprays in `jh_spraylist`    | Crouch Rocket Jump |

`/spray` (`sm_spray`) on Tempus servers sprays one of three decals, depending on the weapon you're holding. JumpHUD replaces those materials (`hud/obj_circle_blue`, `tools/toolshint` and `vgui/achievements/tf_soldier_crouch_rocket_jump`) with the sprays you pick. Click **Apply Changes** on the main menu to load them; on servers without `sv_cheats` they apply the next time you start the game. The Melee Spray also changes that achievement's icon in the achievements list, and replacing `tools/toolshint` can cause errors when packing a map in Hammer, like the other tools textures.

## Demo HSpeedos

**Jump**

| Option               | Choices                                        | Default |
| -------------------- | ---------------------------------------------- | ------- |
| Good Highlight Range | Default (850-900 u/s), Precise (860-890 u/s)   | Default |

## CVARs

Each of these can be turned on or off:

| Option                | What it changes                                          |
| --------------------- | -------------------------------------------------------- |
| Draw Water            | `mat_drawwater`                                          |
| Water Fog             | `fog_enable_water_fog`                                   |
| Draw Static Props     | `r_drawstaticprops`                                      |
| Draw Detail Props     | `r_drawdetailprops`                                      |
| Draw Overlay Fragment | `r_renderoverlayfragment`                                |
| Draw Water Particles  | Water particles (**No Linux**)                           |
| Draw Rocket Trails    | Rocket smoke trails (**No Linux**)                       |
| Mirror World          | Flips the game view horizontally                         |

Some of these cvars may be restricted by the server or need `sv_cheats 1`.

Mirror World replaces any active shader and needs the HUD's movement binds (see [Binds](#binds)). It doesn't flip audio or damage numbers.

## Input Display

**Jump.** To show it, use **Toggle Input Display** on the pause menu. It needs the HUD's binds (see [Binds](#binds)).

| Option   | Choices                                        | Default      |
| -------- | ---------------------------------------------- | ------------ |
| Size     | Small, Medium, Large                           | Medium       |
| Position | Top left, top right, bottom left, bottom right | Bottom right |
| Color    | Standard colors                                |              |

## Pipe Timer

**Jump.** It needs the HUD's binds (see [Binds](#binds)).

| Option | Choices                                                                   | Default    |
| ------ | ------------------------------------------------------------------------- | ---------- |
| Type   | Disabled, Charge Bar, Separate Bar (spelled "Seperate Bar" in the menu)   | Charge Bar |
| Main   | Standard colors                                                           | Blue       |
| Flash  | Standard colors                                                           | Green      |

## Tempus Panels

**Jump**

| Option            | Choices                                                                             | Default      |
| ----------------- | ----------------------------------------------------------------------------------- | ------------ |
| Position          | Top left, top right, middle left, middle right, bottom left, bottom right           | Middle right |
| Background Style  | Disabled, Enabled (**Restart**)                                                     | Disabled     |
| Tempus Speedo BG  | Disabled, Enabled                                                                   | Disabled     |

To change the color and height of the Tempus speedo, see [Files you can edit](#files-you-can-edit).

# TF2 Settings

Options without a default below use your current TF2 setting.

| Option                                      | Choices                                  | Default |
| ------------------------------------------- | ---------------------------------------- | ------- |
| Viewmodels Style                            | Normal, Transparent                      | Normal  |
| Show Viewmodels                             | On, off                                  |         |
| Minimal Viewmodels                          | On, off                                  |         |
| Flip Viewmodels                             | On, off                                  |         |
| Viewmodel FOV                               | Slider                                   |         |
| Chat Position                               | Top, Bottom                              | Top     |
| Scoreboard Style (**Casual**)               | Simple, Detailed                         | Simple  |
| Scoreboard: Allow Mouse Input               | On, off                                  |         |
| Scoreboard: Show Ping As Text               | On, off                                  |         |
| Closed Captions                             | On, off                                  |         |
| Show Player Model                           | On, off                                  |         |
| Team Status Style                           | Large, Small                             | Large   |
| Disguise Status Position (**Casual**)       | Corner, Center                           | Center  |

Transparent viewmodels also change some graphics settings, including bloom, HDR, color correction and motion blur. With this style on, use the HUD's **Draw viewmodel (toggle)** bind to hide viewmodels. Hiding them another way can darken the screen.

# Shaders

| Option            | Choices                                                                                                |
| ----------------- | ------------------------------------------------------------------------------------------------------ |
| Shader Visibility | Enabled, Disabled (default)                                                                            |
| Mirror World      | On, off. This is the same option as in [Jump Settings](#cvars).                                         |
| Shader Options    | Exposure, Fullbright, Celshade, Oilpaint, PSX, Nightmode, Rain, Kitsune, Red Tint, Notebook            |

You can only use one shader at a time, and choosing one turns shaders on. Some are very dark, so try using them with `mat_fullbright 1`. Exposure brightens the picture without washing out its shadows or colours.

# Pause menu

These buttons appear while you're in a game. Hover over a button to see its name.

## Save locations

Save your location, teleport to a saved location, or choose which save and teleport slots to use (0-10 for each). Your choices also apply to the `jh_saveloc` and `jh_tele` binds. Both go back to slot 0 each time you start the game.

## Speedos

| Group          | Buttons                                                                                    |
| -------------- | ------------------------------------------------------------------------------------------ |
| HUD speedos    | Toggle soldier, demo or bar speedos, or turn them all off                                  |
| Tempus speedos | Toggle horizontal (H), vertical (V) or absolute (A) speedos, or turn them all off          |

## Utilities

| Button                  | Notes                                                            |
| ----------------------- | ---------------------------------------------------------------- |
| Toggle Health Value     | Jump mode only. Hidden by default; showing it moves ammo and uber beside it |
| Toggle Input Display    |                                                                  |
| Toggle Ammo             | Shows or hides ammo; Ammo Style picks clip only or clip & reserve |
| Toggle Map Text Pop-Ups | Turned back on each time you start the game                      |
| Toggle Luxels           | Change how they look in [Map textures](#map-textures)            |
| Toggle Show Triggers    | Change how they look in [Map textures](#map-textures)            |
| Toggle Clip Brushes     |                                                                  |
| Toggle Full Bright      |                                                                  |
| Clear Sprays            |                                                                  |
| Toggle Tempus HUD       |                                                                  |
| Fix Visual Glitches     |                                                                  |
| Reload HUD and Sound    |                                                                  |

# Binds

JumpHUD adds its own binds to TF2's keyboard settings. Input display, pipe timer and Mirror World only work if you use the binds under **REBIND (SKEYS, PIPETIMER, MIRROR WORLD)** at the top of the list.

You can also bind:

- **Movement:** null movement, CTap, crouch jump, JDS, TEB, jump bug, thirdperson and noclip
- **Timer:** restart run (press or hold), set start, toggle timer, save location, teleport and toggle the Tempus HUD
- **Utility:** bounce checks, toggle viewmodels and show triggers
- **Spraypaint and sprays:** spraypaint colors and Tempus sprays
- **Speedos:** toggle soldier, demo or bar speedos

See the [config guide](CONFIG_GUIDE.md) for commands and example configs. The full list is in `jumphud/scripts/kb_act.lst`.

# Options set outside the menu

## Files you can edit

Back up these files before updating the HUD, as an update can replace them.

| File or folder                                              | What you can change                                                       |
| ----------------------------------------------------------- | ------------------------------------------------------------------------- |
| `cfg/#tempus_speedo_config.cfg`                             | Tempus speedo color and height                                            |
| `cfg/#thirdperson_camera.cfg`                               | Thirdperson camera. Remove `//` from the start of a line to use it.       |
| `cfg/#jumpconfig.cfg`, `cfg/#casualconfig.cfg`              | Settings and binds for each mode                                          |
| `cfg/#jump_class_config/`, `cfg/#casual_class_config/`      | Settings and binds for each class in each mode                            |
| `materials/speedo/colors/ranges/`                           | [Dynamic color ranges](#changing-the-ranges)                              |

The class configs need some extra setup, which is covered in the [config guide](CONFIG_GUIDE.md).

In `#tempus_speedo_config.cfg`:

- `sm_speedocustom 255 255 255` sets the color using red, green and blue values. The default is white.
- `sm_speedo_yoff 0.55` sets the height: `0` is the top of the screen, `0.5` is the middle and `1` is the bottom.

These apply when you use the Tempus speedo buttons on the pause menu. The Tempus HUD sometimes goes back to its normal color. Turning it off and on again usually fixes this.

## Console commands

These options aren't in the customization menu. Replace `<color>` with a standard color in lowercase, such as `cyan`.

| Command                                                                              | What it does                                                                       |
| ------------------------------------------------------------------------------------ | ---------------------------------------------------------------------------------- |
| `jh_stickybomb_<color>`, `jh_stickybomb_default`, `jh_stickybomb_rainbow`             | Changes the stickybomb color without changing the trail (**No Linux**)             |
| `jh_stickytrail_<color>`, `jh_stickytrail_default`, `jh_stickytrail_rainbow`          | Changes the stickybomb trail color without changing the stickybomb (**No Linux**)  |
| `jh_toolsblack_default`, `jh_toolsblack_tile`                                         | Changes only toolsblack (**No Linux**)                                             |
| `jh_toolswhite_default`, `jh_toolswhite_tile`                                         | Changes only toolswhite (**No Linux**)                                             |
| `jh_speedorainbow`                                                                   | Turns rainbow speedos on or off                                                    |
| `jh_xhair_preset_itsame`                                                             | Applies a preset for the HUD crosshair                                             |
| `jh_hud_preset_itsame`                                                               | Runs the HUD reset, then applies a preset for the whole HUD                        |

After using one of these commands, click **Reload to Apply Changes** in **HUD Settings**. `jh_speedorainbow` reloads the speedos for you. Restart the game after using either preset, as they change options that need a restart.

# Resetting the HUD

To reset only a speedo page, use its **JumpHUD** preset.

To reset most options, click **Reset HUD To Default** in the customization menu, then restart the game. This doesn't reset:

- Ammo Count Style
- Crosshair, crosshair flash and hitmarker colors
- Hitmarker visibility, style and size
- Tempus Speedo BG
- Team Status style
- Normal TF2 settings, such as viewmodel FOV and the default TF2 crosshair
- Files you've edited

To clear all your saved menu choices, including the HUD options above, close the game and delete `tf/cfg/jumphud/`. JumpHUD creates the folder again the next time you start the game. This doesn't reset normal TF2 settings or files you've edited inside the HUD folder. It can also fix problems after an update.
