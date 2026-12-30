# Updater

`updater/update.ps1` (started by `update.bat`) and `updater/update.sh` do the same steps in the same order. Change both together.

## Each release

The updater depends on these:

1. `cfg/jh/core/version.cfg` says `Release-v<version>`, and the tag is `v<version>`. It downloads the player's version by that tag to see what they changed. Older releases have it in other files, listed in `Read-Version` / `read_version`. If two releases show the same version, add them to `Get-OldRelease` / `get_old_release`.
2. The HUD's zip is attached to the release, named `jumphud-v<version>.zip`, with one `jumphud` folder in it.
3. The files in `updater/` are attached as `jumphud-updater.zip`. That name must not start with `jumphud-v`.
4. The release isn't marked as a pre-release: the updater only installs the latest full release, unless it's started with `-PreRelease` / `--pre-release`.

## Pre-releases

1. `version.cfg` says `Release-v<version>-Pre-Release` (`-Pre-Release-2` for the next one), and the tag is the same without `Release-`. Never use the final version's number: updating to the final release would then compare the player's files with the wrong release.
2. Mark it as a pre-release on GitHub.
3. Add `tools/update-prerelease.bat` to `jumphud-updater.zip`, so testers can double-click it. On Linux they run `bash update.sh --pre-release`.

Both options install the newest release by publish date, so they also update testers to the final release. Before that release, set `version.cfg` back to `Release-v<version>`.

## Building the zips

    git archive --format=zip --prefix=jumphud/ -o jumphud-v<version>.zip HEAD
    git archive --format=zip -o jumphud-updater.zip HEAD updater       (not HEAD:updater, which gives update.sh Windows line ends)

## Keys

The updater reads the player's keys from `tf/cfg/config.cfg` and adds the HUD's versions to `#user/jump.cfg` and `#user/casual.cfg`. A new bind that replaces a TF2 command goes in `Get-HudCommand` / `hud_command`.

## Testing

Use a copy of a `tf` folder, never the real one: it only needs `gameinfo.txt`, `cfg/` and `custom/`.

    powershell -ExecutionPolicy Bypass -File updater/update.ps1 -Tf <copy> -Zip <new zip> -OldZip <old zip>
    bash updater/update.sh --tf <copy> --zip <new zip> --old-zip <old zip>

Without the zips it downloads from GitHub.
