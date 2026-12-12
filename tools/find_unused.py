"""List HUD files that nothing at runtime reads.

    python tools/find_unused.py            # grouped list
    python tools/find_unused.py --json out.json

Builds a reference graph over the HUD's tracked files and walks it from the roots:
  - files that replace a game file (paths listed in the game's VPKs or loose in tf/)
  - files TF2 runs or loads by name itself (AUTO, GAME_LOADED below)
Edges are any token in a text file that resolves to a HUD file: #base lines, "image" paths (under
materials/vgui/), VMT textures and includes, exec lines, paths aliases echo into logs
(../../custom/jumphud/...), chapterbackgrounds names, $pixshader names, and the .vmt names inside .pcf
particle files. Files in tools/, .github/ and *.md are not runtime: their references are shown but
don't count.

A hit is a candidate, not a verdict: grep the name before deleting (a path built at runtime from
pieces won't be found).
"""
import json, os, posixpath, re, struct, subprocess, sys
from collections import defaultdict

HUD = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TF = os.path.dirname(os.path.dirname(HUD))          # tf/
GAME = os.path.dirname(TF)                          # Team Fortress 2/
HUDNAME = os.path.basename(HUD).lower()
VPKS = ["tf/tf2_misc_dir.vpk", "tf/tf2_textures_dir.vpk", "tf/tf2_sound_misc_dir.vpk",
        "tf/tf2_sound_vo_english_dir.vpk", "hl2/hl2_misc_dir.vpk", "hl2/hl2_textures_dir.vpk",
        "hl2/hl2_sound_misc_dir.vpk", "platform/platform_misc_dir.vpk"]

# Run by the game itself.
AUTO = {"cfg/autoexec.cfg", "cfg/valve.rc", "info.vdf", "cfg/game_overrides.cfg"} | {
    f"cfg/{c}.cfg" for c in "scout soldier pyro demoman heavyweapons engineer medic sniper spy listenserver server".split()}
# Loaded by name by maps, vscripts, items or the engine, but not shipped in the VPKs.
GAME_LOADED = {
    "resource/chat_english.txt", "sound/vo/null.wav", "resource/tug_of_war/tug_of_war_hud.res",
    *(f"resource/ui/{n}.res" for n in (
        "arenaplayercounter carrier_boss_bar cp_powerhouse_event_hud hudarenavscript huditemeffectmeter_action "
        "hudobjectivearenahybrid hudpddrowned krampus_boss_bar trickortreathud vsh_hud vsh_hud_hell vsh_hud_maul "
        "watergatehud").split()),
}

TEXT = {".res", ".txt", ".cfg", ".vmt", ".vdf", ".rc", ".lst", ".md", ".py", ".inc", ".fxc", ".json",
        ".mjs", ".sh", ".ps1", ".html", ".yml"}
EXTS = ["", "b.vcs", ".vmt", ".vtf", ".res", ".txt", ".cfg", ".wav", ".mp3", ".ttf", ".otf", ".vcs", ".pcf"]
PREFIXES = ["", "materials/", "materials/vgui/", "materials/console/", "cfg/", "sound/", "resource/",
            "scripts/", "shaders/fxc/"]
TOKEN = re.compile(r"[A-Za-z0-9_\-./\\$%:#]+")


def read_vpk(path):
    out = set()
    with open(path, "rb") as f:
        _sig, ver, tree = struct.unpack("<III", f.read(12))
        if ver == 2:
            f.read(16)
        data = f.read(tree)
    i = 0

    def s():
        nonlocal i
        j = data.index(b"\0", i)
        r = data[i:j].decode("latin1")
        i = j + 1
        return r

    while ext := s():
        while d := s():
            while n := s():
                pre = struct.unpack("<H", data[i + 4:i + 6])[0]
                i += 18 + pre
                out.add(((n if d == " " else d + "/" + n) + "." + ext).lower())
    return out


