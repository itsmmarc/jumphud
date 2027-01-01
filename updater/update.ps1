# JumpHUD installer and updater for Windows. Start it by double-clicking update.bat. update.sh does the same on Linux.
#
# First it checks for a newer updater. If there is one, that one does everything instead.
# What it does then, asking before it downloads, merges or replaces anything:
#   1. finds Team Fortress 2
#   2. downloads the latest release
#   3. downloads the release you have and compares your JumpHUD with it, to find what you changed
#   4. merges your changes into the latest release
#   5. asks to move other HUDs in tf/custom to tf/custom_backup, as they clash with JumpHUD
#   6. makes a backup
#   7. moves your configs to tf/custom/#jumphud_config, where updates never touch them
#   8. replaces the HUD
#   9. fixes saved settings that use old file names
#  10. adds a line to your class configs, so your JumpHUD class configs run
#  11. sets up your keys for the input display, timers and mirror world
#  12. offers the add-on with loading screen images for Tempus maps, or updates it if you have it
#  13. saves a list of your edits that were kept, merged or discarded to jumphud_update_log.txt, next to this file
#
# If you already have the latest release, it offers to do only step 12 first.
# Nothing in your Team Fortress 2 folder changes before step 6. To go back to your last backup: update.bat -Undo

param(
    [switch]$Undo,          # restore the last backup
    [string]$Tf,            # the "Team Fortress 2\tf" folder, if it can't be found
    [switch]$PreRelease,    # install the newest release even if it's a pre-release, for testing
    [string]$Zip,           # install this JumpHUD zip instead of downloading the latest
    [string]$OldZip,        # the zip of the version you have, instead of downloading it
    [string]$StartedFrom,   # set by update.bat
    [switch]$HandedOff      # set by an older updater that started this one
)
$UpdaterVersion = 4         # add 1 with every change to the updater, here and in update.sh. Older updaters look for this line
$ErrorActionPreference = "Stop"
$ProgressPreference = "SilentlyContinue"    # downloads are much slower with the progress bar
[Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12
Add-Type -AssemblyName System.IO.Compression.FileSystem

$Repo = "https://api.github.com/repos/itsmmarc/jumphud/releases"
$MapImages = "itsmmarc/jumphud-tempus-map-images"        # the add-on with loading screen images
$Classes = [ordered]@{ scout = "scout"; soldier = "soldier"; pyro = "pyro"; demoman = "demo"; heavyweapons = "heavy"
                       engineer = "engineer"; medic = "medic"; sniper = "sniper"; spy = "spy" }     # file name = name in jh_<name>_config
$TextFiles = ".cfg", ".res", ".txt", ".vmt", ".vdf", ".rc", ".lst", ".md"
$Work = Join-Path $env:LOCALAPPDATA "jumphud_updater_files"    # downloads go here, not in the temp folder, as cleaners delete files with old dates from it
$HandOff = "${Work}_new"                                # a newer updater runs from here
$Latin1 = [Text.Encoding]::GetEncoding(28591)           # reads and writes every character unchanged
$LogName = "jumphud_update_log.txt"


# ---- Helpers ---------------------------------------------------------------------------------------------------------

function Title($text) { Write-Host "`n== $text" -ForegroundColor Cyan }
function Ask($question) {
    while ($true) {
        $answer = Read-Host "$question [y/n]"
        if ($null -eq $answer) { throw "No answer." }
        if ($answer -match '^\s*(y|yes)\s*$') { return $true }
        if ($answer -match '^\s*(n|no)\s*$') { return $false }
    }
}
class StopUpdate : Exception { StopUpdate([string]$m) : base($m) {} }
function Stop-Here($why) { throw [StopUpdate]::new($why) }

function Read-Text($path) { [IO.File]::ReadAllText($path, $Latin1) }
function Write-Text($path, $text) {
    New-Item -ItemType Directory -Force (Split-Path $path) | Out-Null
    [IO.File]::WriteAllText($path, $text, $Latin1)
}
function Copy-To($from, $to) {
    New-Item -ItemType Directory -Force (Split-Path $to) | Out-Null
    Copy-Item -LiteralPath $from -Destination $to -Recurse -Force
}
function Is-Text($path) { $TextFiles -contains [IO.Path]::GetExtension($path).ToLower() }
function Same-File($a, $b) {
    if (Is-Text $a) { return (Read-Text $a).Replace("`r", "") -ceq (Read-Text $b).Replace("`r", "") }
    if ((Get-Item -LiteralPath $a).Length -ne (Get-Item -LiteralPath $b).Length) { return $false }
    return (Get-FileHash -LiteralPath $a).Hash -eq (Get-FileHash -LiteralPath $b).Hash
}
# Every file in a folder, as paths inside it: cfg/valve.rc
function List-Files($folder) {
    if (Test-Path -LiteralPath $folder) {
        $start = (Get-Item -LiteralPath $folder).FullName.TrimEnd("\").Length + 1
        Get-ChildItem -LiteralPath $folder -Recurse -File -Force | ForEach-Object { $_.FullName.Substring($start).Replace("\", "/") }
    }
}
function Show-List($items) {
    $items | Select-Object -First 20 | ForEach-Object { Write-Host "    $_" }
    if ($items.Count -gt 20) { Write-Host "    ... and $($items.Count - 20) more" }
}
function Download($url, $to) {
    Write-Host "  Downloading $url"
    Invoke-WebRequest $url -OutFile $to -UseBasicParsing
}
# Unzips a release and returns the jumphud folder in it
function Unzip($zipFile, $name) {
    $folder = Join-Path $Work $name
    [IO.Compression.ZipFile]::ExtractToDirectory((Resolve-Path -LiteralPath $zipFile).Path, $folder)
    $info = Get-ChildItem -LiteralPath $folder -Recurse -Filter info.vdf | Select-Object -First 1
    if (-not $info) { Stop-Here "$zipFile isn't a JumpHUD zip." }
    return $info.DirectoryName
}
# The tag of the newest release, pre-releases included. GitHub's "latest" leaves them out
function Get-NewestTag {
    $releases = Invoke-RestMethod "${Repo}?per_page=10" -UseBasicParsing
    return ($releases | Sort-Object { [datetime]$_.published_at } | Select-Object -Last 1).tag_name
}
function Get-Release($path) {
    $release = Invoke-RestMethod "$Repo/$path" -UseBasicParsing
    $asset = $release.assets | Where-Object { $_.name -match '^jumphud-v.*\.zip$' } | Select-Object -First 1
    $url = if ($asset) { $asset.browser_download_url } else { "https://github.com/itsmmarc/jumphud/archive/refs/tags/$($release.tag_name).zip" }     # the first release has no zip of its own
    return @{ Tag = $release.tag_name; Url = $url }
}
# The version is in a file that has had four names, and in the main menu's Version button before v3.0.0: 2.5.0-Pre-Release-3
function Read-Version($hud) {
    foreach ($file in "cfg/jh/core/version.cfg", "cfg/jh_versioninfo.cfg", "cfg/jumphud_versioninfo.cfg", "cfg/jumphudversioninfo.cfg", "resource/gamemenu.res") {
        if ((Test-Path -LiteralPath "$hud/$file") -and (Read-Text "$hud/$file") -match '(?i)(?:Release-v|"label"\s+"jumphud v?)(\d[\d.]*(?:[ -]+Pre-Release(?:[ -]\d+)?)?)') {
            return $Matches[1] -replace '[ -]+', '-'
        }
    }
}
# The HUD's folder in tf/custom. Early releases unzipped to a folder like jumphud-v2.1.2
function Find-HudFolder {
    if (Test-Path -LiteralPath "$Tf/custom/jumphud") { return "jumphud" }
    foreach ($folder in Get-CustomFolders) { if ($folder -match '^jumphud' -and (Read-Version "$Tf/custom/$folder")) { return $folder } }
    return "jumphud"
}


# ---- Backup and undo -------------------------------------------------------------------------------------------------
# A backup is a folder with the files as they were, and items.txt, which lists what the update touched:
#   old custom/jumphud      it was there before, so undo puts it back
#   new cfg/scout.cfg       it wasn't there before, so undo removes it
#   moved custom/otherhud|custom_backup/otherhud        it was moved, so undo moves it back

function Backup-Item($path) {
    $exists = Test-Path -LiteralPath "$Tf/$path"
    if ($exists) { Copy-To "$Tf/$path" "$Backup/$path" }
    Add-Content -LiteralPath "$Backup/items.txt" "$(if ($exists) { 'old' } else { 'new' }) $path"
}
function Restore-Backup($from) {
    $undone = "$from/before_undo"       # what undo replaces is kept too
    foreach ($line in Get-Content -LiteralPath "$from/items.txt") {
        $kind, $path = $line -split " ", 2
        if ($kind -eq "moved") {
            $path, $movedTo = $path -split "\|", 2
            if (-not (Test-Path -LiteralPath "$Tf/$movedTo")) { continue }       # the player has already moved it
        }
        if (Test-Path -LiteralPath "$Tf/$path") {
            New-Item -ItemType Directory -Force (Split-Path "$undone/$path") | Out-Null
            Move-Item -LiteralPath "$Tf/$path" -Destination "$undone/$path" -Force
        }
        if ($kind -eq "old") { Copy-To "$from/$path" "$Tf/$path" }
        if ($kind -eq "moved") { Move-Item -LiteralPath "$Tf/$movedTo" -Destination "$Tf/$path" }
    }
    Rename-Item -LiteralPath "$from/items.txt" "items_undone.txt"
}


# ---- Steps -----------------------------------------------------------------------------------------------------------

function Find-Tf {
    $found = @()
    if ($StartedFrom) { $found += Join-Path $StartedFrom "..\..\.." }      # this updater is inside tf/custom/jumphud/updater
    $steam = (Get-ItemProperty "HKCU:\Software\Valve\Steam" -ErrorAction SilentlyContinue).SteamPath
    if ($steam) {
        $libraries = @($steam)
        $list = "$steam/steamapps/libraryfolders.vdf"
        if (Test-Path -LiteralPath $list) {
            $libraries += [regex]::Matches((Get-Content -LiteralPath $list -Raw -Encoding UTF8), '"path"\s+"([^"]+)"') | ForEach-Object { $_.Groups[1].Value.Replace("\\", "\") }
        }
        $found += $libraries | ForEach-Object { "$_/steamapps/common/Team Fortress 2/tf" }
    }
    foreach ($folder in $found) {
        if (Test-Path -LiteralPath "$folder/gameinfo.txt") {
            $folder = (Resolve-Path -LiteralPath $folder).Path
            if (Ask "Found Team Fortress 2 at $folder. Is this right?") { return $folder }
            break
        }
    }
    while ($true) {
        $folder = (Read-Host "Paste the path of your 'Team Fortress 2\tf' folder").Trim('" ')
        if (Test-Path -LiteralPath "$folder/gameinfo.txt") { return (Resolve-Path -LiteralPath $folder).Path }
        if (Test-Path -LiteralPath "$folder/tf/gameinfo.txt") { return (Resolve-Path -LiteralPath "$folder/tf").Path }
        Write-Host "  Team Fortress 2 isn't there."
    }
}

function Wait-ForGameToClose {
    $game = Split-Path $Tf
    while (Get-Process tf_win64, tf, hl2 -ErrorAction SilentlyContinue | Where-Object { -not $_.Path -or $_.Path.StartsWith($game, "OrdinalIgnoreCase") }) {
        Read-Host "Team Fortress 2 is running. Close it, then press Enter" | Out-Null
    }
}

# Unzips the release the player has. Some releases show another one's version number: then the closest one is used
function Get-OldRelease($version) {
    if ($OldZip) { return Unzip $OldZip "old" }
    $tags = switch ($version) {
        "3.0.2" { "v3.0.2-fix", "v3.0.2" }
        "2.5.1" { "v2.5.1", "v2.5.2-Pre-Release" }
        "2.0.1" { "v2.0.0" }
        "1.0"   { "v1.0.0" }
        default { "v$version" }
    }
    $best = $null; $fewest = [int]::MaxValue
    foreach ($tag in $tags) {
        try {
            Download (Get-Release "tags/$tag").Url "$Work/$tag.zip"
            $folder = Unzip "$Work/$tag.zip" "old_$tag"
        } catch { Write-Host "  Couldn't get ${tag}: $($_.Exception.Message)"; continue }
        $different = @(Find-Edited $folder).Count
        if ($different -lt $fewest) { $best = $folder; $fewest = $different }
    }
    return $best
}

# Player configs are handled apart from the HUD's files
function Is-PlayerConfig($file) { $file -match '^cfg/(#user/|USER_(jump|casual)config\.cfg|speedocolour\.cfg|#(jump|casual)config\.cfg|#(jump|casual)_class_config/|#tempus_speedo_config\.cfg|#thirdperson_camera\.cfg)' }
# The game makes the .cache files (sound/sound.cache) itself
# The updater replaces its own files, so those aren't the player's edits
function Find-Edited($old) {
    List-Files $old | Where-Object { -not (Is-PlayerConfig $_) -and $_ -notmatch '\.cache$|^updater/update\.' -and (Test-Path -LiteralPath "$Hud/$_") -and -not (Same-File "$old/$_" "$Hud/$_") }
}
function Find-Added($old) {
    List-Files $Hud | Where-Object { -not (Is-PlayerConfig $_) -and $_ -notmatch "\.cache$|^\.git|^tools/|^updater/$LogName" -and -not (Test-Path -LiteralPath "$old/$_") }
}

function Find-Git {
    $git = Get-Command git -ErrorAction SilentlyContinue
    if ($git) { return $git.Source }
    foreach ($path in "$env:ProgramFiles\Git\cmd\git.exe", "$env:LOCALAPPDATA\Programs\Git\cmd\git.exe") { if (Test-Path $path) { return $path } }
}
function Get-Git {
    $git = Find-Git
    if ($git) { return $git }
    Write-Host "Merging requires Git to combine two versions of a file."
    if (-not (Get-Command winget -ErrorAction SilentlyContinue)) {
        Write-Host "  To use it, install it from https://git-scm.com/downloads."
        Read-Host "Press Enter once it's installed, or to go on without it" | Out-Null
    } elseif (Ask "Install Git?") {
        winget install --id Git.Git -e --source winget | Out-Host
    }
    return Find-Git
}

# Some updates move a file's contents to a new <name>_base file, which the old one now loads with #base. Returns that file, if there is one
function Find-MovedTo($file, $old, $new) {
    $base = $file -replace '(\.\w+)$', '_base$1'
    if ((Test-Path -LiteralPath "$new/$base") -and -not (Test-Path -LiteralPath "$old/$base") -and (Read-Text "$new/$file") -match "(?i)#base[^\r\n]*$([regex]::Escape((Split-Path $base -Leaf)))") { return $base }
}
# Puts the player's edits to a file into the new release's $to. Returns whether it worked
function Merge-File($git, $file, $to, $old, $new) {
    $parts = @{ yours = "$Hud/$file"; old = "$old/$file"; new = "$new/$to" }
    foreach ($name in $parts.Keys) { Write-Text "$Work/merge/$name" (Read-Text $parts[$name]).Replace("`r", "") }
    & $git merge-file "$Work/merge/yours" "$Work/merge/old" "$Work/merge/new" 2>$null | Out-Null
    if ($LASTEXITCODE -ne 0) { return $false }
    Write-Text "$new/$to" (Read-Text "$Work/merge/yours").Replace("`n", "`r`n")
    return $true
}

# Puts the player's edits into the new release. What can't be merged is added to $Redo, and the new release's file is used
function Merge-Edits($edited, $old, $new) {
    $git = $null; $asked = $false
    foreach ($file in $edited) {
        if (-not (Test-Path -LiteralPath "$new/$file")) { $Redo.Add("$file (this version doesn't have this file)"); continue }
        if (Same-File "$Hud/$file" "$new/$file") { $Kept.Add("$file (the new version has the same edits)"); continue }
        if (Same-File "$old/$file" "$new/$file") {      # the update didn't change it, so the player's file is fine as it is
            Copy-Item -LiteralPath "$Hud/$file" "$new/$file" -Force; $Kept.Add($file); Write-Host "  Kept    $file"; continue
        }
        if (-not (Is-Text $file)) { $Redo.Add("$file (can't be merged)"); continue }
        if (-not $asked) { $git = Get-Git; $asked = $true }
        if (-not $git) { $Redo.Add("$file (not merged, as Git isn't installed)"); continue }
        if (Merge-File $git $file $file $old $new) { $Merged.Add($file); Write-Host "  Merged  $file"; continue }
        $base = Find-MovedTo $file $old $new
        if ($base -and (Merge-File $git $file $base $old $new)) {
            $Merged.Add("$file (now in $(Split-Path $base -Leaf))"); Write-Host "  Merged  $file (now in $(Split-Path $base -Leaf))"
        } else { $Redo.Add("$file (you and the update changed the same lines)") }
    }
    if ($Redo.Count) {
        Write-Host "These edits couldn't be merged, so the new version's files will be used. Your files will be in the backup:" -ForegroundColor Yellow
        $Redo | ForEach-Object { Write-Host "    $_" }
    }
}

# Lists what happened to the player's edits in a file next to update.bat. The update is done by then, so if it can't be saved, that's all that's lost
function Save-Log($from, $to, $configs, $searched) {
    $lines = @("== $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss'): $from to $to", "Backup: $($Backup.Replace("/", "\"))")
    if (-not $searched) { $lines += "", "Your edits to the HUD's files weren't looked for, so any you made were discarded. Your whole old HUD is in the backup." }
    $lists = [ordered]@{ "Kept: your configs, in tf/custom/#jumphud_config/cfg/#user" = $configs }
    if ($searched) { $lists += [ordered]@{ "Kept: your edits and added files" = $Kept; "Merged with the new version" = $Merged; "Discarded, but still in the backup" = $Redo } }
    foreach ($name in $lists.Keys) {
        $lines += "", "$name ($($lists[$name].Count))"
        $lines += $lists[$name] | ForEach-Object { "    $_" }
    }
    $folder = if ($StartedFrom) { $StartedFrom } else { $PSScriptRoot }
    if (-not (Test-Path -LiteralPath $folder)) { $folder = "$Tf/custom/jumphud/updater" }       # it was in the old HUD
    $log = [IO.Path]::GetFullPath("$folder/$LogName")
    try {
        New-Item -ItemType Directory -Force (Split-Path $log) | Out-Null
        Add-Content -LiteralPath $log ($lines + "") -Encoding UTF8
        Write-Host "Your edits:    $log"
    } catch { Write-Host "Couldn't save the list of your edits to ${log}: $($_.Exception.Message)" -ForegroundColor Yellow }
}

# Other HUDs in tf/custom. Every full HUD has a hudlayout.res, and add-ons and mods don't
function Find-OtherHuds($hudFolder) {
    Get-CustomFolders | Where-Object { $_ -notin $hudFolder, "jumphud", "#jumphud_config" -and (Test-Path -LiteralPath "$Tf/custom/$_/scripts/hudlayout.res") }
}
function Move-OtherHuds {
    New-Item -ItemType Directory -Force "$Tf/custom_backup" | Out-Null
    foreach ($name in $MoveHuds) {
        $to = "custom_backup/$name"
        if (Test-Path -LiteralPath "$Tf/$to") { $to += "_$(Split-Path $Backup -Leaf)" }       # there's one from before
        Move-Item -LiteralPath "$Tf/custom/$name" -Destination "$Tf/$to"
        Add-Content -LiteralPath "$Backup/items.txt" "moved custom/$name|$to"
        Write-Host "  Moved tf/custom/$name to tf/$to"
    }
}

# The folders and mods in tf/custom, in the order the game reads them: the first one with a file wins.
# HUDs that are about to be moved away don't count
function Get-CustomFolders {
    $names = [string[]]@(Get-ChildItem -LiteralPath "$Tf/custom" | Where-Object { $_.PSIsContainer -or $_.Extension -eq ".vpk" } | ForEach-Object Name | Where-Object { $_ -notin $MoveHuds })
    [Array]::Sort($names, [StringComparer]::OrdinalIgnoreCase)
    return $names
}

# What each #user file was called before v3.1.0, and before v2.5.0
function Old-Names($file) {
    switch -Regex ($file) {
        '^(jump|casual)\.cfg$'       { return "#$($Matches[1])config.cfg", "USER_$($Matches[1])config.cfg" }
        '^(jump|casual)/(.+)$'       { return "#$($Matches[1])_class_config/$($Matches[2])" }
        '^tempus_speedo\.cfg$'       { return "#tempus_speedo_config.cfg", "speedocolour.cfg" }
        '^thirdperson_camera\.cfg$'  { return "#thirdperson_camera.cfg" }
    }
}
# Takes the HUD's own lines out of a config from before v3.1.0. The HUD runs them itself now
function Remove-HudLines($text, $file) {
    $hudLines = '^echo "executing (#|USER_)', '^exec (jh|jumphud)_skeys_', '^exec jumphud/jh_mirrorkeys', '^alias "?jh_\w+_config"?\s+"?exec #',
                '^jh_tempusspeedo_(apply|spawn)\b'
    if ($file -eq "jump.cfg") { $hudLines += '^tf_use_match_hud 0\s*$' }
    if ($file -eq "casual.cfg") { $hudLines += '^tf_use_match_hud 1\s*$' }
    if ($file -eq "jump/soldier.cfg") { $hudLines += '^jh_rockettimer_on\s*$', '^jh_stickytimer_off\s*$' }
    if ($file -eq "jump/demoman.cfg") { $hudLines += '^jh_rockettimer_off\s*$', '^jh_stickytimer_on\s*$' }
    $text = $text.Replace("`r", "") -replace '(?m)^//=+\n//\s*CLASS SPECIFIC.*\n//=+\n', ''
    $lines = $text.TrimEnd().Split("`n") | Where-Object { $line = $_.Trim(); -not ($hudLines | Where-Object { $line -match $_ }) }
    return ($lines -join "`n").Trim() + "`n"
}
function Has-Commands($text) { [bool]($text.Split("`n") | Where-Object { $_.Trim() -and $_.Trim() -notmatch '^//' }) }
# The binds Add-Binds put in a config. They don't count as the player's own commands
$AddedBinds = '(?m)^// Added by the JumpHUD updater\r?\n(?:bind "[^"\r\n]+" "(?:\+?jh_\w+|\+jump|lastinv)"(?:\r?\n|\z))*'
function Has-OwnCommands($path) { (Test-Path -LiteralPath $path) -and (Has-Commands ((Read-Text $path) -replace $AddedBinds, '')) }
# The settings that came with the Tempus speedo config before v3.1.0
function Is-OldDefault($text, $file) {
    if ($file -ne "tempus_speedo.cfg") { return $false }
    return -not ($text.Split("`n") | Where-Object { $_.Trim() -and $_.Trim() -notmatch '^//|^sm_speedocustom 255 255 255;?\s*(//.*)?$|^sm_speedo_yoff 0\.55\s*(//.*)?$' })
}

# HUD folders in the backups that have both #user and the old configs, newest first. That's a new version unzipped over
# an old one. Updaters before version 3 missed the old configs then, so the backup is the only place that has them
function Find-MissedConfigs {
    Get-ChildItem -LiteralPath "$Tf/jumphud_backups" -Directory -ErrorAction SilentlyContinue | Sort-Object Name -Descending | ForEach-Object {
        Get-ChildItem -LiteralPath "$($_.FullName)/custom" -Directory -ErrorAction SilentlyContinue | Where-Object { $_.Name -ne "#jumphud_config" -and (Test-Path -LiteralPath "$($_.FullName)/cfg/#user") } | ForEach-Object FullName
    }
}
# Finds the player's version of each config: file in #user = its text. Configs they never changed aren't in it.
# A new version unzipped by hand comes with #user files that have no commands, so then the old configs still count
function Find-PlayerConfigs($files, $old, $new) {
    $mine = [ordered]@{}
    $custom = @(Get-CustomFolders | ForEach-Object { "$Tf/custom/$_" })
    $missed = @(Find-MissedConfigs)
    foreach ($file in $files) {
        $current = "$Hud/cfg/#user/$file"
        if (Test-Path -LiteralPath $current) {
            $same = @($old, $new) | Where-Object { $_ -and (Test-Path -LiteralPath "$_/cfg/#user/$file") -and (Same-File "$_/cfg/#user/$file" $current) }
            if (-not $same) { $mine[$file] = Read-Text $current }
            if (Has-Commands (Read-Text $current)) { continue }
        }
        $path = foreach ($folders in $custom, $missed) { foreach ($name in Old-Names $file) { foreach ($folder in $folders) { "$folder/cfg/$name" } } }
        $path = $path | Where-Object { Test-Path -LiteralPath $_ -PathType Leaf } | Select-Object -First 1
        if (-not $path) { continue }
        $text = Remove-HudLines (Read-Text $path) $file
        if ((Has-Commands $text) -and -not (Is-OldDefault $text $file)) { $mine[$file] = $text.Replace("`n", "`r`n") }
    }
    return $mine
}

function Fix-Saves {
    $newNames = @{
        "exec #jumpconfig" = "jh_jumpconfig"; "exec #casualconfig" = "jh_casualconfig"
        "exec jh_mirrorworld_keys_jump.cfg" = "jh_mirrorkeys_load_jump"; "exec jh_mirrorworld_keys_casual.cfg" = "jh_mirrorkeys_load_casual"
        "exec jh_shaders" = "jh_shader_load_on"; "exec jh_shaders_off" = "jh_shader_load_off"
        "exec jh_transparentviewmodels" = "jh_trans_vmodels_load_on"; "exec jh_transparentviewmodels_off" = "jh_trans_vmodels_load_off"
        "exec jh_mirrorworld.cfg" = "jh_mirrorworld_load_on"; "exec jh_mirrorworld_off.cfg" = "jh_mirrorworld_load_off"
    }
    $fixes = [ordered]@{}
    foreach ($name in "jh_active_config", "jh_mirrorkeys_mode", "jh_shader_config", "jh_trans_vmodels_config", "jh_mirrorworld_config") {
        $path = "$Tf/cfg/jumphud/$name.txt"
        if (-not (Test-Path -LiteralPath $path)) { continue }
        $saved = (Read-Text $path).Trim().Replace("exec jumphud_", "exec jh_").Replace("exec USER_", "exec #")      # the names before v2.5.0
        if ($newNames.ContainsKey($saved)) { $fixes[$path] = $newNames[$saved] }
    }
    return $fixes
}

# The class config the game really runs, as a path inside tf: the first one in tf/custom, else the one in tf/cfg.
# mastercomfig has its own, which run the player's from tf/cfg/overrides
function Find-ClassConfig($class) {
    foreach ($folder in Get-CustomFolders) {
        if ($folder -match "mastercomfig") { return "cfg/overrides/$class.cfg" }
        if (Test-Path -LiteralPath "$Tf/custom/$folder/cfg/$class.cfg") { return "custom/$folder/cfg/$class.cfg" }
    }
    return "cfg/$class.cfg"
}

# ---- Keys ------------------------------------------------------------------------------------------------------------
# The input display, timers and mirror world only work with keys bound to JumpHUD's commands (+jh_attack),
# which do the same as TF2's (+attack). The binds go in the player's configs in #user, on the keys they already use.

# The binds in a config: key = command. If a key is there twice, the last one counts, like in the game
function Read-Binds($path) {
    $binds = [ordered]@{}
    if (Test-Path -LiteralPath $path) {
        foreach ($m in [regex]::Matches((Read-Text $path), '(?im)^[ \t]*bind[ \t]+(?:"([^"\r\n]+)"|([^"\s]+))[ \t]+(?:"([^"\r\n]+)"|([^"\s;/]+))')) {
            $binds[($m.Groups[1].Value + $m.Groups[2].Value).ToLower()] = $m.Groups[3].Value + $m.Groups[4].Value
        }
    }
    return $binds
}
# JumpHUD's version of a TF2 command, or nothing if it has none
function Get-HudCommand($command) {
    if ($command -match '^(\+?)(attack2?|forward|back|moveleft|moveright|jump|duck|slot(?:10|[1-9])|lastinv)$') { return "$($Matches[1])jh_$($Matches[2])".ToLower() }
}
function Add-Binds($path, $lines) {
    $text = if (Test-Path -LiteralPath $path) { Read-Text $path } else { "" }
    if ($text -and -not $text.EndsWith("`n")) { $text += "`r`n" }
    Write-Text $path "$text`r`n// Added by the JumpHUD updater`r`n$($lines -join "`r`n")`r`n"
}

# The same for a mode. In Casual Mode, jump and last weapon stay TF2's, as JumpHUD's can't close taunts and menus
function Get-ModeCommand($mode, $command) {
    $new = Get-HudCommand $command
    if ($mode -eq "casual" -and $new -in "+jh_jump", "jh_lastinv") { return $command }
    return $new
}
# Class configs run after jump.cfg and casual.cfg, so their binds win. Finds the ones that use TF2's commands, and returns
# the binds to add to the class's config in #user, which runs last.
function Find-ClassBinds($user, $mode, $class) {
    $binds = Read-Binds "$Tf/$(Find-ClassConfig $class)"
    $own = Read-Binds "$user/$mode/$class.cfg"
    foreach ($key in $own.Keys) { $binds[$key] = $own[$key] }
    foreach ($key in $binds.Keys) {
        $new = Get-ModeCommand $mode $binds[$key]
        if ($new -and $new -ne $binds[$key]) { "bind `"$key`" `"$new`"" }
    }
}

function Set-Keys {
    $user = "$Tf/custom/#jumphud_config/cfg/#user"
    $keys = Read-Binds "$Tf/cfg/config.cfg"         # where TF2 saves the player's keys
    if (-not $keys.Count) { $keys = Read-Binds "$Tf/cfg/config_default.cfg" }
    if (-not $keys.Count) { return }
    $inMode = @{ jump = Read-Binds "$user/jump.cfg"; casual = Read-Binds "$user/casual.cfg" }

    # the keys to change. The ones jump.cfg binds are the player's choice
    $change = @($keys.Keys | Where-Object { (Get-HudCommand $keys[$_]) -and -not $inMode.jump.Contains($_) })
    $add = [ordered]@{}         # file in #user = the lines to add
    foreach ($mode in "jump", "casual") {
        $lines = @(foreach ($key in $change) { if (-not $inMode[$mode].Contains($key)) { "bind `"$key`" `"$(Get-ModeCommand $mode $keys[$key])`"" } })
        if ($lines.Count) { $add["$mode.cfg"] = $lines }
    }
    $classAdd = [ordered]@{}
    foreach ($mode in "jump", "casual") {
        foreach ($class in $Classes.Keys) {
            $lines = @(Find-ClassBinds $user $mode $class)
            if ($lines.Count) { $classAdd["$mode/$class.cfg"] = $lines }
        }
    }
    if (-not $change.Count -and -not $classAdd.Count) { return }

    Title "Your keys"
    Write-Host "Many features require JumpHUD's custom binds."
    Write-Host "Your existing config files won't be touched:"
    foreach ($key in $change) { Write-Host "    $($key.ToUpper().PadRight(12)) $($keys[$key])  ->  $(Get-HudCommand $keys[$key])" }
    if ($classAdd.Count) {
        Write-Host "Your class configs bind keys to TF2's commands, so these go in #user too:"
        Show-List @($classAdd.Keys | ForEach-Object { "$($_.PadRight(24)) $(($classAdd[$_] -replace '^bind "(.+)" "(.+)"$', '$1 $2') -join ', ')" })
    }
    $where = @($(if ($change.Count) { "jump.cfg and casual.cfg" }), $(if ($classAdd.Count) { "JumpHUD class configs" })) | Where-Object { $_ }
    if (-not (Ask "Add these to your $($where -join ', and your ')?")) {
        Write-Host "  You can do it later at the top of TF2's keyboard settings."
        Write-Host "  Or by editing tf/custom/#jumphud_config/."
        return
    }

    Backup-Item "cfg/config.cfg"        # TF2 saves the new keys in it, so undo has to put it back
    foreach ($file in $add.Keys) { Add-Binds "$user/$file" $add[$file] }
    foreach ($file in $classAdd.Keys) { Add-Binds "$user/$file" $classAdd[$file] }
    Write-Host "  Your keys change the next time you start TF2. If you ever remove JumpHUD, reset them in TF2's keyboard settings."
}


# ---- Map images ------------------------------------------------------------------------------------------------------
# An add-on with loading screen images for Tempus maps. It has no releases, so this gets its main branch.
# The HUD is already installed by now, so if this doesn't work the update still counts
# The images are too big to back up, so undo leaves them alone

# The add-on's folder in tf/custom, or nothing if it isn't installed
function Find-MapImages {
    Get-CustomFolders | Where-Object { (Test-Path -LiteralPath "$Tf/custom/$_" -PathType Container) -and ($_ -match "tempus-map-images" -or
        ((Test-Path -LiteralPath "$Tf/custom/$_/info.vdf") -and (Read-Text "$Tf/custom/$_/info.vdf") -match "jumphud_tempus_map_images")) } | Select-Object -First 1
}
# The hash Git has for a file, to tell if it's the same as the one on GitHub without downloading it
function Get-GitHash($path) {
    # no $bytes = if ... or | Out-Null here: they go through the file one byte at a time, which takes seconds
    if (Is-Text $path) { $bytes = $Latin1.GetBytes((Read-Text $path).Replace("`r", "")) } else { $bytes = [IO.File]::ReadAllBytes($path) }
    $start = $Latin1.GetBytes("blob $($bytes.Length)`0")
    $sha = [Security.Cryptography.SHA1]::Create()
    $null = $sha.TransformBlock($start, 0, $start.Length, $null, 0)
    $null = $sha.TransformFinalBlock($bytes, 0, $bytes.Length)
    return [BitConverter]::ToString($sha.Hash).Replace("-", "").ToLower()
}
function Start-ImagesOnly { $script:ImagesOnly = $true; Wait-ForGameToClose }
# Downloads only the files that are new or changed. Files that aren't in the add-on any more are left alone
function Update-MapImages($name, $only) {
    $addon = "custom/$name"
    if (Test-Path -LiteralPath "$Tf/$addon/.git") { Write-Host "  Your $name folder is a Git checkout. Update it with git pull instead."; return }
    Write-Host "  Checking for new images"
    $latest = Invoke-RestMethod "https://api.github.com/repos/$MapImages/git/trees/main?recursive=1" -UseBasicParsing
    if ($latest.truncated) { throw "GitHub didn't list all the files." }
    $files = @($latest.tree | Where-Object { $_.type -eq "blob" -and $_.path -notmatch '^\.git|^tools/|\.cache$' -and
        -not ((Test-Path -LiteralPath "$Tf/$addon/$($_.path)") -and (Get-GitHash "$Tf/$addon/$($_.path)") -eq $_.sha) })
    if (-not $files.Count) { Write-Host "  Your images are up to date."; return }
    $size = "{0} new or changed files, {1:0.0} MB" -f $files.Count, (($files | Measure-Object size -Sum).Sum / 1MB)
    if ($only) {
        Write-Host "There's an update for your images: $size."
        if (-not (Ask "Update only the images, without reinstalling JumpHUD?")) { return }
        Start-ImagesOnly
    }
    Write-Host "  Downloading $size"
    $web = New-Object Net.WebClient
    foreach ($file in $files) {
        $to = "$Tf/jumphud_download/$($file.path)"
        New-Item -ItemType Directory -Force (Split-Path $to) | Out-Null
        $web.DownloadFile("https://raw.githubusercontent.com/$MapImages/$($latest.sha)/$([Uri]::EscapeUriString($file.path))", $to)
        if ((Get-GitHash $to) -ne $file.sha) { throw "$($file.path) didn't download properly." }
    }
    foreach ($file in $files) { Copy-To "$Tf/jumphud_download/$($file.path)" "$Tf/$addon/$($file.path)" }
    Write-Host "  Updated tf/$addon"
}
# With -Only, it asks to do this instead of a full update, and sets $ImagesOnly if the player says yes
function Add-MapImages([switch]$Only) {
    $name = Find-MapImages
    Title "Tempus loading screen images"
    $folder = "$Tf/jumphud_download"        # on the game's drive, as it's big
    try {
        if ($name) { Update-MapImages $name $Only; return }
        $size = ((Invoke-RestMethod "https://api.github.com/repos/$MapImages/git/trees/main?recursive=1" -UseBasicParsing).tree | Measure-Object size -Sum).Sum / 1MB
        Write-Host "There's an add-on with loading screen images for every map on Tempus."
        if (-not (Ask ("$(if ($Only) { 'Install only this, without reinstalling JumpHUD?' } else { 'Install it?' }) {0:0} MB." -f $size))) { return }
        if ($Only) { Start-ImagesOnly }

        if (Test-Path -LiteralPath $folder) { Remove-Item -LiteralPath $folder -Recurse -Force }
        New-Item -ItemType Directory $folder | Out-Null
        $url = "https://github.com/$MapImages/archive/refs/heads/main.zip"
        if (Get-Command curl.exe -ErrorAction SilentlyContinue) {       # it shows how much it has downloaded. GitHub doesn't send the zip's size, so there's no progress bar
            Write-Host "  Downloading $url"
            curl.exe -fL -o "$folder/images.zip" $url
            if ($LASTEXITCODE -ne 0) { throw "The download didn't work." }
        } else { Download $url "$folder/images.zip" }
        Write-Host "  Unzipping"
        [IO.Compression.ZipFile]::ExtractToDirectory("$folder/images.zip", "$folder/new")
        $new = Get-ChildItem -LiteralPath "$folder/new" -Directory | Select-Object -First 1
        Move-Item -LiteralPath $new.FullName -Destination "$Tf/custom/#jumphud-tempus-map-images"      # the # makes TF2 read it before the HUD
        Write-Host "  Installed to tf/custom/#jumphud-tempus-map-images"
    } catch {
        if ($_.Exception.Message -eq "No answer.") { throw }
        Write-Host "  Couldn't $(if ($name) { 'update' } else { 'install' }) the images: $($_.Exception.Message)" -ForegroundColor Yellow
        Write-Host "  JumpHUD itself is installed. You can get them from https://github.com/$MapImages"
    } finally {
        if (Test-Path -LiteralPath $folder) { Remove-Item -LiteralPath $folder -Recurse -Force -ErrorAction SilentlyContinue }
    }
}


# ---- A newer updater -------------------------------------------------------------------------------------------------
# A release can need steps this updater doesn't know, so if it comes with a newer one, that one does the update.
# tools/updater.md lists what has to stay the same for this to work

# The version of the updater in a release, or 0 if it has none
function Read-UpdaterVersion($script) {
    if ((Test-Path -LiteralPath $script) -and (Read-Text $script) -match '(?m)^\$UpdaterVersion = (\d+)') { return [int]$Matches[1] }
    return 0
}
# Downloads the latest updater, which is small. Returns the folder it's in if it's newer than this one
function Find-NewUpdater {
    Write-Host "Checking for a newer updater"
    try {
        $release = if ($PreRelease) { "download/$(Get-NewestTag)" } else { "latest/download" }
        (New-Object Net.WebClient).DownloadFile("https://github.com/itsmmarc/jumphud/releases/$release/jumphud-updater.zip", "$Work/updater.zip")
        [IO.Compression.ZipFile]::ExtractToDirectory("$Work/updater.zip", "$Work/new_updater")
        if ((Read-UpdaterVersion "$Work/new_updater/updater/update.ps1") -gt $UpdaterVersion) { return "$Work/new_updater" }
    } catch { Write-Host "  Couldn't check: $($_.Exception.Message)" -ForegroundColor Yellow }
}
# Runs the updater in $new, with the HUD's zip if it's already downloaded
function Start-NewUpdater($new, $zipFile) {
    Write-Host "There's a newer updater, which will do the rest."
    if (Test-Path -LiteralPath $HandOff) { Remove-Item -LiteralPath $HandOff -Recurse -Force }
    Copy-To "$new/updater" "$HandOff/updater"       # out of $Work, as the new updater empties that
    $from = if ($StartedFrom) { $StartedFrom } else { $PSScriptRoot }
    $options = "-HandedOff", "-StartedFrom", $from
    if ($Tf) { $options += "-Tf", (Resolve-Path -LiteralPath $Tf).Path.TrimEnd("\") }
    if ($zipFile) { Copy-To $zipFile "$HandOff/new.zip"; $options += "-Zip", "$HandOff/new.zip" } elseif ($PreRelease) { $options += "-PreRelease" }
    if ($OldZip) { $options += "-OldZip", (Resolve-Path -LiteralPath $OldZip).Path }
    powershell -NoProfile -ExecutionPolicy Bypass -File "$HandOff/updater/update.ps1" @options
    $script:exitCode = $LASTEXITCODE
    if ($exitCode -ne 0 -or (Test-Path -LiteralPath "$from/../.git")) { return }

    # the updater that was started can be outside the HUD, where the update doesn't replace it
    try {
        foreach ($name in "update.bat", "update.ps1", "update.sh") {
            if ((Test-Path -LiteralPath "$from/$name") -and (Test-Path -LiteralPath "$HandOff/updater/$name")) { Copy-Item -LiteralPath "$HandOff/updater/$name" "$from/$name" -Force }
        }
    } catch { Write-Host "Couldn't update the updater in ${from}: $($_.Exception.Message)" -ForegroundColor Yellow }
}


# ---- The update ------------------------------------------------------------------------------------------------------

function Update-Hud {
    $hudFolder = Find-HudFolder
    $script:Hud = "$Tf/custom/$hudFolder"
    $installed = Test-Path -LiteralPath $Hud
    if (Test-Path -LiteralPath "$Hud/.git") { Stop-Here "Your $hudFolder folder is a Git checkout. Update it with git pull instead." }
    $script:Kept = New-Object System.Collections.Generic.List[string]
    $script:Merged = New-Object System.Collections.Generic.List[string]
    $script:Redo = New-Object System.Collections.Generic.List[string]
    $notCopied = @()

    Title "Checking for the latest version"
    $latest = if ($Zip) { @{ Tag = "v" + (Read-Version (Unzip $Zip "new")) } } elseif ($PreRelease) { Get-Release "tags/$(Get-NewestTag)" } else { Get-Release "latest" }
    $version = if ($installed) { Read-Version $Hud }
    if (-not $installed) { Write-Host "JumpHUD isn't installed. The latest version is $($latest.Tag)." }
    elseif ($version) { Write-Host "You have v$version. The latest version is $($latest.Tag)." }
    else { Write-Host "Couldn't find the version of the JumpHUD you have. The latest version is $($latest.Tag)." }

    $agreed = $HandedOff -and $Zip      # the older updater has already asked, and downloaded it
    $upToDate = $version -and "v$version" -eq $latest.Tag
    if ($upToDate -and -not $agreed) {
        Add-MapImages -Only
        if ($ImagesOnly) { return }
        Title "JumpHUD"
    }
    $question = if ($upToDate) { "You already have the latest version. Check your configs and binds are set up properly, and reinstall it?" } else { "Download $($latest.Tag)?" }
    if (-not $agreed -and -not (Ask $question)) { Stop-Here "Nothing was changed." }
    if (-not $Zip) { Download $latest.Url "$Work/new.zip"; Unzip "$Work/new.zip" "new" | Out-Null }
    $new = (Get-ChildItem -LiteralPath "$Work/new" -Recurse -Filter info.vdf | Select-Object -First 1).DirectoryName
    if (-not $HandedOff -and (Read-UpdaterVersion "$new/updater/update.ps1") -gt $UpdaterVersion) {
        Start-NewUpdater $new $(if ($Zip) { $Zip } else { "$Work/new.zip" })
        return
    }
    if (-not (Test-Path -LiteralPath "$new/cfg/#user")) { Stop-Here "$($latest.Tag) is too old for this updater, which needs v3.1.0 or later. Nothing was changed." }
    $newFiles = @(List-Files $new)

    # finding the player's edits needs the version they have
    $old = $null; $merge = $false
    if ($version) {
        Title "Your edits"
        $merge = Ask "Merge your edits to the HUD's files into the new version?$(if (-not $OldZip) { " This also downloads v$version to find them." })"
        if ($merge) { $old = Get-OldRelease $version }
    }

    # what the player changed
    $files = List-Files "$new/cfg/#user"
    if (Test-Path -LiteralPath "$Hud/cfg/#user") { $files = @($files) + @(List-Files "$Hud/cfg/#user") | Select-Object -Unique }
    $moved = "$Tf/custom/#jumphud_config/cfg/#user"
    $files = @($files | Where-Object { -not (Has-OwnCommands "$moved/$_") })     # the others have the player's commands already
    $mine = Find-PlayerConfigs $files $old $new
    # a config that was moved before but has none of the player's commands is only replaced if there's one that does
    foreach ($file in $files) {
        if (-not (Test-Path -LiteralPath "$moved/$file")) { continue }
        if ($mine.Contains($file) -and (Has-Commands $mine[$file])) {
            $binds = [regex]::Matches((Read-Text "$moved/$file"), $AddedBinds) | ForEach-Object { $_.Value.TrimEnd() + "`r`n`r`n" }
            $mine[$file] = ($binds -join "") + $mine[$file]      # the player's own binds go last, so they win
        } else { $mine.Remove($file); $files = @($files | Where-Object { $_ -ne $file }) }
    }
    $edited = @(); $added = @()
    if ($installed) {
        Title "What you changed"
        if ($old) {
            $edited = @(Find-Edited $old)
            $added = @(Find-Added $old | Where-Object { -not (Test-Path -LiteralPath "$new/$_") })
        } elseif ($version -and -not $merge) { Write-Host "Your edits to other HUD files won't be in the new version. Your whole old HUD will be in the backup." }
        else { Write-Host "This updater can't tell which HUD files you changed. Your whole old HUD will be in the backup." }
        Write-Host "Your configs, which will be kept: $($mine.Count)"; Show-List @($mine.Keys)
        if ($old) {
            Write-Host "Other HUD files you edited: $($edited.Count)"; Show-List $edited
            Write-Host "Files you added to the HUD: $($added.Count)"; Show-List $added
        }
        if (-not (Ask "Continue?")) { Stop-Here "Nothing was changed." }

        if ($edited) { Merge-Edits $edited $old $new }
        if ($added) {
            Write-Host "If you've unzipped updates over an old version, the files you added can be leftovers from it, which can break the HUD."
            Show-List $added
            if (Ask "Copy the $($added.Count) files you added into the new version?") {
                foreach ($file in $added) { Copy-To "$Hud/$file" "$new/$file"; $Kept.Add("$file (added by you)") }
            } else { $notCopied = @($added | ForEach-Object { "$_ (added by you, and you chose not to copy it)" }) }
        }
    }

    $others = @(Find-OtherHuds $hudFolder)
    if ($others.Count) {
        Title "Other HUDs"
        Write-Host "These other HUDs in tf/custom clash with JumpHUD, as TF2 mixes their files:"
        Show-List $others
        if (Ask "Move them to tf/custom_backup?") { $script:MoveHuds = $others }
        else { Write-Host "  They stay where they are. JumpHUD may not work until you move them." }
    }

    Title "Backup"
    Wait-ForGameToClose
    $script:Backup = "$Tf/jumphud_backups/$(Get-Date -Format 'yyyy-MM-dd_HH-mm-ss')"
    $classConfigs = [ordered]@{}
    foreach ($class in $Classes.Keys) {
        $path = (Find-ClassConfig $class).Replace("custom/$hudFolder/", "custom/jumphud/")
        $line = "jh_$($Classes[$class])_config"
        if (-not (Test-Path -LiteralPath "$Tf/$path") -or (Read-Text "$Tf/$path") -notmatch "(?m)^[^/\r\n]*\b$line\b") { $classConfigs[$path] = $line }
    }
    Write-Host "Backing up your HUD, its saved settings and your class configs to $($Backup.Replace("/", "\"))"
    New-Item -ItemType Directory -Force $Backup | Out-Null
    foreach ($path in @(@("custom/$hudFolder", "custom/jumphud") | Select-Object -Unique) + @("custom/#jumphud_config", "cfg/jumphud") + @($classConfigs.Keys | Where-Object { $_ -notlike "custom/jumphud/*" })) { Backup-Item $path }
    $script:Changing = $true        # from here on, stopping puts the backup back
    if ($MoveHuds.Count) { Move-OtherHuds }

    Title "Your configs"
    Write-Host "Your jumphud config goes in tf/custom/#jumphud_config/cfg/#user."
    foreach ($file in $files) {
        $to = "$Tf/custom/#jumphud_config/cfg/#user/$file"
        if ($mine.Contains($file)) { Write-Text $to $mine[$file] } elseif (Test-Path -LiteralPath "$new/cfg/#user/$file") { Copy-To "$new/cfg/#user/$file" $to }
    }
    if ($newFiles | Where-Object { -not (Test-Path -LiteralPath "$new/$_") }) { Stop-Here "Some of the downloaded files are gone. Another program, like a cleaner or antivirus, may have deleted them." }
    Remove-Item -LiteralPath "$new/cfg/#user" -Recurse -Force      # so there is only one copy

    Title "The HUD"
    if (-not (Ask "$(if ($installed) { 'Replace your HUD with' } else { 'Install' }) $($latest.Tag)?")) { Stop-Here "The HUD wasn't replaced." }
    Wait-ForGameToClose
    if ($installed) { Remove-Item -LiteralPath $Hud -Recurse -Force }
    Copy-To $new "$Tf/custom/jumphud"

    $fixes = Fix-Saves
    foreach ($path in $fixes.Keys) { Write-Text $path "$($fixes[$path])`r`n" }

    if ($classConfigs.Count) {
        Title "Class configs"
        Write-Host "For your JumpHUD class configs to run on spawn, these files need one more line at the end:"
        foreach ($path in $classConfigs.Keys) { Write-Host "    tf/$path$(if (-not (Test-Path -LiteralPath "$Tf/$path")) { ' (new file)' }):  $($classConfigs[$path])" }
        if (Ask "Add them?") {
            foreach ($path in $classConfigs.Keys) {
                $text = if (Test-Path -LiteralPath "$Tf/$path") { Read-Text "$Tf/$path" } else { "" }
                if ($text -and -not $text.EndsWith("`n")) { $text += "`r`n" }
                Write-Text "$Tf/$path" "$text$($classConfigs[$path])`r`n"
            }
        }
    }
    Set-Keys
    $script:Changing = $false
    Add-MapImages

    Title "Done: JumpHUD $($latest.Tag) is installed"
    if ($Redo.Count) {
        Write-Host "These edits aren't in the new version. Your files are in the backup if you want to redo them:" -ForegroundColor Yellow
        $Redo | ForEach-Object { Write-Host "    $_" }
    }
    Write-Host "Your configs:  $Tf\custom\#jumphud_config\cfg\#user"
    Write-Host "Your backup:   $($Backup.Replace("/", "\"))"
    if ($installed) {
        foreach ($file in $notCopied) { $Redo.Add($file) }
        Save-Log $(if ($version) { "v$version" } else { "unknown version" }) $latest.Tag @($mine.Keys) ([bool]$old)
    }
    Write-Host "To go back to it, run update.bat -Undo in the HUD's updater folder."
}

function Undo-Update {
    $last = Get-ChildItem -LiteralPath "$Tf/jumphud_backups" -Directory -ErrorAction SilentlyContinue | Where-Object { Test-Path -LiteralPath "$($_.FullName)/items.txt" } | Sort-Object Name | Select-Object -Last 1
    if (-not $last) { Stop-Here "There's no backup to go back to." }
    Write-Host "The last backup is from $($last.Name). These go back to how they were then:"
    Get-Content -LiteralPath "$($last.FullName)/items.txt" | ForEach-Object { Write-Host "    tf/$((($_ -split ' ', 2)[1] -split '\|')[0])" }
    if (-not (Ask "Go back to it? What you have now is kept in the backup's before_undo folder.")) { Stop-Here "Nothing was changed." }
    Wait-ForGameToClose
    Restore-Backup $last.FullName
    Write-Host "Done."
}

$Changing = $false
$ImagesOnly = $false    # the player chose to update only the map images
$MoveHuds = @()         # other HUDs in tf/custom to move away
$exitCode = 0
try {
    Write-Host "JumpHUD updater" -ForegroundColor Cyan
    if (Test-Path -LiteralPath $Work) { Remove-Item -LiteralPath $Work -Recurse -Force }
    New-Item -ItemType Directory $Work | Out-Null
    $newUpdater = if (-not $Undo -and -not $Zip -and -not $HandedOff) { Find-NewUpdater }
    if ($newUpdater) { Start-NewUpdater $newUpdater }
    else {
        $Tf = if ($Tf) { (Resolve-Path -LiteralPath $Tf).Path } else { Find-Tf }
        if ($Undo) { Undo-Update } else { Update-Hud }
    }
} catch {
    $exitCode = 1
    Write-Host "`n$($_.Exception.Message)" -ForegroundColor Yellow
    if ($_.Exception -isnot [StopUpdate]) { Write-Host "(line $($_.InvocationInfo.ScriptLineNumber) of the updater)" }
    if ($Changing) {
        Restore-Backup $Backup
        Write-Host "Everything was put back the way it was."
    }
} finally {
    if (Test-Path -LiteralPath $Work) { Remove-Item -LiteralPath $Work -Recurse -Force -ErrorAction SilentlyContinue }
    if (-not $HandedOff -and (Test-Path -LiteralPath $HandOff)) { Remove-Item -LiteralPath $HandOff -Recurse -Force -ErrorAction SilentlyContinue }
}
exit $exitCode
