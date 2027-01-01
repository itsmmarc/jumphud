#!/usr/bin/env bash
# JumpHUD installer and updater for Linux. Start it with: bash update.sh. update.bat does the same on Windows.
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
#  12. installs the HUD's fonts
#  13. offers the add-on with loading screen images for Tempus maps, or updates it if you have it
#  14. saves a list of your edits that were kept, merged or discarded to jumphud_update_log.txt, next to this file
#
# If you already have the latest release, it offers to do only step 13 first.
# Nothing in your Team Fortress 2 folder changes before step 6.
#
# Options:
#   --undo          restore the last backup
#   --tf FOLDER     the "Team Fortress 2/tf" folder, if it can't be found
#   --pre-release   install the newest release even if it's a pre-release, for testing
#   --zip FILE      install this JumpHUD zip instead of downloading the latest
#   --old-zip FILE  the zip of the version you have, instead of downloading it

updater_version=4   # add 1 with every change to the updater, here and in update.ps1. Older updaters look for this line
export LC_ALL=C     # treats every character in your files as it is, and sorts the same everywhere
repo="https://api.github.com/repos/itsmmarc/jumphud/releases"
map_images="itsmmarc/jumphud-tempus-map-images"        # the add-on with loading screen images
classes="scout:scout soldier:soldier pyro:pyro demoman:demo heavyweapons:heavy engineer:engineer medic:medic sniper:sniper spy:spy"  # file name:name in jh_<name>_config
started_from="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
work="$(mktemp -d)"     # downloads go here. Deleted at the end
changing=""             # set while your files are being changed
images_only=""          # set if you chose to update only the map images
move_huds=()            # other HUDs in tf/custom to move away
kept=(); merged=()      # your edits that are in the new version
redo=()                 # your edits that couldn't be put in the new version
log_name=jumphud_update_log.txt


# ---- Helpers ---------------------------------------------------------------------------------------------------------

title() { printf '\n== %s\n' "$1"; }
ask() {
    local answer
    while true; do
        read -r -p "$1 [y/n] " answer || stop "No answer."
        case "$answer" in y|Y|yes) return 0 ;; n|N|no) return 1 ;; esac
    done
}
# Ends the update. If it had started changing files, puts the backup back first
stop() {
    printf '\n%s\n' "$1"
    if [ -n "$changing" ]; then
        changing=""
        restore_backup "$backup" && echo "Everything was put back the way it was."
    fi
    exit 1
}
must() { "$@" || stop "This didn't work: $*"; }

