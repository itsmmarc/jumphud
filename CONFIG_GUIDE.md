# Guide for adjusting configs for JumpHUD

# CONFIG FILES

Everything you can edit is in one folder, `#user`. If you used the updater it's `tf/custom/#jumphud_config/cfg/#user/`, apart from the HUD so updates never touch it. If you installed the HUD by hand it's `tf/custom/jumphud/cfg/#user/`: back it up before updating. Your settings always run after the HUD's own, so yours win. The rest of `jumphud/cfg/` belongs to the HUD and is replaced when you update.

| File                      | When it runs                                                                  |
| ------------------------- | ----------------------------------------------------------------------------- |
| `jump.cfg`                | When you switch to Jump Mode, and when the game starts in it                  |
| `casual.cfg`              | When you switch to Casual Mode, and when the game starts in it                |
| `jump/<class>.cfg`        | When you spawn as that class in Jump Mode                                     |
| `casual/<class>.cfg`      | When you spawn as that class in Casual Mode                                   |
| `tempus_speedo.cfg`       | When you use the Tempus speedo buttons on the pause menu (H, V, A), when you switch to Jump Mode, and when you spawn in it |
| `thirdperson_camera.cfg`  | When you leave thirdperson using JumpHUD's binds. Changes show the next time you enter it |

## Class configs

The updater can set this up for you. To do it yourself, add the matching line to each of your normal class configs in `tf/cfg` (eg; add `jh_scout_config` to `tf/cfg/scout.cfg`). Create the file if you don't have it. If you use mastercomfig, use the files in `tf/cfg/overrides` instead.

| File               | Line                 |
| ------------------ | -------------------- |
| `scout.cfg`        | `jh_scout_config`    |
| `soldier.cfg`      | `jh_soldier_config`  |
| `pyro.cfg`         | `jh_pyro_config`     |
| `demoman.cfg`      | `jh_demo_config`     |
| `heavyweapons.cfg` | `jh_heavy_config`    |
| `engineer.cfg`     | `jh_engineer_config` |
| `medic.cfg`        | `jh_medic_config`    |
| `sniper.cfg`       | `jh_sniper_config`   |
| `spy.cfg`          | `jh_spy_config`      |

In Jump Mode these lines also apply the Tempus speedo's color and position, turn on the speedos picked for Auto enable speedos on spawn, and choose the timers for your class. Switching to Jump Mode applies the Tempus speedo's settings and turns on the picked speedos too, even without class configs.

## Timers per class

With the class configs set up, the rocket firing speed timer is on for Soldier and off for every other class. To change that, add `jh_rockettimer_on` or `jh_rockettimer_off` to a class's file in `#user/jump/`. Without class configs it runs for every class.

The sticky arm timer and pipe timer only show for Demoman. Turn them on or off in HUD Settings.

## Tempus speedo

`tempus_speedo.cfg` is for an rgb color or a position that isn't in HUD Settings > Speedos > Tempus Speedo. It replaces the one picked in the menu.

# BINDS

The updater can set up the movement, attack and weapon slot binds for you, on the keys you already use. It adds them to `jump.cfg` and `casual.cfg`. If your class configs bind those keys to TF2's commands, it adds JumpHUD's to the matching files in `#user/jump/` and `#user/casual/` too, as those run last.

A full list of the binds added to the settings menu can be seen in `jumphud/scripts/kb_act.lst`

## SKeys Binds

Use the following aliases to bind your movement & attack keys for skeys to function. _Due to limitations with TF2's code `+jh_jump` will not cancel taunts (eg; exiting conga)._

- +jh_attack // Attack
- +jh_attack2 // Secondary Attack
- +jh_forward // Move Forward
- +jh_back // Move Backward
- +jh_moveleft // Move Left
- +jh_moveright // Move Right
- +jh_jump // Jump
- +jh_duck // Duck
- +jh_ctap // CTap

## Rocket Firing Speed Timer, Sticky Arm Timer & Pipe Timer Binds

Use the following aliases to bind your attack & weapon slot keys for the rocket firing speed timer, sticky arm timer and pipe timer to function. _Due to limitations with TF2's code `jh_lastinv` will not exit the taunt/disguise menus._

- +jh_attack // Attack
- jh_slot1 // Equip Primary
- jh_slot2 // Equip Secondary
- jh_slot3 // Equip Melee
- jh_lastinv // Equip Last Used Weapon

## Save Location Binds

The following binds are updated to use the currently selected save location slot from the pause menu.

- jh_saveloc // Save Location
- jh_tele // Teleport to Saved Location

## In-Game Menu Binds

Menus you use with your slot keys, without opening the pause menu. They work in Jump Mode on servers with `sv_cheats 1`, such as Tempus. Bind a key to each one you want:

