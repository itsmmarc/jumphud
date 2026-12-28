# Guide for adjusting configs for JumpHUD

# CONFIG FILES

## #tempus_speedo_config.cfg

This file is executed when using the tempus speedo buttons on the pause menu (H, V, A). It applies the colour and vertical position picked in HUD Settings > Speedos > Tempus Speedo (`jh_tempusspeedo_apply`). It sends nothing for a color left on Default or a position you haven't changed. You can set an rgb colour or position that isn't in the menu here.

## #jumpconfig.cfg & #casualconfig.cfg

These files will be automatically executed when switching modes and on startup for the currently active mode.

## #jump_class_config/ & #casual_class_config/

These function like normal class config files except the files in `#jump_class_config/` & `#casual_class_config/` will only be executed while their respective mode is enabled. For these to function you must add the following aliases to their respective config files in `tf/cfg` (eg; add `jh_scout_config` to `tf/cfg/scout.cfg`)

- jh_scout_config
- jh_soldier_config
- jh_pyro_config
- jh_demo_config
- jh_heavy_config
- jh_engineer_config
- jh_medic_config
- jh_sniper_config
- jh_spy_config

`jh_tempusspeedo_apply` in each class's file in `#jump_class_config/` applies the Tempus speedo's colour and position when you spawn, and `jh_tempusspeedo_spawn` turns on the speedos picked for Auto enable speedos on spawn. If you have your own copies of these files, add both to them.

The rocket firing speed timer is turned on for Soldier and off for Demoman this way. Add `jh_rockettimer_on` or `jh_rockettimer_off` to a class's file in `#jump_class_config/` to change it. Without class configs it runs for every class.

The sticky arm timer is the other way around: on for Demoman and off for Soldier, with `jh_stickytimer_on` and `jh_stickytimer_off`. These also switch the sticky count's arming color.

If you keep your own copies of the class configs in another `tf/custom` folder, they replace the HUD's, so add these lines to both the Soldier and Demoman files. Otherwise the rocket firing speed timer also runs on Demoman's primary.

# BINDS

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

## soldier.cfg

```
jh_speedos_off
jh_speedo_s_toggle_on
hud_reloadscheme

bind q lastinv
bind mouse2 +jh_ctap
```

## demoman.cfg

```
jh_speedos_off
jh_bspeedos_toggle_on
hud_reloadscheme

bind q jh_lastinv
bind mouse2 +jh_attack2
```

## #casualconfig.cfg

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

## #jumpconfig.cfg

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