is_text() { case "${1,,}" in *.cfg|*.res|*.txt|*.vmt|*.vdf|*.rc|*.lst|*.md) return 0 ;; esac; return 1; }
# Windows and Linux end lines differently: that doesn't count as a change
same_file() { cmp -s "$1" "$2" || { is_text "$1" && cmp -s <(tr -d '\r' < "$1") <(tr -d '\r' < "$2"); }; }
copy_to() { mkdir -p "$(dirname "$2")" && cp -r "$1" "$2"; }
# Every file in a folder, as paths inside it: cfg/valve.rc
list_files() { [ -d "$1" ] && (cd "$1" && find . -type f | sed 's|^\./||' | sort); }
show_list() {
    [ $# -eq 0 ] || printf '    %s\n' "${@:1:20}"
    [ $# -le 20 ] || echo "    ... and $(($# - 20)) more"
}
download() { echo "  Downloading $1"; curl -fL --progress-bar -o "$2" "$1"; }
# Unzips a release to $work/<name>, with today's dates, as cleaners delete files with old dates. hud_in finds the jumphud folder in it
unzip_to() { unzip -q -DD "$1" -d "$work/$2" && [ -n "$(hud_in "$work/$2")" ]; }
hud_in() { local info; info="$(find "$1" -name info.vdf | head -n 1)"; [ -z "$info" ] || dirname "$info"; }
# Sets release_tag and release_url
get_release() {
    local json
    json="$(curl -fsSL "$repo/$1")" || return 1
    release_tag="$(grep -o '"tag_name": *"[^"]*"' <<< "$json" | cut -d'"' -f4)"
    release_url="$(grep -o '"browser_download_url": *"[^"]*/jumphud-v[^"]*\.zip"' <<< "$json" | head -n 1 | cut -d'"' -f4)"
    [ -n "$release_tag" ] || return 1
    [ -n "$release_url" ] || release_url="https://github.com/itsmmarc/jumphud/archive/refs/tags/$release_tag.zip"      # the first release has no zip of its own
}
# The tag of the newest release, pre-releases included. GitHub's "latest" leaves them out
newest_tag() {
    local json
    json="$(curl -fsSL "$repo?per_page=10")" || return 1
    paste -d' ' <(grep -o '"published_at": *"[^"]*"' <<< "$json" | cut -d'"' -f4) <(grep -o '"tag_name": *"[^"]*"' <<< "$json" | cut -d'"' -f4) | sort | tail -n 1 | cut -d' ' -f2
}
# The version is in a file that has had four names, and in the main menu's Version button before v3.0.0: 2.5.0-Pre-Release-3
read_version() {
    cat "$1/cfg/jh/core/version.cfg" "$1/cfg/jh_versioninfo.cfg" "$1/cfg/jumphud_versioninfo.cfg" "$1/cfg/jumphudversioninfo.cfg" "$1/resource/gamemenu.res" 2>/dev/null |
        grep -aoiE '(Release-v|"label"\s+"jumphud v?)[0-9][0-9.]*([ -]+Pre-Release([ -][0-9]+)?)?' | head -n 1 |
        sed -E 's/^(Release-v|"label"\s+"jumphud v?)//I; s/[ -]+/-/g'
}
# The HUD's folder in tf/custom. Early releases unzipped to a folder like jumphud-v2.1.2
find_hud_folder() {
    local folder
    if [ ! -d "$tf/custom/jumphud" ]; then
        while read -r folder; do
            if [[ "${folder,,}" == jumphud* ]] && [ -n "$(read_version "$tf/custom/$folder")" ]; then echo "$folder"; return; fi
        done < <(custom_folders)
    fi
    echo jumphud
}


# ---- Backup and undo -------------------------------------------------------------------------------------------------
# A backup is a folder with the files as they were, and items.txt, which lists what the update touched:
#   old custom/jumphud      it was there before, so undo puts it back
#   new cfg/scout.cfg       it wasn't there before, so undo removes it
#   moved custom/otherhud|custom_backup/otherhud        it was moved, so undo moves it back

backup_item() {
    if [ -e "$tf/$1" ]; then must copy_to "$tf/$1" "$backup/$1"; echo "old $1" >> "$backup/items.txt"
    else echo "new $1" >> "$backup/items.txt"; fi
}
restore_backup() {
    local kind path moved_to
    while read -r kind path; do
        if [ "$kind" = moved ]; then
            moved_to="${path#*|}"; path="${path%%|*}"
            [ -e "$tf/$moved_to" ] || continue      # the player has already moved it
        fi
        if [ -e "$tf/$path" ]; then     # what undo replaces is kept too
            mkdir -p "$(dirname "$1/before_undo/$path")" && mv "$tf/$path" "$1/before_undo/$path" || return 1
        fi
        if [ "$kind" = old ]; then copy_to "$1/$path" "$tf/$path" || return 1; fi
        if [ "$kind" = moved ]; then mv "$tf/$moved_to" "$tf/$path" || return 1; fi
    done < "$1/items.txt"
    mv "$1/items.txt" "$1/items_undone.txt"
}


# ---- Steps -----------------------------------------------------------------------------------------------------------

find_tf() {
    local steam folder found=("$started_from/../../..")      # this updater is inside tf/custom/jumphud/updater
    for steam in "$HOME/.steam/steam" "$HOME/.local/share/Steam" "$HOME/.var/app/com.valvesoftware.Steam/.local/share/Steam"; do
        while read -r folder; do found+=("$folder/steamapps/common/Team Fortress 2/tf")
        done < <(echo "$steam"; grep -o '"path"[[:space:]]*"[^"]*"' "$steam/steamapps/libraryfolders.vdf" 2>/dev/null | cut -d'"' -f4)
    done
    for folder in "${found[@]}"; do
        if [ -f "$folder/gameinfo.txt" ]; then
            tf="$(cd "$folder" && pwd)"
            ask "Found Team Fortress 2 at $tf. Is this right?" && return
            break
        fi
    done
    while true; do
        read -r -p "Type the path of your 'Team Fortress 2/tf' folder: " folder || stop "No answer."
        for tf in "$folder" "$folder/tf"; do [ -f "$tf/gameinfo.txt" ] && return; done
        echo "  Team Fortress 2 isn't there."
    done
}

wait_for_game_to_close() {
    while pgrep -f '/(tf_linux64|hl2_linux|tf_win64\.exe)' > /dev/null 2>&1; do
        read -r -p "Team Fortress 2 is running. Close it, then press Enter " || stop "No answer."
    done
}

# Player configs are handled apart from the HUD's files
player_configs='^cfg/(#user/|USER_(jump|casual)config\.cfg|speedocolour\.cfg|#(jump|casual)config\.cfg|#(jump|casual)_class_config/|#tempus_speedo_config\.cfg|#thirdperson_camera\.cfg)'
# The game makes the .cache files (sound/sound.cache) itself
# The updater replaces its own files, so those aren't the player's edits
find_edited() {
    comm -12 <(list_files "$1") <(list_files "$hud") | grep -vE "$player_configs" | grep -vE '\.cache$|^updater/update\.' |
        while read -r file; do same_file "$1/$file" "$hud/$file" || echo "$file"; done
}
find_added() { comm -13 <(list_files "$1") <(list_files "$hud") | grep -vE "$player_configs" | grep -vE "\.cache$|^\.git|^tools/|^updater/$log_name"; }

# Unzips the release the player has and sets old to it. Some releases show another one's version number: then the closest one is used
get_old_release() {
    local tag tags folder count fewest=999999
    if [ -n "$old_zip" ]; then unzip_to "$old_zip" old || stop "$old_zip isn't a JumpHUD zip."; old="$(hud_in "$work/old")"; return; fi
    case "$1" in
        3.0.2) tags="v3.0.2-fix v3.0.2" ;;
        2.5.1) tags="v2.5.1 v2.5.2-Pre-Release" ;;
        2.0.1) tags="v2.0.0" ;;
        1.0)   tags="v1.0.0" ;;
        *)     tags="v$1" ;;
    esac
    for tag in $tags; do
        if ! { get_release "tags/$tag" && download "$release_url" "$work/$tag.zip" && unzip_to "$work/$tag.zip" "old_$tag"; }; then echo "  Couldn't get $tag"; continue; fi
        folder="$(hud_in "$work/old_$tag")"
        count="$(find_edited "$folder" | wc -l)"
        if [ "$count" -lt "$fewest" ]; then old="$folder"; fewest="$count"; fi
    done
}

get_git() {
    command -v git > /dev/null && return
    local install=""
    if command -v apt-get > /dev/null; then install="sudo apt-get install git"
    elif command -v dnf > /dev/null; then install="sudo dnf install git"
    elif command -v pacman > /dev/null; then install="sudo pacman -S git"
    elif command -v zypper > /dev/null; then install="sudo zypper install git"; fi
    echo "Merging requires Git to combine two versions of a file."
    if [ -z "$install" ]; then
        read -r -p "Install it with your package manager, then press Enter, or press Enter to go on without it " || stop "No answer."
    elif ask "Install it with '$install'?"; then $install; fi
    command -v git > /dev/null
}

# Some updates move a file's contents to a new <name>_base file, which the old one now loads with #base. Prints that file, if there is one
find_moved_to() {
    local base="${1%.*}_base.${1##*.}" loads name
    [ -f "$new/$base" ] && [ ! -f "$old/$base" ] || return
    loads="$(grep -i '#base' "$new/$1")"; name="${base##*/}"
    if [[ "${loads,,}" == *"${name,,}"* ]]; then echo "$base"; fi
}
# Puts the player's edits to a file into the new release's file $2. Fails if they can't be merged
merge_file() {
    local m="$work/merge"
    tr -d '\r' < "$hud/$1" > "$m/yours"; tr -d '\r' < "$old/$1" > "$m/old"; tr -d '\r' < "$new/$2" > "$m/new"
    git merge-file "$m/yours" "$m/old" "$m/new" 2> /dev/null || return 1
    must cp "$m/yours" "$new/$2"
}