- jh_savelocmenu // Save, teleport and change slots
- jh_visualsmenu // Triggers, fullbright, clip brushes, luxels, map text, viewmodels, fog, water, props and brush models
- jh_spraymenu // Tempus sprays
- jh_spraypaintmenu // Color of `+jh_spraypaint`
- jh_timermenu // Tempus timer, noclip and bounce checks
- jh_speedomenu // Move the Tempus speedo

The same key closes the menu. Only one is open at a time, so opening another closes the first.

Then bind your slot keys to these. They work as normal while the menus are closed.

- jh_slot1 to jh_slot9 // Slots 1 to 9
- jh_slot10 // Slot 0

| Key | Saveloc                                | Visuals         | Spray        | Spraypaint    | Timer             | Speedo Position |
| --- | -------------------------------------- | --------------- | ------------ | ------------- | ----------------- | --------------- |
| 1   | Save to the selected save slot         | Toggle triggers | Wood         | Color         | Set start         | Step size       |
| 2   | Next save slot                         | Fullbright      | WoodL        | Color         | Clear start       | Center          |
| 3   | Previous save slot                     | Clip brushes    | Concrete     | Color         | Reset             | Reset           |
| 4   | Teleport to the selected teleport slot | Luxels          | Dev Blu      | Color         | Toggle timer      |                 |
| 5   | Next teleport slot                     | Map text        | Dev Red      | Color         | Noclip            |                 |
| 6   | Previous teleport slot                 | Viewmodels      | Fullbright   | Fullbright    | Toggle Tempus HUD |                 |
| 7   |                                        |                 | Wallhack     | Wallhack      | Bounce check      |                 |
| 8   |                                        |                 | Clear sprays | Previous page | Bounce check 2    |                 |
| 9   |                                        |                 |              | Next page     |                   |                 |
| 0   | Close                                  | Close           | Close        | Close         | Close             | Close           |

The bounce checks close the Timer menu, since they open their own menu in the same place.

Opening the Speedo Position menu turns on the Tempus speedo. While it's open, your movement keys move the Tempus speedo instead of you: forward and back for up and down, left and right for sideways. They need to be bound to `+jh_forward`, `+jh_back`, `+jh_moveleft` and `+jh_moveright` (or the null movement ones). Step size switches between 0.01 and 0.10 of the screen for each press, Center centers it horizontally, and Reset puts it back to the Tempus default. The position is saved. You can also open this menu with Move Speedo in HUD Settings > Speedos > Tempus Speedo. The speedo's background moves when you close the menu.

In the Spray menu, Fullbright and Wallhack change which version of each spray you use. Turning one on turns the other off, and both are off each time you start the game.

The Spraypaint menu picks what `+jh_spraypaint` sprays: one of 20 colors over four pages, with Fullbright or Wallhack if you turn one on. The strip next to its title is the picked color. Your pick is saved for the next time you start the game. The binds for a single color, such as `+jh_spraypaint_red`, don't change.

The Saveloc menu uses the same slots (0-10) as the pause menu, `jh_saveloc` and `jh_tele`. The pause menu shows a slot you picked here after the HUD next reloads.

## Other Useful Binds

- +jh_tphold // Thirdperson (Hold)
- jh_tptoggle // Thirdperson (Toggle)
- toggle_duck // Crouch (Toggle)

## Enabling/Disabling Speedos

The following aliases can be used to toggle speedos on & off. They all require hud_reloadscheme afterwards to apply the changes.

**Toggle Soldier Speedos**

- jh_speedo_s_toggle
- jh_speedo_s_toggle_on
- jh_speedo_s_toggle_off

**Toggle Demo Speedos**

- jh_speedo_d_toggle

**Toggle Bar Speedos**

- jh_bspeedos_toggle

**Toggle SKeys**

- jh_skeys_toggle

**Disable All Speedos**

- jh_speedos_off

# Example Configs

## #user/jump/soldier.cfg

```
jh_speedos_off
jh_speedo_s_toggle_on
hud_reloadscheme

bind q lastinv
bind mouse2 +jh_ctap
```

## #user/jump/demoman.cfg

```
jh_speedos_off
jh_bspeedos_toggle_on
hud_reloadscheme

bind q jh_lastinv
bind mouse2 +jh_attack2
```

## #user/casual.cfg

```
bind mouse1 +attack
bind mouse2 +attack2
bind w +forward
bind a +moveleft
bind s +back
bind d +moveright
bind space +jump
bind ctrl +duck
bind 1 slot1
bind 2 slot2
bind 3 slot3
bind q lastinv
bind r +reload
bind b lastdisguise
```

## #user/jump.cfg

```
bind mouse1 +jh_attack
bind mouse2 +jh_attack2
bind w +jh_forward
bind a +jh_moveleft
bind s +jh_back
bind d +jh_moveright
bind space +jh_jump
bind ctrl +jh_duck
bind 1 jh_slot1
bind 2 jh_slot2
bind 3 jh_slot3
bind q jh_lastinv
bind r sm_restart
bind b sm_bcheck
```
