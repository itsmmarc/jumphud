<a href="https://github.com/itsmmarc/jumphud"><img src="https://raw.githubusercontent.com/wiki/itsmmarc/jumphud/screenshots/logo.png"></a>

A Team Fortress 2 HUD packed with features designed for use on Tempus jump servers.

---

<a href="https://github.com/itsmmarc/jumphud/releases/latest"><img src="https://raw.githubusercontent.com/wiki/itsmmarc/jumphud/screenshots/downloadbutton.png"></a>
<a href="https://github.com/itsmmarc/jumphud/wiki/SHOWCASE"><img src="https://raw.githubusercontent.com/wiki/itsmmarc/jumphud/screenshots/screenshotsbutton.png"></a><br>
<a href="https://discord.gg/s6yJMGecMZ"><img src="https://raw.githubusercontent.com/wiki/itsmmarc/jumphud/screenshots/discord.png"></a>
<a href="https://ko-fi.com/itsmmarc"><img src="https://raw.githubusercontent.com/wiki/itsmmarc/jumphud/screenshots/kofi.png"></a>

---

## Installation

### With the Updater (recommended)

It installs JumpHUD, or updates it and keeps your configs and edits. It can also set up your keys needed for many of JumpHUD's features, matching your existing config. It keeps itself up to date, asks before it downloads, merges or replaces anything else, and always backs up your HUD and configs first.

1. Download [`jumphud-updater.zip`](https://github.com/itsmmarc/jumphud/releases/latest/download/jumphud-updater.zip) from the [latest release](https://github.com/itsmmarc/jumphud/releases/latest) and unzip it anywhere

2. **Windows:** double-click `update.bat`

      **Linux:** run `bash update.sh` in a terminal

To go back to your last backup, run `update.bat -Undo` or `bash update.sh --undo`.

### Manually

1. Download the [latest release](https://github.com/itsmmarc/jumphud/releases/latest)

2. Navigate to your Team Fortress 2 installation. The easiest way is to right click on the game in your Steam library and select `Manage > Browse local files`

3. If you're updating, back up your configs and delete the old `jumphud` folder

4. Unzip the download into `tf/custom` and check that the folder is named exactly `jumphud`

5. In the end, the folder structure should look like `Steam/steamapps/common/Team Fortress 2/tf/custom/jumphud/resource/`

6. If you didn't use the updater to set up your keys: to use input display, pipe timer, or mirror world, you must rebind your keys with the binds found at the top of TF2's keyboard settings. Check out the [config guide](https://github.com/itsmmarc/jumphud/wiki/config_guide) to see how to update your config to use these.

7. _**\[linux\]** if you didn't use the updater, install the fonts located in `resource/scheme/fonts/`_

8. If you experience issues after updating the HUD from a previous version, reset your HUD config by deleting the `jumphud` folder from `tf/cfg/`

## Tempus Map Loading Screen Images Add-On

For loading screen images for every map on Tempus, download [this addon](https://github.com/itsmmarc/jumphud-tempus-map-images). The updater can install it for you, and keeps it up to date.

<img src="https://github.com/itsmmarc/jumphud/wiki/screenshots/general/loading.png" width="600">

## Troubleshooting

#### When I click the _X_ button nothing happens.

Add `exec jh_setup` to `tf/cfg/autoexec.cfg` and restart the game. This is usually caused by clashes with another mod using the `valve.rc` file to run commands on startup.

#### _X_ is broken after updating the HUD.

Try deleting the `tf/cfg/jumphud/` folder. This stores your selected customizations and can sometimes break between updates.

_If you run into any other problems, please leave a message in the [Discord](https://discord.gg/s6yJMGecMZ)._

## Features

- Modular design allowing you to declutter or enable elements as you wish

- Fully customizable speedos with dynamic color ranges

<img src="https://github.com/itsmmarc/jumphud/wiki/screenshots/jump/speedo-settings.jpg" width="600">

- Bar speedos designed to assist in demoman airpogo

- In-game HUD Settings menu with a live preview of your changes

- Spraypaint binds with various colours and sizes, and custom textures for Tempus weapon sprays

- Bindable custom ingame menus for sprays, visual settings, saveloc management, and more

<img src="https://github.com/itsmmarc/jumphud/wiki/screenshots/jump/ingame-menus.png" width="600">

- Custom textures for triggers, luxels, and other tool textures

- Color customization options for rockets, stickybombs, damage indicators, & many other hud elements

- Many useful binds added to TF2's keyboard settings such as ctap, toggle thirdperson, and hold to restart run

- A hotbar on the pause menu for toggling speedos, visual settings, hud elements, managing save locations, and more

<img src="https://github.com/itsmmarc/jumphud/wiki/screenshots/jump/pause.jpg" width="600">

## Customization

Swap the HUD into Casual Mode by clicking the logo on the main menu

Click **HUD Settings** in the menu for options for speedos, fonts, crosshairs, shaders, sprays, and more.

Modify the Tempus speedo colour & position in HUD Settings > Speedos > Tempus Speedo

Check out the [config guide](https://github.com/itsmmarc/jumphud/wiki/config_guide) to see what else you can modify to take full advantage of JumpHUD

## Known Issues/Limitations:

Custom tool textures (triggers, toolsblack, & toolswhite) don't work on maps that pack these textures. You can check if the current map packs these textures using `mat_texture_list 1`, finding the texture, and checking its file path.  
After leaving a map using packed textures you must click the `Apply Changes` button in HUD Settings to reapply custom tool textures.

Mirror world does not flip the game's audio, damage indicators, or damage numbers.

Tempus HUD elements are stubborn and sometimes reset to their natural colour. Turning the Tempus HUD on and off usually fixes this.

Packing a map with CompilePal fails with the error `Inclusions require a FileLoader`. To fix this, exclude the HUD's folder:

1. In Compile Pal's `CONFIG` tab, select the preset you compile with, then the `PACK` process.
2. Click the `+` next to Parameters and add `Exclude Directory`.
3. Enter the path to jumphud, e.g. `C:\Program Files (x86)\Steam\steamapps\common\Team Fortress 2\tf\custom\jumphud`
4. If it still doesn't work, just move the `jumphud` folder out of `tf\custom` while compiling.

_If you run into any other problems, please leave a message in the [Discord](https://discord.gg/s6yJMGecMZ)._

## FAQ

#### How do I queue for casual/MVM?

Click on the JumpHUD logo icon to switch the hud into casual mode, you can switch back by clicking on the TF2 logo.

#### Why isn't the HUD's input display / pipe timer / mirror world working?

For input display, pipe timer, and mirror world, you must rebind your keys with the binds found at the top of the settings menu. Use the [updater](https://github.com/itsmmarc/jumphud/releases/latest/download/jumphud-updater.zip) which sets this up for you, or check out the [config guide](https://github.com/itsmmarc/jumphud/wiki/config_guide) to see how to manually update your config to use these.

---

## Credits

[m0rehud](https://github.com/Hypnootize/m0rehud)

[SUthrey & Pear's heighto and horizontal/vertical HUD speedos](https://github.com/bakapear/hudmods)

[Elandi's custom Tempus sprays](https://github.com/Elandi-rj/sprays)

[cuekie's HUD screenspace shaders](https://github.com/cueki/hud-screenspace-shaders)

[fishcrit's HUD input display](https://github.com/fishcrit/tf2-hud-inputdisplay)

[CosmosHUD's Casual & MvM Scoreboard Layouts](https://github.com/VermilionCosmos/CosmosHUD)

[200's Seamless Hexagon Force Field textures](https://tf2maps.net/downloads/seamless-hexagon-force-field-textures.2947/)