# Puts the player's edits into the new release. What can't be merged is added to redo, and the new release's file is used
merge_edits() {
    local file base git=""
    mkdir -p "$work/merge"
    for file in "${edited[@]}"; do
        if [ ! -f "$new/$file" ]; then redo+=("$file (this version doesn't have this file)"); continue; fi
        if same_file "$hud/$file" "$new/$file"; then kept+=("$file (the new version has the same edits)"); continue; fi
        if same_file "$old/$file" "$new/$file"; then     # the update didn't change it, so the player's file is fine as it is
            must cp "$hud/$file" "$new/$file"; kept+=("$file"); echo "  Kept    $file"; continue
        fi
        if ! is_text "$file"; then redo+=("$file (can't be merged)"); continue; fi
        if [ -z "$git" ]; then if get_git; then git=yes; else git=no; fi; fi
        if [ "$git" = no ]; then redo+=("$file (not merged, as Git isn't installed)"); continue; fi
        if merge_file "$file" "$file"; then merged+=("$file"); echo "  Merged  $file"; continue; fi
        base="$(find_moved_to "$file")"
        if [ -n "$base" ] && merge_file "$file" "$base"; then
            merged+=("$file (now in ${base##*/})"); echo "  Merged  $file (now in ${base##*/})"
        else redo+=("$file (you and the update changed the same lines)"); fi
    done
    if [ ${#redo[@]} -gt 0 ]; then
        echo "These edits couldn't be merged, so the new version's files will be used. Your files will be in the backup:"
        printf '    %s\n' "${redo[@]}"
    fi
}

log_list() { printf '\n%s (%s)\n' "$1" $(($# - 1)); [ $# -eq 1 ] || printf '    %s\n' "${@:2}"; }
# Lists what happened to the player's edits in a file next to update.sh. The update is done by then, so if it can't be saved, that's all that's lost
save_log() {      # old version, new version
    local folder="$started_from"
    [ -d "$folder" ] || folder="$tf/custom/jumphud/updater"       # it was in the old HUD
    if mkdir -p "$folder" && {
        echo "== $(date '+%Y-%m-%d %H:%M:%S'): $1 to $2"
        echo "Backup: $backup"
        [ -n "$old" ] || printf '\n%s\n' "Your edits to the HUD's files weren't looked for, so any you made were discarded. Your whole old HUD is in the backup."
        log_list "Kept: your configs, in tf/custom/#jumphud_config/cfg/#user" "${mine[@]}"
        if [ -n "$old" ]; then
            log_list "Kept: your edits and added files" "${kept[@]}"
            log_list "Merged with the new version" "${merged[@]}"
            log_list "Discarded, but still in the backup" "${redo[@]}"
        fi
        echo
    } >> "$folder/$log_name"; then echo "Your edits:    $folder/$log_name"
    else echo "Couldn't save the list of your edits to $folder/$log_name."; fi
}

# Other HUDs in tf/custom. Every full HUD has a hudlayout.res, and add-ons and mods don't
find_other_huds() {      # JumpHUD's folder
    local folder
    while read -r folder; do
        case "$folder" in "$1"|jumphud|"#jumphud_config") continue ;; esac
        if [ -f "$tf/custom/$folder/scripts/hudlayout.res" ]; then echo "$folder"; fi
    done < <(custom_folders)
}
move_other_huds() {
    local name to
    must mkdir -p "$tf/custom_backup"
    for name in "${move_huds[@]}"; do
        to="custom_backup/$name"
        [ ! -e "$tf/$to" ] || to+="_$(basename "$backup")"       # there's one from before
        must mv "$tf/custom/$name" "$tf/$to"
        echo "moved custom/$name|$to" >> "$backup/items.txt"
        echo "  Moved tf/custom/$name to tf/$to"
    done
}

# The folders and mods in tf/custom, in the order the game reads them: the first one with a file wins.
# HUDs that are about to be moved away don't count
custom_folders() { all_custom_folders | if [ ${#move_huds[@]} -gt 0 ]; then grep -vxF "$(printf '%s\n' "${move_huds[@]}")"; else cat; fi; }
all_custom_folders() { (cd "$tf/custom" 2>/dev/null && for f in *; do if [ -d "$f" ] || [[ "$f" == *.vpk ]]; then echo "$f"; fi; done | sort -f); }

# What each #user file was called before v3.1.0, and before v2.5.0
old_names() {
    case "$1" in
        jump.cfg|casual.cfg)      echo "#${1%.cfg}config.cfg USER_${1%.cfg}config.cfg" ;;
        jump/*|casual/*)          echo "#${1%%/*}_class_config/${1#*/}" ;;
        tempus_speedo.cfg)        echo "#tempus_speedo_config.cfg speedocolour.cfg" ;;
        thirdperson_camera.cfg)   echo "#thirdperson_camera.cfg" ;;
    esac
}
# Takes the HUD's own lines out of a config from before v3.1.0. The HUD runs them itself now
remove_hud_lines() {
    local hud_lines='^\s*(echo "executing (#|USER_)|exec (jh|jumphud)_skeys_|exec jumphud/jh_mirrorkeys|alias "?jh_\w+_config"?\s+"?exec #|jh_tempusspeedo_(apply|spawn)\b)'
    case "$2" in
        jump.cfg)          hud_lines+='|^\s*tf_use_match_hud 0\s*$' ;;
        casual.cfg)        hud_lines+='|^\s*tf_use_match_hud 1\s*$' ;;
        jump/soldier.cfg)  hud_lines+='|^\s*(jh_rockettimer_on|jh_stickytimer_off)\s*$' ;;
        jump/demoman.cfg)  hud_lines+='|^\s*(jh_rockettimer_off|jh_stickytimer_on)\s*$' ;;
    esac
    # the first part removes the "CLASS SPECIFIC" heading and the lines above and below it
    tr -d '\r' < "$1" | sed -E '/^\/\/=+$/{N;/\n\/\/\s*CLASS SPECIFIC/{N;d};P;D}' | grep -vE "$hud_lines" | sed '/./,$!d' | sed 's/$/\r/'
}
has_commands() { tr -d '\r' < "$1" | grep -qvE '^\s*(//|$)'; }
# Splits a config into the binds the updater added before (added) and the rest (own). They don't count as the player's own commands
split_binds() {
    tr -d '\r' < "$2" | awk -v want="$1" '
        /^\/\/ Added by the JumpHUD updater$/ { block = 1; if (want == "added") print; next }
        block && /^bind "[^"]+" "([+]?jh_[a-z0-9_]+|[+]jump|lastinv)"$/ { if (want == "added") print; next }
        { block = 0; if (want == "own") print }' | sed 's/$/\r/'
}
has_own_commands() { [ -f "$1" ] && has_commands <(split_binds own "$1"); }
# The settings that came with the Tempus speedo config before v3.1.0
is_old_default() { [ "$2" = tempus_speedo.cfg ] && ! tr -d '\r' < "$1" | grep -qvE '^\s*(//.*)?$|^sm_speedocustom 255 255 255;?\s*(//.*)?$|^sm_speedo_yoff 0\.55\s*(//.*)?$'; }