def game_files():
    g = set()
    for v in VPKS:
        p = os.path.join(GAME, v)
        if os.path.exists(p):
            g |= read_vpk(p)
    for sub in ["resource", "scripts", "cfg", "materials", "sound", "particles"]:
        for root, _, names in os.walk(os.path.join(TF, sub)):
            for fn in names:
                g.add(os.path.relpath(os.path.join(root, fn), TF).replace("\\", "/").lower())
    return g


def candidates(src, t):
    t = t.replace("\\", "/").lower()
    if not t.startswith(".."):
        t = t.strip("./")
    srcdir = posixpath.dirname(src.lower())
    bases = set()
    # #base paths resolve against the real folder (tf/custom/<hud>/<dir>)
    phys = posixpath.normpath(posixpath.join(f"tf/custom/{HUDNAME}", srcdir, t))
    if phys.startswith(f"tf/custom/{HUDNAME}/"):
        bases.add(phys[len(f"tf/custom/{HUDNAME}/"):])
    elif phys.startswith("tf/"):
        bases.add(phys[3:])
    bases.add(posixpath.normpath(posixpath.join(srcdir, t)))
    # paths echoed into logs in tf/cfg/<hud>/: ../../custom/<hud>/...
    if f"custom/{HUDNAME}/" in t:
        bases.add(posixpath.normpath(t.split(f"custom/{HUDNAME}/", 1)[1]))
    n = posixpath.normpath(t).lstrip("/")
    for pre in PREFIXES:
        bases.add(posixpath.normpath(pre + n))
    for b in bases:
        b2 = re.sub(r"\.(vmt|vtf)$", "", b)
        for e in EXTS:
            yield b + e
            yield b2 + e


def tokens(path):
    ext = os.path.splitext(path)[1].lower()
    if ext == ".pcf":
        data = open(path, "rb").read()
        return {m.decode("latin1") for m in re.findall(rb"[A-Za-z0-9_/\\.\-]+\.vmt", data)}
    if ext not in TEXT:
        return set()
    return set(TOKEN.findall(open(path, encoding="utf-8", errors="replace").read()))


def main():
    files = subprocess.run(["git", "ls-files"], cwd=HUD, capture_output=True, text=True).stdout.splitlines()
    files = [f for f in files if f and os.path.exists(os.path.join(HUD, f))]
    low = {f.lower(): f for f in files}
    game = game_files()

    edges = defaultdict(set)
    for f in files:
        for t in tokens(os.path.join(HUD, f)):
            if len(t) < 3 or not re.search(r"[a-z]", t, re.I):
                continue
            for c in candidates(f, t):
                if c in low and low[c] != f:
                    edges[f].add(low[c])
    # TF2 loads <background>_widescreen next to each chapterbackgrounds entry
    for f in files:
        m = re.match(r"(materials/console/.+)_widescreen\.vmt$", f, re.I)
        if m and (m.group(1) + ".vmt").lower() in low:
            edges[low[(m.group(1) + ".vmt").lower()]].add(f)

    meta = {f for f in files if f.startswith(("tools/", ".github/", ".git")) or f.endswith(".md")}
    roots = {f for f in files if f.lower() in game or f.lower() in AUTO or f.lower() in GAME_LOADED}
    reach, stack = set(roots), list(roots)
    while stack:
        for t in edges[stack.pop()]:
            if t not in reach and t not in meta:
                reach.add(t)
                stack.append(t)

    rev = defaultdict(set)
    for s, ts in edges.items():
        for t in ts:
            rev[t].add(s)
    unused = sorted(f for f in files if f not in reach and f not in meta)

    if "--json" in sys.argv:
        out = sys.argv[sys.argv.index("--json") + 1]
        json.dump([{"file": f, "referenced_by": sorted(rev[f])} for f in unused], open(out, "w"), indent=1)
    print(f"{len(files)} files, {len(roots)} roots, {len(reach)} reached, {len(unused)} unused\n")
    folder = None
    for f in unused:
        d = posixpath.dirname(f)
        if d != folder:
            print(f"{d or '.'}/")
            folder = d
        refs = sorted(rev[f])
        print(f"  {posixpath.basename(f)}" + (f"   <- {', '.join(refs)[:120]}" if refs else ""))


if __name__ == "__main__":
    main()
