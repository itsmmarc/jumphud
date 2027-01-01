# Updater

`updater/update.ps1` (started by `update.bat`) and `updater/update.sh` do the same steps in the same order. Change both together. `updater.drawio` is a flow chart of them (open it at app.diagrams.net): update it when the steps change.

## Each release

The updater depends on these:

1. `cfg/jh/core/version.cfg` says `Release-v<version>`, and the tag is `v<version>`. It downloads the player's version by that tag to see what they changed. Older releases have it in other files, listed in `Read-Version` / `read_version`. If two releases show the same version, add them to `Get-OldRelease` / `get_old_release`.
2. The HUD's zip is attached to the release, named `jumphud-v<version>.zip`, with one `jumphud` folder in it.
3. The files in `updater/` are attached as `jumphud-updater.zip`, in an `updater` folder. Updaters download this first to see if there's a newer one. That name must not start with `jumphud-v`.
4. The release isn't marked as a pre-release: the updater only installs the latest full release, unless it's started with `-PreRelease` / `--pre-release`.

## Updating the updater

Add 1 to `$UpdaterVersion` in `update.ps1` and `updater_version` in `update.sh` with every release that changes the updater. Before anything else, the updater downloads `jumphud-updater.zip` from the latest release. If that has a higher number, it does everything instead, and replaces the one that was started once it's done. So a new updater can go out without a new HUD release: replace `jumphud-updater.zip` on the latest one.

Version 3 and earlier only look in the HUD's zip, after the player agrees to download it. This one still does that too, for `-Zip` and if the first check doesn't work. An updater that's started with a zip doesn't ask to download the HUD again. The updater in v3.1.0-Pre-Release and earlier can't do this.

Updaters that players already have depend on these, so never change them:

- the repo's location, and the zip's name and folder (step 2 above)
- `info.vdf` in the HUD's folder, only once in the zip
- `updater/update.ps1` and `updater/update.sh` in the zip, with the version at the start of a line: `$UpdaterVersion = 1`, `updater_version=1`
- `jumphud-updater.zip`'s name, and the `updater` folder in it
- the options `-HandedOff -Tf -Zip -StartedFrom -OldZip -PreRelease` and `--handed-off --tf --zip --started-from --old-zip --pre-release`

## Pre-releases

1. `version.cfg` says `Release-v<version>-Pre-Release` (`-Pre-Release-2` for the next one), and the tag is the same without `Release-`. Never use the final version's number: updating to the final release would then compare the player's files with the wrong release.
2. Mark it as a pre-release on GitHub.
3. Add `tools/update-prerelease.bat` to `jumphud-updater.zip`, so testers can double-click it. On Linux they run `bash update.sh --pre-release`.

Both options install the newest release by publish date, so they also update testers to the final release. Before that release, set `version.cfg` back to `Release-v<version>`.

## Building the zips

    git archive --format=zip --prefix=jumphud/ -o jumphud-v<version>.zip HEAD
    git archive --format=zip -o jumphud-updater.zip HEAD updater       (not HEAD:updater, which gives update.sh Windows line ends)

## Other HUDs

A folder in `tf/custom` with `scripts/hudlayout.res` counts as another HUD, and the updater offers to move it to `tf/custom_backup`. `info.vdf` isn't used for this, as add-ons like the Tempus map images have one too. HUDs packed as a `.vpk` aren't found.

## Tempus map images

The updater offers the add-on if it isn't in `tf/custom` yet, and downloads the `main` branch of `itsmmarc/jumphud-tempus-map-images`. If it's there, the updater compares it with `main` by Git's file hashes and downloads only the files that are new or changed, without asking. If the player already has the latest release, it checks the images first and asks to update or install only them; saying no goes on to the question about reinstalling the HUD. Pushing to `main` is all it takes to release new images. `tools/`, `sound.cache` and Git checkouts are skipped, and files removed from `main` stay on the player's side. The images aren't backed up, as they're about 1 GB, so undo leaves them as they are.

## Configs from before v3.1.0

The updater looks for the old config names (`#jumpconfig.cfg`) if a `#user` file is missing or has no commands in it, in the HUD or in `#jumphud_config`. That way it also finds them if the player unzipped the new version by hand. Binds that the updater added itself don't count as commands, and stay above the old config's lines.

It looks in `tf/custom` first, then in `tf/jumphud_backups`. Updaters before version 3 missed the old configs if the player had unzipped the new version over an old one, so then only the backup has them. Only backups whose HUD folder has `cfg/#user` too are used: in the others, the old configs were moved properly, and a config that's empty now is one the player emptied. This only works if the `#user` files in a release have nothing but comments in them, so keep them that way.

## Keys

The updater reads the player's keys from `tf/cfg/config.cfg` and adds the HUD's versions to `#user/jump.cfg` and `#user/casual.cfg`. Keys that a class config binds to TF2's commands are added to `#user/jump/<class>.cfg` and `#user/casual/<class>.cfg` too. A new bind that replaces a TF2 command goes in `Get-HudCommand` / `hud_command`.

## Split files

If an update moves a file's contents to a new `<name>_base` file, and `<name>` loads it with `#base`, edits that can't be merged into `<name>` are merged into `<name>_base` instead. Other names aren't found, so stick to `_base` when splitting a file.

## Log

After an update, the list of the player's edits that were kept, merged or discarded is added to `jumphud_update_log.txt`, next to `update.bat` / `update.sh`. If that folder was in the old HUD and is gone, it goes in the new HUD's `updater/`. `Find-Added` / `find_added` skip it, so it isn't taken for a file the player added.

## Testing

Use a copy of a `tf` folder, never the real one: it only needs `gameinfo.txt`, `cfg/` and `custom/`.

    powershell -ExecutionPolicy Bypass -File updater/update.ps1 -Tf <copy> -Zip <new zip> -OldZip <old zip>
    bash updater/update.sh --tf <copy> --zip <new zip> --old-zip <old zip>

Without the zips it downloads from GitHub.