# HUD folders in the backups that have both #user and the old configs, newest first. That's a new version unzipped over
# an old one. Updaters before version 3 missed the old configs then, so the backup is the only place that has them
find_missed_configs() {
    local folder
    for folder in "$tf/jumphud_backups"/*/custom/*/cfg/"#user"; do
        folder="${folder%/cfg/#user}"
        if [ -d "$folder" ] && [ "${folder##*/}" != "#jumphud_config" ]; then echo "$folder"; fi
    done | sort -r
}
# Copies the player's version of each config to $work/mine. Configs they never changed aren't in it.
# A new version unzipped by hand comes with #user files that have no commands, so then the old configs still count
find_player_configs() {
    local file folder path name found current release same custom missed
    mkdir -p "$work/mine"
    mapfile -t custom < <(custom_folders | while read -r folder; do echo "$tf/custom/$folder"; done)
    mapfile -t missed < <(find_missed_configs)
    for file in "${files[@]}"; do
        current="$hud/cfg/#user/$file"
        if [ -f "$current" ]; then
            same=""
            for release in "$old" "$new"; do
                if [ -n "$release" ] && [ -f "$release/cfg/#user/$file" ] && same_file "$release/cfg/#user/$file" "$current"; then same=yes; fi
            done
            [ -n "$same" ] || must copy_to "$current" "$work/mine/$file"
            if has_commands "$current"; then continue; fi
        fi
        found=""
        for name in $(old_names "$file"); do
            for folder in "${custom[@]}"; do
                path="$folder/cfg/$name"
                if [ -z "$found" ] && [ -f "$path" ]; then found="$path"; fi
            done
        done
        for name in $(old_names "$file"); do
            for folder in "${missed[@]}"; do
                path="$folder/cfg/$name"
                if [ -z "$found" ] && [ -f "$path" ]; then found="$path"; fi
            done
        done
        [ -n "$found" ] || continue
        remove_hud_lines "$found" "$file" > "$work/config"
        if has_commands "$work/config" && ! is_old_default "$work/config" "$file"; then must copy_to "$work/config" "$work/mine/$file"; fi
    done
}

# Prints each saved setting that uses an old file name, and what it should be: jh_shader_config jh_shader_load_on
find_old_saves() {
    local name new_name
    for name in jh_active_config jh_mirrorkeys_mode jh_shader_config jh_trans_vmodels_config jh_mirrorworld_config; do
        [ -f "$tf/cfg/jumphud/$name.txt" ] || continue
        # the second part turns the names from before v2.5.0 into the later ones
        case "$(tr -d '\r\n' < "$tf/cfg/jumphud/$name.txt" | sed 's/ *$//; s/^exec jumphud_/exec jh_/; s/^exec USER_/exec #/')" in
            "exec #jumpconfig")                       new_name=jh_jumpconfig ;;
            "exec #casualconfig")                     new_name=jh_casualconfig ;;
            "exec jh_mirrorworld_keys_jump.cfg")      new_name=jh_mirrorkeys_load_jump ;;
            "exec jh_mirrorworld_keys_casual.cfg")    new_name=jh_mirrorkeys_load_casual ;;
            "exec jh_shaders")                        new_name=jh_shader_load_on ;;
            "exec jh_shaders_off")                    new_name=jh_shader_load_off ;;
            "exec jh_transparentviewmodels")          new_name=jh_trans_vmodels_load_on ;;
            "exec jh_transparentviewmodels_off")      new_name=jh_trans_vmodels_load_off ;;
            "exec jh_mirrorworld.cfg")                new_name=jh_mirrorworld_load_on ;;
            "exec jh_mirrorworld_off.cfg")            new_name=jh_mirrorworld_load_off ;;
            *) continue ;;
        esac
        echo "$name $new_name"
    done
}

# The class config the game really runs, as a path inside tf: the first one in tf/custom, else the one in tf/cfg.
# mastercomfig has its own, which run the player's from tf/cfg/overrides
find_class_config() {
    local folder
    while read -r folder; do
        if [[ "${folder,,}" == *mastercomfig* ]]; then echo "cfg/overrides/$1.cfg"; return; fi
        if [ -f "$tf/custom/$folder/cfg/$1.cfg" ]; then echo "custom/$folder/cfg/$1.cfg"; return; fi
    done < <(custom_folders)
    echo "cfg/$1.cfg"
}

# ---- Keys ------------------------------------------------------------------------------------------------------------
# The input display, timers and mirror world only work with keys bound to JumpHUD's commands (+jh_attack),
# which do the same as TF2's (+attack). The binds go in the player's configs in #user, on the keys they already use.

