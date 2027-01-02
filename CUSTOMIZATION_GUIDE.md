# JumpHUD Customization Guide

This guide lists the customization options in JumpHUD and where to find them.

For binds and config files, see the [config guide](CONFIG_GUIDE.md).

## Contents

- [Getting started](#getting-started)
- [Colors](#colors)
- [HUD page](#hud-page)
- [Speedos page](#speedos-page)
- [Dynamic color ranges](#dynamic-color-ranges)
- [Crosshair page](#crosshair-page)
- [World page](#world-page)
- [Sprays page](#sprays-page)
- [Pause menu](#pause-menu)
- [Binds](#binds)
- [Options set outside the menu](#options-set-outside-the-menu)
- [Resetting the HUD](#resetting-the-hud)

# Getting started

## Jump Mode and Casual Mode

Click the JumpHUD logo at the top of the menu to switch to Casual Mode. Click the TF2 logo to switch back to Jump Mode. Switching to Casual Mode turns off the HUD speedos. The hotbar then only has the HUD speedo buttons, so you can turn them back on, and the input display button.

Each mode has its own config files. See the [config guide](CONFIG_GUIDE.md).

## HUD Settings

Click **HUD Settings** in the menu. The settings are on five pages: **HUD**, **Speedos**, **Crosshair**, **World** and **Sprays**. Click a section's heading to open it. The preview on the right shows your changes as you make them.

Most options change as soon as you click them. When you're done, click **Apply Changes**. It reloads the textures the HUD changes (speedos, projectiles, map textures and sprays) and closes the menu.

The menu uses these markers:

| Marker              | Meaning                                                                                                                        |
| ------------------- | ------------------------------------------------------------------------------------------------------------------------------ |
| **Jump only** tag   | Only affects Jump Mode                                                                                                         |
| **Casual only** tag | Only affects Casual Mode                                                                                                       |
| Restart arrow       | Restart the game to fully apply the option. "Restart game to apply all changes" shows above Apply Changes after you change one |

In this guide, **Restart**, **Jump** and **Casual** stand for these markers.

Your choices are saved in `tf/cfg/jumphud/`, separate from the HUD's own files.

Some colour previews in the menu need `sv_cheats 1` to change straight away. Without it, they change when you click Apply Changes.

# Colors

Options that offer the **standard colors** use these 20:

White, Tan, Grey, Black, Maroon, Red, Salmon, Orange, Yellow, Olive, Green, Forest, Teal, Cyan, Blue, Navy, Purple, Violet, Pink, Magenta

Each speedo's color can be:

- **Dynamic:** the color changes with your speed or height (see [Dynamic color ranges](#dynamic-color-ranges))
- **Rainbow:** the color keeps changing
- **Static:** always the standard color you choose

# HUD page

## Fonts

| Option    | Choices                              | Default                 |
| --------- | ------------------------------------ | ----------------------- |
| Main Font | See the list below (**Restart**)     | IBM Plex Sans Condensed |
| Mono Font | See the list below (**Restart**)     | IBM Plex Mono           |
| Shadow    | Disabled, Offset, Blur (**Restart**) | Blur                    |

**Main Font** is used for the speedos, health, ammo, player names and most of the HUD. **Mono Font** is used for the console, Tempus panels, the scoreboard, `cl_showpos` and `net_graph`. **Shadow** changes the shadows under HUD text and speedo digits.

Both fonts can be:

Bahnschrift, Bebas Neue, Chivo Mono, Comfortaa, Comic Sans, Coolvetica Italic, Coolvetica Regular Bold, Eternal (Doom), Freeman, HandelGothic (Quake), IBM Plex Mono, IBM Plex Sans Condensed, Inter Tight, Kodchasan, Minecraft, Montserrat, NK57, Poppins, Renogare, Roboto, Roboto Condensed, Sofia Sans Semi Condensed, Space Grotesk, Square, Surface (m0rehud), TF2

Main Font also has **Steelfish**. Mono Font lists the monospaced fonts (IBM Plex Mono, Chivo Mono and NK57) first.

On Linux, install the fonts in `resource/scheme/fonts/` first.

## General

| Option                             | Choices                                                                       | Default       |
| ---------------------------------- | ----------------------------------------------------------------------------- | ------------- |
| Scoreboard > Layout                | Screen Edge, Centered                                                         | Centered      |
| Scoreboard > Detailed Player Stats | On, off. Off only leaves kills, assists and deaths (Casual and MvM)           | On            |
| Scoreboard > Allow Mouse Input     | On, off (TF2 setting)                                                         |               |
| Scoreboard > Show Ping As Text     | On, off (TF2 setting)                                                         |               |
| Class Menu > Enable 3D models      | On, off. Off shows class icons, and the weapon models aren't loaded           | On            |
| Chat > Position                    | Top, Bottom                                                                   | Top           |
| Chat > Style                       | Default, Minimal (**Restart**)                                                | Default       |
| Team Status > Style                | Large, Small                                                                  | Large         |
| Closed Captions                    | On, off (TF2 setting)                                                         |               |
| Show Player Model                  | On, off (TF2 setting)                                                         |               |
| Display > Resolution               | 2160p, 1440p, 1200p, 1080p, 1024p, 900p, 768p, 720p, 664p, 600p (**Restart**) | 1080p         |
| Display > Move HUD Inward          | On, off                                                                       | Off           |

**Layout** puts the teams above each other at the left, or next to each other. Each mode has its own version of both. MvM only has one layout.

Team Status only shows in Casual Mode by default.

**Resolution** doesn't change your game resolution. Pick your screen's height: the HUD uses it to line up the window borders and the inventory background. If yours isn't listed, pick the closest one, for example 1440p for 3440x1440. The HUD asks for it the first time you start it.

**Move HUD Inward** is for ultrawide (21:9 and wider) screens. It moves the items at the sides of the screen, such as the chat, kill feed and input display, to where they'd be on a 16:9 screen. The main menu, scoreboard and other windows don't change.

## Jump

**Jump.**

| Option                            | Choices                                                                   | Default      |
| --------------------------------- | ------------------------------------------------------------------------- | ------------ |
| Ammo > Ammo Style                 | Clip Only, Clip & Reserve                                                 | Clip Only    |
| Damage Indicator > Color          | Default, Rainbow, Disabled, standard colors                               | Default      |
| Input Display > Size              | Small, Medium, Large                                                      | Medium       |
| Input Display > Position          | Top left, top right, bottom left, bottom right                            | Bottom right |
| Input Display > Color             | Standard colors                                                           | White        |
| Tempus Panels > Position          | Top left, top right, middle left, middle right, bottom left, bottom right | Middle right |
| Tempus Panels > Background        | On, off (**Restart**)                                                     | Off          |
| Hold Reset > Hold Time            | 0.2 to 1.0 seconds, in steps of 0.1                                       | 0.6          |
| Hotbar > Use Large Saveloc Hotbar | On, off                                                                   | Off          |

To show or hide the ammo, input display and health value, use the hotbar on the [pause menu](#pause-menu). Ammo Style is kept while the ammo is hidden.

**Hold Time** is how long to hold the `+jh_holdreset` bind before it restarts you. Letting go earlier cancels it.

The input display only works with the HUD's binds (see [Binds](#binds)). It uses`r_cheapwaterstart` and `r_cheapwaterend`, so water may look different on some maps. The Tempus speedo's options are in [Tempus Speedo](#tempus-speedo).

## Jump Soldier

**Jump.**

| Option                                                     | Choices              | Default    |
| ---------------------------------------------------------- | -------------------- | ---------- |
| Rocket Firing Speed Timer > Show Rocket Firing Speed Timer | On, off              | Off        |
| Rocket Firing Speed Timer > Style                          | Horizontal, Vertical | Horizontal |
| Rocket Firing Speed Timer > Main Color                     | Standard colors      | Blue       |
| Rocket Firing Speed Timer > Flash Color                    | Standard colors      | Green      |
| Rocket Firing Speed Timer > Outline Color                  | Standard colors      | White      |

The rocket firing speed timer only works with the HUD's binds (see [Binds](#binds)).

## Jump Demoman

**Jump.** Markers, Show 0 Stickies and 0 Stickies Color also apply in Casual Mode.

| Option                                   | Choices                                            | Default       |
| ---------------------------------------- | -------------------------------------------------- | ------------- |
| Sticky Charge Bar > Show Charge Bar      | On, off                                            | On            |
| Sticky Charge Bar > Markers              | On, off                                            | Off           |
| Sticky Count > Show Sticky Count         | On, off                                            | On            |
| Sticky Count > Show 0 Stickies           | On, off                                            | Off           |
| Sticky Count > 0 Stickies Color          | Standard colors                                    | White         |
| Sticky Count > Sticky Arming Color       | Standard colors                                    | Grey          |
| Sticky Arm Timer > Show Sticky Arm Timer | On, off                                            | Off           |
| Sticky Arm Timer > Style                 | Horizontal, Vertical                               | Horizontal    |
| Sticky Arm Timer > Main Color            | Standard colors                                    | Blue          |
| Sticky Arm Timer > Flash Color           | Standard colors                                    | Green         |
| Sticky Arm Timer > Outline Color         | Standard colors                                    | White         |
| Pipe Timer > Show Pipe Timer             | On, off                                            | Off           |
| Pipe Timer > Type                        | Crosshair Bar, Charge Bar, Separate Bar            | Crosshair Bar |
| Pipe Timer > Main Color                  | Standard colors                                    | Blue          |
| Pipe Timer > Flash Color                 | Standard colors                                    | Green         |
| Pipe Timer > Outline Color               | Standard colors (only with the Crosshair Bar type) | White         |

The pipe timer's types are Crosshair Bar (just below the sticky arm timer, in the same style), Charge Bar (in the sticky charge bar's spot) and Separate Bar (its own bar below the crosshair).

The sticky arm timer, pipe timer and Sticky Arming Color only work with the HUD's binds (see [Binds](#binds)).

The sticky arm timer uses the arm time of the stock Stickybomb Launcher and the Sticky Jumper (0.8 seconds), so it's wrong for the Quickiebomb Launcher and the Scottish Resistance. Sticky Arming Color is the color of the sticky count while a sticky arms (white otherwise, so pick White to turn it off). It has the sticky arm timer's timing, even if the timer is hidden.

## Casual

**Casual.**

### Damage Numbers

The numbers TF2 shows when you deal damage or heal someone.

| Option               | Choices                                                              | Default |
| -------------------- | -------------------------------------------------------------------- | ------- |
| Show Damage Numbers  | On, off (TF2 setting)                                                |         |
| Show Healing Numbers | On, off (TF2 setting)                                                |         |
| Combine Hits         | On, off (TF2 setting). Adds hits in quick succession into one number |         |
| Size                 | 12 to 36, in steps of 4 (**Restart**)                                | 20      |
| Edge                 | None, Outline, Shadow (**Restart**)                                  | Shadow  |
| Damage Color         | Default, standard colors (TF2 setting)                               |         |
| Healing Color        | Default, standard colors                                             | Default |

Size and Edge apply to healing numbers too. These options also apply in Jump Mode.

The menu can't show a damage color you set outside it. For a color that isn't in the list, use the console commands `hud_combattext_red`, `hud_combattext_green` and `hud_combattext_blue` (0-255).

# Speedos page

**Jump.** To show the speedos, use the Speedos keys on the [pause menu's hotbar](#pause-menu).

Each speedo section has a **Reset** button that puts that section back to JumpHUD's defaults.

## Soldier Speedos

| Option                        | Choices                                                                | Default                               |
| ----------------------------- | ---------------------------------------------------------------------- | ------------------------------------- |
| Speedos > Slot 1-4            | None, Horizontal Speedo, Vertical Speedo, Absolute Speedo, Heighto     | None, Horizontal, Heighto, None       |
| Style > Size                  | Small, Medium, Large                                                   | Medium                                |
| Style > Rounding              | On, off                                                                | On                                    |
| Style > Shadows               | On, off                                                                | On                                    |
| Style > Heighto Units         | Height, Velocity                                                       | Height                                |
| Style > Update Heighto on Hit | On (height of the last rocket), off (total height climbed)             | On                                    |
| Colors                        | Horizontal, Vertical, Absolute and Heighto: Dynamic, Rainbow or Static | Dynamic                               |
| Dynamic Colors                | Main, Close and Good colors: standard colors                           | White, light blue, bright green       |
| Heighto Dynamic Colors        | Main, Re-Double, Re-Triple and Max Velocity colors: standard colors    | White, light blue, bright green, gold |

The default dynamic colors (apart from white) aren't standard colors. To get them back, use the section's **Reset**, which also resets the rest of the section.

## Demoman Speedos

| Option                             | Choices                                                       | Default                         |
| ---------------------------------- | ------------------------------------------------------------- | ------------------------------- |
| Speedos > Slot 1-3                 | None, Horizontal Speedo, Vertical Speedo, Absolute Speedo     | Horizontal, Vertical, None      |
| Style > Size                       | Small, Medium, Large                                          | Medium                          |
| Style > Rounding                   | On, off                                                       | On                              |
| Style > Shadows                    | On, off                                                       | On                              |
| Colors > Precise Horizontal Speedo | On (860-890 u/s sweetspot), off (850-900 u/s)                 | Off                             |
| Colors                             | Horizontal, Vertical and Absolute: Dynamic, Rainbow or Static | Dynamic                         |
| Dynamic Colors                     | Main, Close and Good colors: standard colors                  | White, light blue, bright green |

## Speedo Bars

These speedos are designed to help with demoman airpogo.

| Option                      | Choices                                                            | Default                        |
| --------------------------- | ------------------------------------------------------------------ | ------------------------------ |
| Speedos > Horizontal Speedo | On, off                                                            | On                             |
| Speedos > Vertical Speedo   | On, off                                                            | On                             |
| Style > Compact             | On, off. Turns the vertical bar sideways, under the horizontal one | Off                            |
| Style > Transparent         | On, off                                                            | Off                            |
| Style > Markers             | On, off                                                            | On                             |
| Style > Borders             | Disabled, Minimal, Outlined                                        | Minimal                        |
| Colors                      | Horizontal and Vertical: Dynamic, Rainbow or Static                | Dynamic                        |
| Dynamic Colors              | Main, Close and Good colors: standard colors                       | Grey, light blue, bright green |

The bars' **Precise Horizontal Speedo** option doesn't do anything yet.

The markers show:

| Bar        | Speed       | Use                              |
| ---------- | ----------- | -------------------------------- |
| Horizontal | 850-900 u/s | Uncharged horizontal airpogo     |
| Vertical   | 1100 u/s    | Crouched vertical airpogo timing |
| Vertical   | 450 u/s     | Downair timing                   |

## Tempus Speedo

These change the Tempus plugin's own speedo, which you turn on with the Tempus speedo keys on the [hotbar](#hotbar).

| Option                       | Choices                                                     | Default  |
| ---------------------------- | ----------------------------------------------------------- | -------- |
| Position                     | Move Speedo opens the in-game Speedo Position menu          | Not set  |
| Color                        | Default, Rainbow, standard colors                           | Default  |
| Additive Color               | On, off (**Restart**)                                       | On       |
| Speedo Suffix                | On, off. Shows u/s after each speed                         | On       |
| Auto enable speedos on spawn | On, off                                                     | Off      |
| Speedos                      | H, V and A, each on or off (only shown with auto enable on) | H        |
| Background > Show Background | On, off                                                     | Off      |
| Background > Height          | 1 Speedo, 2 Speedos, 3 Speedos                              | 1 Speedo |
| Background > Rounded Corners | On, off                                                     | On       |
| Background > Opacity         | 20% to 100%, in five steps                                  | 78%      |

**Move Speedo** closes HUD Settings and the pause menu, and opens the [Speedo Position menu](CONFIG_GUIDE.md#in-game-menu-binds), where your movement keys move the speedo. You must be on a Tempus server, and your movement and slot keys must use JumpHUD's [binds](#binds). The background is hidden in Casual Mode.

**Default** doesn't set a color, so the speedo keeps the one from your own configs, or the plugin's red. The position isn't set either until you change it. After you pick a color, going back to Default doesn't change the speedo's color right away.

**Additive Color** adds the speedo's color to what's behind it, so it looks brighter. Dark colors are hard to see with it on.

**Auto enable speedos on spawn** turns on the speedos you pick (H: horizontal, V: vertical, A: absolute) and turns off the others. It needs the class configs in the [config guide](CONFIG_GUIDE.md). Picking speedos also sets the background's Height to fit them, which you can still change after.

Position, color and suffix apply as soon as you pick them. They're applied again when you use the Tempus speedo keys, and when you spawn if you've set up the class configs in the [config guide](CONFIG_GUIDE.md).

# Dynamic color ranges

Dynamic speedos use the **Close** and **Good** colors in the ranges below, and the **Main** color the rest of the time. "None" means the speedo always uses its main color.

| Speedo             | Close                      | Good          | Used for                     |
| ------------------ | -------------------------- | ------------- | ---------------------------- |
| Soldier horizontal | 850-1050 and 1150-1350 u/s | 1050-1150 u/s | Rocket speed                 |
| Soldier vertical   | None                       | None          |                              |
| Soldier absolute   | 850-1050 and 1150-1350 u/s | 1050-1150 u/s | Rocket speed                 |
| Demo horizontal    | 700-850 and 900-1200 u/s   | 850-900 u/s   | Uncharged horizontal airpogo |
| Demo vertical      | 800-1100 and 1200-1500 u/s | 1100-1200 u/s | Crouched vertical airpogo    |
| Demo absolute      | None                       | None          |                              |

With **Precise Horizontal Speedo** on, the demo horizontal Good range is 860-890 u/s.

For crouched vertical airpogo, aim to fire at 1100 u/s, slightly after the speedo changes to the Good color.

Heighto uses these height ranges:

| Color        | Height               |
| ------------ | -------------------- |
| Re-Double    | 1260-2160 units      |
| Re-Triple    | 2160-7500 units      |
| Max Velocity | 7700 units and above |

## Changing the ranges

Edit the files in `jumphud/materials/speedo/colors/ranges/`, then click **Apply Changes**:

| File                       | Controls                                               |
| -------------------------- | ------------------------------------------------------ |
| `hspeedo_sol.vmt`          | Soldier horizontal, also used for absolute by default  |
| `vspeedo_sol.vmt`          | Soldier vertical (no ranges by default)                |
| `aspeedo_sol.vmt`          | Soldier absolute (uses `hspeedo_sol.vmt` by default)   |
| `hspeedo_demo_base.vmt`    | Demo horizontal with **Precise Horizontal Speedo** off |
| `hspeedo_demo_precise.vmt` | Demo horizontal with **Precise Horizontal Speedo** on  |
| `vspeedo_demo.vmt`         | Demo vertical                                          |
| `aspeedo_demo.vmt`         | Demo absolute (no ranges by default)                   |
| `heighto_ranges.vmt`       | Heighto                                                |

In the speedo files, `$closeMin`/`$closeMax` set the range below the sweetspot, `$goodMin`/`$goodMax` set the sweetspot, and `$closeMinB`/`$closeMaxB` set the range above it. Heighto has its own `Min` and `Max` values for each color. Only change the numbers under `RANGES`.

Don't edit `hspeedo_demo.vmt`, `none.vmt` or `conditionals.vmt` to change a range. Back up your edited files before updating the HUD, as an update can replace them.

# Crosshair page

## HUD Crosshair

| Option                       | Choices                                             | Default |
| ---------------------------- | --------------------------------------------------- | ------- |
| Show Crosshair               | On, off                                             | Off     |
| Style                        | 88 styles                                           |         |
| Size                         | Even sizes from 4 to 32                             | 18      |
| Edge                         | None, Outline, Shadow (**Restart**)                 | None    |
| Color                        | Standard colors                                     | White   |
| Crosshair Flash > Show Flash | On, off. Flashes the crosshair when you hit someone | Off     |
| Crosshair Flash > Color      | Standard colors                                     | Red     |
| Hitmarker > Show Hitmarker   | On, off                                             | Off     |
| Hitmarker > Style            | The same 88 styles as the crosshair                 |         |
| Hitmarker > Size             | Even sizes from 4 to 32                             | 18      |
| Hitmarker > Color            | Standard colors                                     | White   |

The flash and the hitmarker can be on at the same time.

## TF2 Crosshair

The game's own crosshair. These are normal TF2 settings and work separately from the HUD crosshair. If you see two crosshairs, turn one of them off.

| Option         | Choices                            |
| -------------- | ---------------------------------- |
| Show Crosshair | On, off                            |
| Style          | Default, 1-7                       |
| Size           | Slider, 10-50                      |
| Color          | Red, green and blue sliders, 0-255 |

The menu can't show which TF2 crosshair style you're using, and the preview always shows the default one.

# World page

## Shaders

None (default), Mirror World, Exposure, Fullbright, Celshade, Oilpaint, PSX, Nightmode, Rain, Kitsune, Red Tint, Notebook

You can only use one shader at a time. Some are very dark, so try using them with `mat_fullbright 1`. Exposure brightens the picture without washing out its shadows or colours.

**Mirror World** flips the game view horizontally. It needs A and D bound to `+jh_moveleft` and `+jh_moveright` (see [Binds](#binds)), so your movement matches the screen. Audio, damage indicators and damage numbers aren't flipped.

## Texture Replacements

**Jump.**

| Option   | Choices               | Default |
| -------- | --------------------- | ------- |
| Luxels   | Default, Glass, Clear | Glass   |
| Triggers | Default, Hex          | Hex     |
| Tools    | Default, Tile         | Default |

**Tools** changes both toolsblack and toolswhite. Use the hotbar on the pause menu to show triggers and luxels.

Custom trigger and tools textures don't work on maps that include their own versions. After leaving one of these maps, click **Apply Changes** to get your textures back. They also cause errors when packing a map with Compile Pal. See the known issues in the [README](README.md) for a fix.

## Projectiles

| Option                        | Choices                           | Default |
| ----------------------------- | --------------------------------- | ------- |
| Rockets > Rocket Fire Color   | Default, Rainbow, standard colors | Default |
| Rockets > Smoke Trail         | On, off                           | On      |
| Stickies > Stickybomb Color   | Default, Rainbow, standard colors | Default |
| Stickies > Sticky Trail Color | Default, Rainbow, standard colors | Default |

## Visibility

| Option                         | What it changes                                  |
| ------------------------------ | ------------------------------------------------ |
| Map > Draw Fog                 | `fog_enable`, and `fog_override` as its opposite |
| Map > Draw Brush Models        | `r_drawbrushmodels`                              |
| Water > Draw Water             | `mat_drawwater`                                  |
| Water > Draw Water Fog         | `fog_enable_water_fog`                           |
| Water > Draw Water Particles   | Water particles                                  |
| Props > Draw Static Props      | `r_drawstaticprops`                              |
| Props > Draw Detail Props      | `r_drawdetailprops`                              |
| Props > Draw Overlay Fragments | `r_renderoverlayfragment`                        |

All are on by default. Some of these cvars may be restricted by the server or need `sv_cheats 1`.

## Viewmodels

| Option             | Choices                                                                 | Default |
| ------------------ | ----------------------------------------------------------------------- | ------- |
| Style              | Opaque, Transparent                                                     | Opaque  |
| Show Viewmodels    | On, off (TF2 setting)                                                   |         |
| Minimal Viewmodels | On, off (TF2 setting)                                                   |         |
| Flip Viewmodels    | On, off (TF2 setting). Only changes while spectating or not on a server |         |
| FOV                | Slider, 0-150 (TF2 setting)                                             |         |

Transparent viewmodels also change some graphics settings, including bloom, HDR, color correction and motion blur. With this style on, use the HUD's **Draw viewmodel (toggle)** bind to hide viewmodels. Hiding them another way can darken the screen.

# Sprays page

**Jump.**

## Spraypaint

| Option | Choices              | Default |
| ------ | -------------------- | ------- |
| Size   | Small, Medium, Large | Medium  |

Bind a key to `+jh_spraypaint` to spray, and one to `jh_spraypaintmenu` to pick its color in-game. It's blue until you pick another. The menu needs your slot keys bound to `jh_slot1` to `jh_slot10`.

Or bind a key to a single color: `+jh_spraypaint_rainbow`, or `+jh_spraypaint_<color>` with a standard color in lowercase, for example `bind t +jh_spraypaint_blue`. Add `FB` for a fullbright version (unlit, so it ignores the map's lighting) or `WH` for a wallhack version (also drawn through walls), for example `+jh_spraypaint_blueFB` or `+jh_spraypaint_rainbowWH`. The section lists them all. Click one to show it in the console, where you can copy it.

## Weapon Sprays

| Option          | Choices                          | Default |
| --------------- | -------------------------------- | ------- |
| Primary Spray   | Default, the sprays listed below | Default |
| Secondary Spray | Default, the sprays listed below | Default |
| Melee Spray     | Default, the sprays listed below | Default |

The sprays are Wood, WoodL, Concrete, DevBlu and DevRed, each with a fullbright (FB) and a wallhack (WH) version, plus WallhackLarge, Golly, GooseGang and GooseGangLg. The menu marks fullbright and wallhack sprays with a badge.

`/spray` (`sm_spray`) on Tempus servers sprays one of three decals, depending on the weapon you're holding. **Default** keeps that weapon's normal decal (a blue circle, the tools hint texture and the crouch rocket jump achievement icon). JumpHUD replaces those materials with the sprays you pick. Click **Apply Changes** to load them; on servers without `sv_cheats` they apply the next time you start the game. The Melee Spray also changes that achievement's icon in the achievements list, and replacing `tools/toolshint` causes errors when packing a map with Compile Pal, like the other tools textures (see the known issues in the [README](README.md) for a fix).

## Spray Binds

Lists an `sm_spray <name>` command for every spray, which you can use on Tempus servers. Click one to show it in the console, where you can copy it.

# Pause menu

## Menu buttons

The menu has the usual buttons (Servers, create a server, Items, Settings, Adv. Settings, HUD Settings, Disconnect and Quit). While you're in a game, small icon buttons let you mute a player, open your achievements, **Fix Visual Glitches**, **Reload HUD and Sound** and, in Casual Mode, call a vote. Hover over a button to see its name. Clicking **JumpHUD** shows the HUD's version in the console.

## Hotbar

The hotbar at the bottom of the screen appears while you're in a game in Jump Mode. Keys that stay lit are on. Hover over a key to see its name.

| Group     | Keys                                                                                                                                                                                 |
| --------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Speedos   | Show Soldier, Demo or Bar Speedos, Disable HUD Speedos, toggle the Tempus horizontal (H), vertical (V) or absolute (A) speedo, Disable Tempus Speedos                                |
| Utilities | Show Map Text Pop-Ups, Show Health Value, Show Ammo, Show Input Display, Toggle Tempus HUD, Enable Luxels, Enable Full Bright, Draw Clip Brushes, Toggle Show Triggers, Clear Sprays |
| Saves     | Save Current Location, Teleport to Saved Location, and the save and teleport slots (0-10 each)                                                                                       |

Notes:

- **Show Health Value** is off by default. Turning it on moves the ammo and uber meter beside it.
- **Show Map Text Pop-Ups** is turned back on each time you start the game.
- **Show Ammo** hides or shows the ammo. Ammo Style on the HUD page picks clip only or clip & reserve.
- The save and teleport slots also apply to the `jh_saveloc` and `jh_tele` binds and the [saveloc menu](CONFIG_GUIDE.md#in-game-menu-binds). They go back to slot 0 each time you start the game.
- Change how luxels and triggers look in [Texture Replacements](#texture-replacements).

# Binds

JumpHUD adds its own binds to TF2's keyboard settings (**Settings > Keyboard**). Input display, rocket firing speed timer, sticky arm timer, pipe timer and Mirror World only work if you use the binds under **REBIND (SKEYS, PIPETIMER, MIRROR WORLD)** at the top of the list.

You can also bind:

- **Movement:** null movement, CTap, crouch jump, JDS, TEB, jump bug, thirdperson and noclip
- **Timer:** restart run (press or hold), set start, toggle timer, save location, teleport, the saveloc and timer menus (toggle) and toggle the Tempus HUD
- **Utility:** bounce checks, toggle viewmodels, show triggers and the visuals menu (toggle)
- **Spraypaint and sprays:** spraypaint colors, the spraypaint menu (toggle), Tempus sprays and the spray menu (toggle)
- **Speedos:** toggle soldier, demo or bar speedos

See the [config guide](CONFIG_GUIDE.md) for commands and example configs. The full list is in `jumphud/scripts/kb_act.lst`.

# Options set outside the menu

## Files you can edit

The updater keeps your changes to these files. If you update by hand, back them up first. If you've used the updater, your `#user` folder is `tf/custom/#jumphud_config/cfg/#user/`.

| File or folder                               | What you can change                                                 |
| -------------------------------------------- | ------------------------------------------------------------------- |
| `cfg/#user/tempus_speedo.cfg`                | A Tempus speedo color or position that isn't in the menu            |
| `cfg/#user/thirdperson_camera.cfg`           | Thirdperson camera. Remove `//` from the start of a line to use it. |
| `cfg/#user/jump.cfg`, `cfg/#user/casual.cfg` | Settings and binds for each mode                                    |
| `cfg/#user/jump/`, `cfg/#user/casual/`       | Settings and binds for each class in each mode                      |
| `materials/speedo/colors/ranges/`            | [Dynamic color ranges](#changing-the-ranges)                        |

The class configs need some extra setup, which is covered in the [config guide](CONFIG_GUIDE.md).

The Tempus speedo's color and position are in [HUD Settings](#tempus-speedo). To use others, remove the `//` from these lines in `cfg/#user/tempus_speedo.cfg`:

- `sm_speedocustom 255 255 255` sets the color using red, green and blue values. The plugin's default is `255 50 50`.
- `sm_speedo_yoff 0.67` sets the height: `0` is the top of the screen, `0.5` is the middle and `1` is the bottom.
- `sm_speedo_xoff 0.4555` sets where its left edge is: `0` is the left of the screen and `1` is the right. `-1` centers it.

These apply when you use the Tempus speedo keys on the hotbar, when you switch to Jump Mode, and when you spawn in it if your class configs are set up. The Tempus HUD sometimes goes back to its normal color. Turning it off and on again usually fixes this.

## Console commands

These options aren't in the menu. Replace `<color>` with a standard color in lowercase, such as `cyan`.

| Command                                       | What it does                                            |
| --------------------------------------------- | ------------------------------------------------------- |
| `jh_toolsblack_default`, `jh_toolsblack_tile` | Changes only toolsblack                                 |
| `jh_toolswhite_default`, `jh_toolswhite_tile` | Changes only toolswhite                                 |
| `jh_speedorainbow`                            | Turns rainbow on or off for every speedo at once        |
| `jh_xhair_preset_itsame`                      | Applies a preset for the HUD crosshair                  |
| `jh_hud_preset_itsame`                        | Resets the HUD, then applies a preset for the whole HUD |

After using one of these commands, click **Apply Changes** in HUD Settings. `jh_speedorainbow` reloads the speedos for you. Restart the game after using either preset, as they change options that need a restart. The menu doesn't know about changes made with these commands, so it keeps showing your earlier picks.

# Resetting the HUD

To reset one speedo section, use its **Reset** button.

To reset everything else, click **Reset All** in HUD Settings, confirm, then restart the game. It resets every HUD option, but not:

- TF2's own settings in the menu: Closed Captions, Show Player Model, the scoreboard's mouse input and ping, the damage numbers' on/off, combining and damage color settings, Show, Minimal and Flip Viewmodels, viewmodel FOV, the TF2 crosshair's style, size and color, and the Visibility cvars (apart from Draw Water Particles)
- Files you've edited

To clear all your saved menu choices, close the game and delete `tf/cfg/jumphud/`. JumpHUD creates the folder again the next time you start the game. This doesn't reset normal TF2 settings or files you've edited inside the HUD folder. It can also fix problems after an update.
