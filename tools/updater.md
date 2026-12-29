# Updater

`updater/update.ps1` (started by `update.bat`) and `updater/update.sh` do the same steps in the same order. Change both together.

## Each release

The updater depends on these:

1. `cfg/jh/core/version.cfg` says `Release-v<version>`, and the tag is `v<version>`. It downloads the player's version by that tag to see what they changed. Older releases have it in other files, listed in `Read-Version` / `read_version`. If two releases show the same version, add them to `Get-OldRelease` / `get_old_release`.
2. The HUD's zip is attached to the release, named `jumphud-v<version>.zip`, with one `jumphud` folder in it.
3. The files in `updater/` are attached as `jumphud-updater.zip`. That name must not start with `jumphud-v`.
4. The release isn't a pre-release: the updater only installs the latest full release.

## Testing

Use a copy of a `tf` folder, never the real one: it only needs `gameinfo.txt`, `cfg/` and `custom/`.

    powershell -ExecutionPolicy Bypass -File updater/update.ps1 -Tf <copy> -Zip <new zip> -OldZip <old zip>
    bash updater/update.sh --tf <copy> --zip <new zip> --old-zip <old zip>

Without the zips it downloads from GitHub.