# Prints the binds in a config: the key, a tab, the command. If a key is there twice, the last one counts, like in the game
read_binds() {
    [ -f "$1" ] || return 0
    tr -d '\r' < "$1" | awk '
        tolower($1) == "bind" {
            rest = $0; sub(/^[ \t]*[^ \t]+[ \t]+/, "", rest)
            if (rest ~ /^"/) { rest = substr(rest, 2); end = index(rest, "\""); key = substr(rest, 1, end - 1); rest = substr(rest, end + 1) }
            else { key = rest; sub(/[ \t].*/, "", key); rest = substr(rest, length(key) + 1) }
            sub(/^[ \t]+/, "", rest)
            if (rest ~ /^"/) { rest = substr(rest, 2); sub(/".*/, "", rest) } else sub(/[ \t;\/].*/, "", rest)
            key = tolower(key)
            if (key == "" || rest == "") next
            if (!(key in binds)) order[++count] = key
            binds[key] = rest
        }
        END { for (i = 1; i <= count; i++) print order[i] "\t" binds[order[i]] }'
}
# Prints JumpHUD's version of a TF2 command. Fails if it has none
hud_command() {
    case "${1,,}" in
        +attack|+attack2|+forward|+back|+moveleft|+moveright|+jump|+duck) echo "+jh_${1:1}" ;;
        slot[1-9]|slot10|lastinv) echo "jh_$1" ;;
        *) return 1 ;;
    esac | tr '[:upper:]' '[:lower:]'
    return "${PIPESTATUS[0]}"
}
add_binds() {      # file, lines
    local file="$1"; shift
    [ $# -gt 0 ] || return 0
    must mkdir -p "$(dirname "$file")"
    if [ -s "$file" ] && [ -n "$(tail -c 1 "$file")" ]; then printf '\r\n' >> "$file"; fi
    { printf '\r\n// Added by the JumpHUD updater\r\n'; printf '%s\r\n' "$@"; } >> "$file" || stop "Couldn't write $file."
}

# The same for a mode. In Casual Mode, jump and last weapon stay TF2's, as JumpHUD's can't close taunts and menus
mode_command() {      # mode, command
    local new
    new="$(hud_command "$2")" || return 1
    if [ "$1" = casual ]; then case "$new" in +jh_jump|jh_lastinv) new="$2" ;; esac; fi
    echo "$new"
}
# Class configs run after jump.cfg and casual.cfg, so their binds win. Finds the ones that use TF2's commands, and prints
# the binds to add to the class's config in #user, which runs last.
find_class_binds() {      # user folder, mode, class
    local key command new
    { read_binds "$tf/$(find_class_config "$3")"; read_binds "$1/$2/$3.cfg"; } |
        awk -F'\t' '!($1 in binds) { order[++count] = $1 } { binds[$1] = $2 } END { for (i = 1; i <= count; i++) print order[i] "\t" binds[order[i]] }' |
        while IFS=$'\t' read -r key command; do
            new="$(mode_command "$2" "$command")" || continue
            if [ "$new" != "$command" ]; then echo "bind \"$key\" \"$new\""; fi
        done
}

set_keys() {
    local user="$tf/custom/#jumphud_config/cfg/#user" config="$tf/cfg/config.cfg"      # where TF2 saves the player's keys
    local key command mode class file where order=() change=() jump=() casual=() lines=() class_files=() class_list=()
    local -A keys=() in_jump=() in_casual=() class_add=()
    [ -n "$(read_binds "$config")" ] || config="$tf/cfg/config_default.cfg"
    while IFS=$'\t' read -r key command; do order+=("$key"); keys[$key]="$command"; done < <(read_binds "$config")
    [ ${#order[@]} -gt 0 ] || return 0
    while IFS=$'\t' read -r key command; do in_jump[$key]=yes; done < <(read_binds "$user/jump.cfg")
    while IFS=$'\t' read -r key command; do in_casual[$key]=yes; done < <(read_binds "$user/casual.cfg")

    # the keys to change. The ones jump.cfg binds are the player's choice
    for key in "${order[@]}"; do
        if [ -z "${in_jump[$key]}" ] && hud_command "${keys[$key]}" > /dev/null; then
            change+=("$key")
            jump+=("bind \"$key\" \"$(mode_command jump "${keys[$key]}")\"")
            [ -n "${in_casual[$key]}" ] || casual+=("bind \"$key\" \"$(mode_command casual "${keys[$key]}")\"")
        fi
    done
    for mode in jump casual; do
        for class in $classes; do
            file="$mode/${class%:*}.cfg"
            mapfile -t lines < <(find_class_binds "$user" "$mode" "${class%:*}")
            [ ${#lines[@]} -gt 0 ] || continue
            class_files+=("$file"); class_add[$file]="$(printf '%s\n' "${lines[@]}")"
            class_list+=("$(printf '%-24s %s' "$file" "$(sed -E 's/^bind "(.+)" "(.+)"$/\1 \2/' <<< "${class_add[$file]}" | paste -sd, | sed 's/,/, /g')")")
        done
    done
    [ $((${#change[@]} + ${#class_files[@]})) -gt 0 ] || return 0

    title "Your keys"
    echo "Many features require JumpHUD's custom binds."
    echo "Your existing config files won't be touched:"
    for key in "${change[@]}"; do printf '    %-12s %s  ->  %s\n' "${key^^}" "${keys[$key]}" "$(hud_command "${keys[$key]}")"; done
    if [ ${#class_files[@]} -gt 0 ]; then
        echo "Your class configs bind keys to TF2's commands, so these go in #user too:"
        show_list "${class_list[@]}"
    fi
    where=""
    [ ${#change[@]} -eq 0 ] || where="jump.cfg and casual.cfg"
    [ ${#class_files[@]} -eq 0 ] || where="${where:+$where, and your }JumpHUD class configs"
    if ! ask "Add these to your $where?"; then
        echo "  You can do it later at the top of TF2's keyboard settings."
        echo "  Or by editing tf/custom/#jumphud_config/."
        return 0
    fi

    backup_item cfg/config.cfg      # TF2 saves the new keys in it, so undo has to put it back
    add_binds "$user/jump.cfg" "${jump[@]}"
    add_binds "$user/casual.cfg" "${casual[@]}"
    for file in "${class_files[@]}"; do
        mapfile -t lines <<< "${class_add[$file]}"
        add_binds "$user/$file" "${lines[@]}"
    done
    echo "  Your keys change the next time you start TF2. If you ever remove JumpHUD, reset them in TF2's keyboard settings."
}


# ---- Map images ------------------------------------------------------------------------------------------------------
# An add-on with loading screen images for Tempus maps. It has no releases, so this gets its main branch.
# The HUD is already installed by now, so if this doesn't work the update still counts
# The images are too big to back up, so undo leaves them alone

# Prints the add-on's folder in tf/custom, or nothing if it isn't installed
find_map_images() {
    local folder
    while read -r folder; do
        [ -d "$tf/custom/$folder" ] || continue
        if [[ "${folder,,}" == *tempus-map-images* ]] || grep -qs jumphud_tempus_map_images "$tf/custom/$folder/info.vdf"; then echo "$folder"; return; fi
    done < <(custom_folders)
}
# Prints the hash Git has for a file, to tell if it's the same as the one on GitHub without downloading it
git_hash() {
    local file="$1"
    if is_text "$file"; then tr -d '\r' < "$file" > "$work/hash"; file="$work/hash"; fi
    { printf 'blob %s\0' "$(stat -c %s "$file")"; cat "$file"; } | sha1sum | cut -d' ' -f1
}
# Writes the add-on's files on GitHub to $work/images: hash, size, path. Sets images_commit
list_map_images() {
    curl -fsSL -o "$work/images.json" "https://api.github.com/repos/$map_images/git/trees/main?recursive=1" || return 1
    ! grep -q '"truncated": *true' "$work/images.json" || return 1
    images_commit="$(grep -m 1 '"sha"' "$work/images.json" | cut -d'"' -f4)"
    # folders have no size, so only files are printed
    awk -F'"' '$2 == "path" { path = $4 } $2 == "sha" { sha = $4 } $2 == "size" { gsub(/[^0-9]/, "", $3); print sha, $3, path }' "$work/images.json" |
        grep -vE '^[^ ]+ [^ ]+ (\.git|tools/)|\.cache$' > "$work/images"
}
start_images_only() { images_only=yes; wait_for_game_to_close; }
# Downloads only the files that are new or changed. Files that aren't in the add-on any more are left alone
update_map_images() {
    local addon="custom/$1" folder="$tf/jumphud_download" sha size path total=0 files=() shas=() i
    if [ -e "$tf/$addon/.git" ]; then echo "  Your $1 folder is a Git checkout. Update it with git pull instead."; return 0; fi
    echo "  Checking for new images"
    list_map_images || return 1
    while read -r sha size path; do
        if [ -f "$tf/$addon/$path" ] && [ "$(git_hash "$tf/$addon/$path")" = "$sha" ]; then continue; fi
        files+=("$path"); shas+=("$sha"); total=$((total + size))
    done < "$work/images"
    if [ ${#files[@]} -eq 0 ]; then echo "  Your images are up to date."; return 0; fi
    size="${#files[@]} new or changed files, $(awk "BEGIN { printf \"%.1f\", $total / 1048576 }") MB"
    if [ -n "$2" ]; then
        echo "There's an update for your images: $size."
        ask "Update only the images, without reinstalling JumpHUD?" || return 0
        start_images_only
    fi
    echo "  Downloading $size"
    rm -rf "$folder"
    for path in "${files[@]}"; do
        printf 'url = "https://raw.githubusercontent.com/%s/%s/%s"\noutput = "%s"\n' "$map_images" "$images_commit" "${path// /%20}" "$path"
    done > "$work/downloads"
    mkdir -p "$folder" && (cd "$folder" && curl -fsSL --fail-early --create-dirs -K "$work/downloads") || return 1
    for i in "${!files[@]}"; do [ "$(git_hash "$folder/${files[i]}")" = "${shas[i]}" ] || return 1; done
    for path in "${files[@]}"; do copy_to "$folder/$path" "$tf/$addon/$path" || return 1; done
    echo "  Updated tf/$addon"
}
get_map_images() {
    local folder="$tf/jumphud_download" new        # on the game's drive, as it's big. Deleted at the end
    rm -rf "$folder" && mkdir -p "$folder" || return 1
    local url="https://github.com/$map_images/archive/refs/heads/main.zip"
    echo "  Downloading $url"
    curl -fL -o "$folder/images.zip" "$url" || return 1     # GitHub doesn't send the zip's size, so a progress bar wouldn't work
    echo "  Unzipping"
    unzip -q -DD "$folder/images.zip" -d "$folder/new" || return 1
    new="$(hud_in "$folder/new")"
    [ -n "$new" ] || return 1
    mv "$new" "$tf/custom/#jumphud-tempus-map-images"      # the # makes TF2 read it before the HUD
}
# With "only", it asks to do this instead of a full update, and sets images_only if the player says yes
add_map_images() {
    local name size what=install question="Install it?"
    name="$(find_map_images)"
    title "Tempus loading screen images"
    if [ -n "$name" ]; then
        what=update
        if update_map_images "$name" "$1"; then rm -rf "$tf/jumphud_download"; return 0; fi
    elif list_map_images; then
        size="$(awk '{ size += $2 } END { printf "%.0f", size / 1048576 }' "$work/images")"
        echo "There's an add-on with loading screen images for every map on Tempus."
        [ -z "$1" ] || question="Install only this, without reinstalling JumpHUD?"
        ask "$question $size MB." || return 0
        [ -z "$1" ] || start_images_only
        if get_map_images; then echo "  Installed to tf/custom/#jumphud-tempus-map-images"; rm -rf "$tf/jumphud_download"; return 0; fi
    fi
    rm -rf "$tf/jumphud_download"
    echo "  Couldn't $what the images. JumpHUD itself is installed. You can get them from https://github.com/$map_images"
}


# ---- A newer updater -------------------------------------------------------------------------------------------------
# A release can need steps this updater doesn't know, so if it comes with a newer one, that one does the update.
# tools/updater.md lists what has to stay the same for this to work

# The version of the updater in a release, or 0 if it has none
read_updater_version() {
    local found
    found="$(sed -nE 's/^updater_version=([0-9]+).*/\1/p' "$1" 2>/dev/null | head -n 1)"
    echo "${found:-0}"
}
# Downloads the latest updater, which is small. Sets new to the folder it's in if it's newer than this one
find_new_updater() {
    local release=latest/download tag
    echo "Checking for a newer updater"
    new=""
    if [ -n "$pre_release" ]; then
        tag="$(newest_tag)"
        release="download/$tag"
    fi
    if curl -fsSL -o "$work/updater.zip" "https://github.com/itsmmarc/jumphud/releases/$release/jumphud-updater.zip" && unzip -q -DD "$work/updater.zip" -d "$work/new_updater"; then
        if [ "$(read_updater_version "$work/new_updater/updater/update.sh")" -gt "$updater_version" ]; then new="$work/new_updater"; fi
    else echo "  Couldn't check."; fi
    [ -n "$new" ]
}
# Runs the updater in $new, with the HUD's zip if it's already downloaded
start_new_updater() {
    local name options=(--handed-off --started-from "$started_from")
    [ -z "$tf" ] || options+=(--tf "$tf")
    if [ -n "$1" ]; then options+=(--zip "$1"); elif [ -n "$pre_release" ]; then options+=(--pre-release); fi
    [ -z "$old_zip" ] || options+=(--old-zip "$old_zip")
    echo "There's a newer updater, which will do the rest."
    trap : INT TERM         # the new updater handles these
    bash "$new/updater/update.sh" "${options[@]}" || exit
    [ ! -e "$started_from/../.git" ] || return 0

    # the updater that was started can be outside the HUD, where the update doesn't replace it
    for name in update.bat update.ps1 update.sh; do
        if [ -f "$started_from/$name" ] && [ -f "$new/updater/$name" ]; then
            cp "$new/updater/$name" "$started_from/$name" || echo "Couldn't update $started_from/$name."
        fi
    done
}


# ---- The update ------------------------------------------------------------------------------------------------------

update_hud() {
    local version="" latest_tag latest_url file path i hud_folder installed="" not_copied=()
    hud_folder="$(find_hud_folder)"
    hud="$tf/custom/$hud_folder"; old=""; edited=(); added=()
    [ ! -e "$hud/.git" ] || stop "Your $hud_folder folder is a Git checkout. Update it with git pull instead."

    title "Checking for the latest version"
    if [ -n "$zip" ]; then
        unzip_to "$zip" new || stop "$zip isn't a JumpHUD zip."
        latest_tag="v$(read_version "$(hud_in "$work/new")")"
    else
        if [ -n "$pre_release" ]; then get_release "tags/$(newest_tag)"; else get_release latest; fi || stop "Couldn't reach GitHub. Nothing was changed."
        latest_tag="$release_tag"; latest_url="$release_url"
    fi
    if [ -d "$hud" ]; then
        installed=yes
        version="$(read_version "$hud")"
        if [ -n "$version" ]; then echo "You have v$version. The latest version is $latest_tag."
        else echo "Couldn't find the version of the JumpHUD you have. The latest version is $latest_tag."; fi
    else echo "JumpHUD isn't installed. The latest version is $latest_tag."; fi

    local question="Download $latest_tag?" agreed=""
    if [ -n "$handed_off" ] && [ -n "$zip" ]; then agreed=yes; fi      # the older updater has already asked, and downloaded it
    if [ -n "$version" ] && [ "v$version" = "$latest_tag" ]; then
        if [ -z "$agreed" ]; then
            add_map_images only
            [ -z "$images_only" ] || return 0
            title "JumpHUD"
        fi
        question="You already have the latest version. Check your configs and binds are set up properly, and reinstall it?"
    fi
    [ -n "$agreed" ] || ask "$question" || stop "Nothing was changed."
    if [ -z "$zip" ]; then { download "$latest_url" "$work/new.zip" && unzip_to "$work/new.zip" new; } || stop "The download didn't work. Nothing was changed."; fi
    new="$(hud_in "$work/new")"
    if [ -z "$handed_off" ] && [ "$(read_updater_version "$new/updater/update.sh")" -gt "$updater_version" ]; then
        start_new_updater "${zip:-$work/new.zip}"
        return
    fi
    [ -d "$new/cfg/#user" ] || stop "$latest_tag is too old for this updater, which needs v3.1.0 or later. Nothing was changed."
    list_files "$new" > "$work/new_files"

    # finding the player's edits needs the version they have
    local merge="" also=""
    if [ -n "$version" ]; then
        title "Your edits"
        [ -n "$old_zip" ] || also=" This also downloads v$version to find them."
        if ask "Merge your edits to the HUD's files into the new version?$also"; then merge=yes; get_old_release "$version"; fi
    fi

    # what the player changed
    files=()
    local moved="$tf/custom/#jumphud_config/cfg/#user" found=()
    while read -r file; do      # the others have the player's commands already
        has_own_commands "$moved/$file" || files+=("$file")
    done < <({ list_files "$new/cfg/#user"; list_files "$hud/cfg/#user"; } | sort -u)
    find_player_configs
    # a config that was moved before but has none of the player's commands is only replaced if there's one that does
    found=("${files[@]}"); files=(); mine=()
    for file in "${found[@]}"; do
        path="$work/mine/$file"
        if [ -f "$moved/$file" ]; then
            if [ ! -f "$path" ] || ! has_commands "$path"; then continue; fi
            split_binds added "$moved/$file" > "$work/config"
            if [ -s "$work/config" ]; then      # the player's own binds go last, so they win
                { printf '\r\n'; cat "$path"; } >> "$work/config"
                must cp "$work/config" "$path"
            fi
        fi
        files+=("$file")
        [ ! -f "$path" ] || mine+=("$file")
    done
    if [ -d "$hud" ]; then
        title "What you changed"
        if [ -n "$old" ]; then
            mapfile -t edited < <(find_edited "$old")
            mapfile -t added < <(find_added "$old" | while read -r file; do [ -e "$new/$file" ] || echo "$file"; done)
        elif [ -n "$version" ] && [ -z "$merge" ]; then echo "Your edits to other HUD files won't be in the new version. Your whole old HUD will be in the backup."
        else echo "This updater can't tell which HUD files you changed. Your whole old HUD will be in the backup."; fi
        echo "Your configs, which will be kept: ${#mine[@]}"; show_list "${mine[@]}"
        if [ -n "$old" ]; then
            echo "Other HUD files you edited: ${#edited[@]}"; show_list "${edited[@]}"
            echo "Files you added to the HUD: ${#added[@]}"; show_list "${added[@]}"
        fi
        ask "Continue?" || stop "Nothing was changed."

        [ ${#edited[@]} -eq 0 ] || merge_edits
        if [ ${#added[@]} -gt 0 ]; then
            echo "If you've unzipped updates over an old version, the files you added can be leftovers from it, which can break the HUD."
            show_list "${added[@]}"
            if ask "Copy the ${#added[@]} files you added into the new version?"; then
                for file in "${added[@]}"; do must copy_to "$hud/$file" "$new/$file"; kept+=("$file (added by you)"); done
            else for file in "${added[@]}"; do not_copied+=("$file (added by you, and you chose not to copy it)"); done; fi
        fi
    fi

    local others=()
    mapfile -t others < <(find_other_huds "$hud_folder")
    if [ ${#others[@]} -gt 0 ]; then
        title "Other HUDs"
        echo "These other HUDs in tf/custom clash with JumpHUD, as TF2 mixes their files:"
        show_list "${others[@]}"
        if ask "Move them to tf/custom_backup?"; then move_huds=("${others[@]}")
        else echo "  They stay where they are. JumpHUD may not work until you move them."; fi
    fi

    title "Backup"
    wait_for_game_to_close
    backup="$tf/jumphud_backups/$(date +%Y-%m-%d_%H-%M-%S)"
    local class class_paths=() class_lines=()
    for class in $classes; do
        path="$(find_class_config "${class%:*}")"
        path="${path/#"custom/$hud_folder/"/custom/jumphud/}"
        if ! grep -qE "^[^/]*\bjh_${class#*:}_config\b" "$tf/$path" 2> /dev/null; then class_paths+=("$path"); class_lines+=("jh_${class#*:}_config"); fi
    done
    echo "Backing up your HUD, its saved settings and your class configs to $backup"
    must mkdir -p "$backup"
    [ "$hud_folder" = jumphud ] || backup_item "custom/$hud_folder"
    for path in custom/jumphud "custom/#jumphud_config" cfg/jumphud "${class_paths[@]}"; do
        case "$path" in custom/jumphud/*) ;; *) backup_item "$path" ;; esac
    done
    changing=yes        # from here on, stopping puts the backup back
    [ ${#move_huds[@]} -eq 0 ] || move_other_huds

    title "Your configs"
    echo "Your jumphud config goes in tf/custom/#jumphud_config/cfg/#user."
    for file in "${files[@]}"; do
        path="$work/mine/$file"
        [ -f "$path" ] || path="$new/cfg/#user/$file"
        [ ! -f "$path" ] || must copy_to "$path" "$tf/custom/#jumphud_config/cfg/#user/$file"
    done
    [ -z "$(list_files "$new" | comm -13 - "$work/new_files")" ] || stop "Some of the downloaded files are gone. Another program, like a cleaner, may have deleted them."
    must rm -r "$new/cfg/#user"      # so there is only one copy

    title "The HUD"
    ask "Install $latest_tag$([ ! -d "$hud" ] || echo ' in place of your HUD')?" || stop "The HUD wasn't replaced."
    wait_for_game_to_close
    [ ! -d "$hud" ] || must rm -r "$hud"
    must copy_to "$new" "$tf/custom/jumphud"

    local saves name new_name
    saves="$(find_old_saves)"
    if [ -n "$saves" ]; then
        while read -r name new_name; do printf '%s\r\n' "$new_name" > "$tf/cfg/jumphud/$name.txt" || stop "Couldn't write $name.txt."; done <<< "$saves"
    fi

    if [ ${#class_paths[@]} -gt 0 ]; then
        title "Class configs"
        echo "For your JumpHUD class configs to run on spawn, these files need one more line at the end:"
        for i in "${!class_paths[@]}"; do echo "    tf/${class_paths[i]}$([ -f "$tf/${class_paths[i]}" ] || echo ' (new file)'):  ${class_lines[i]}"; done
        if ask "Add them?"; then
            for i in "${!class_paths[@]}"; do
                path="$tf/${class_paths[i]}"
                must mkdir -p "$(dirname "$path")"
                if [ -s "$path" ] && [ -n "$(tail -c 1 "$path")" ]; then printf '\r\n' >> "$path"; fi     # the last line had no line end
                printf '%s\r\n' "${class_lines[i]}" >> "$path" || stop "Couldn't write $path."
            done
        fi
    fi
    set_keys
    changing=""

    title "Fonts"
    if ask "Install the HUD's fonts to ~/.local/share/fonts/jumphud? Linux needs this to show them."; then
        mkdir -p "$HOME/.local/share/fonts/jumphud"
        find "$tf/custom/jumphud/resource/scheme/fonts" \( -iname '*.ttf' -o -iname '*.otf' \) -exec cp {} "$HOME/.local/share/fonts/jumphud/" \;
        command -v fc-cache > /dev/null && fc-cache -f
    fi

    add_map_images

    title "Done: JumpHUD $latest_tag is installed"
    if [ ${#redo[@]} -gt 0 ]; then
        echo "These edits aren't in the new version. Your files are in the backup if you want to redo them:"
        printf '    %s\n' "${redo[@]}"
    fi
    echo "Your configs:  $tf/custom/#jumphud_config/cfg/#user"
    echo "Your backup:   $backup"
    if [ -n "$installed" ]; then
        redo+=("${not_copied[@]}")
        save_log "$([ -n "$version" ] && echo "v$version" || echo "unknown version")" "$latest_tag"
    fi
    echo "To go back to it, run bash update.sh --undo in the HUD's updater folder."
}

undo_update() {
    local last="" folder
    for folder in "$tf"/jumphud_backups/*/; do [ ! -f "$folder/items.txt" ] || last="${folder%/}"; done
    [ -n "$last" ] || stop "There's no backup to go back to."
    echo "The last backup is from $(basename "$last"). These go back to how they were then:"
    sed -E 's#^(old|new|moved) #    tf/#; s/\|.*//' "$last/items.txt"
    ask "Go back to it? What you have now is kept in the backup's before_undo folder." || stop "Nothing was changed."
    wait_for_game_to_close
    must restore_backup "$last"
    echo "Done."
}

main() {
    local undo=""
    tf=""; zip=""; old_zip=""; pre_release=""; handed_off=""
    while [ $# -gt 0 ]; do
        case "$1" in
            --undo)    undo=yes ;;
            --pre-release) pre_release=yes ;;
            --tf)      tf="$(cd "$2" && pwd)" || exit 1; shift ;;
            --zip)     zip="$(realpath "$2")"; shift ;;
            --old-zip) old_zip="$(realpath "$2")"; shift ;;
            --handed-off)   handed_off=yes ;;               # these two are set by an older updater that started this one
            --started-from) started_from="$2"; shift ;;
            *) echo "I don't know the option $1. The options are at the top of update.sh."; exit 1 ;;
        esac
        shift
    done
    echo "JumpHUD updater"
    for tool in curl unzip; do command -v $tool > /dev/null || stop "This needs $tool. Install it with your package manager, then try again."; done
    trap 'rm -rf "$work" "${tf:-$work}/jumphud_download"' EXIT
    trap 'stop "Cancelled."' INT TERM
    cd /        # this folder may get replaced
    if [ -z "$undo$zip$handed_off" ] && find_new_updater; then start_new_updater; return; fi
    [ -n "$tf" ] || find_tf
    if [ -n "$undo" ]; then undo_update; else update_hud; fi
}
main "$@"; exit
