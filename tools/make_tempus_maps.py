# Builds the #jumphud_tempus_maps add-on's map images: a loading screen picture for every Tempus map.
#   git clone --depth 1 --filter=blob:none --sparse https://github.com/wfzq/Open-Tempus-Network-Database <dir>
#   git -C <dir> sparse-checkout set map-backgrounds
#   python tools/make_tempus_maps.py <dir>/map-backgrounds
#
# The images (MIT, Open Tempus Network Database) are 1920 x 1080 JPGs named <map>.jpg. While a map loads, the game looks for
# vgui/maps/menu_photos_<map> (lower case) and, if it exists, shows it in statsummary.res's MapInfo > MapImage
# (CTFStatsSummaryPanel::OnMapLoad); the add-on's statsummary.res stretches that panel over the whole screen.
# Each image gets:
#   materials/vgui/logos/jh/tempus/<map>.vtf          stretched to 2048 x 1024, DXT1, no mips (1 MiB), as
#                                                       make_backgrounds.py does for the menu backgrounds
#   materials/vgui/maps/menu_photos_<map>.vmt          pointing at it
# The VTFs are under logos/, like jumphud's, which sv_pure servers allow; the VMTs have to sit in vgui/maps/, which they don't
# (untested what a pure server does with them during the load).
# Existing VTFs are skipped, so a rerun only converts maps new to the database; --force rebuilds them all.
import argparse
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from PIL import Image

from vtf import HUD, write_vtf_photo

ADDON = HUD.parent / "#jumphud_tempus_maps"
VTF_DIR = ADDON / "materials" / "vgui" / "logos" / "jh" / "tempus"
VMT_DIR = ADDON / "materials" / "vgui" / "maps"
SIZE = (2048, 1024)
SKIP = set()   # database images that aren't maps (none so far)
VMT = """// {map}'s loading screen image (Open Tempus Network Database, MIT), made by jumphud/tools/make_tempus_maps.py
"UnlitGeneric"
{{
	"$baseTexture" "vgui/logos/jh/tempus/{map}"
	"$vertexcolor" 1
	"$vertexalpha" 1
	"$ignorez" 1
	"$no_fullbright" 1
	"$nolod" 1
}}
"""


def build(src, force):
    name = src.stem.lower()
    vtf = VTF_DIR / f"{name}.vtf"
    (VMT_DIR / f"menu_photos_{name}.vmt").write_text(VMT.format(map=name), encoding="utf-8")
    if vtf.exists() and not force:
        return name, False
    with Image.open(src) as im:
        write_vtf_photo(vtf, im.convert("RGB").resize(SIZE, Image.LANCZOS), compress=True)
    return name, True


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("images", type=Path, help="the database's map-backgrounds folder")
    ap.add_argument("--force", action="store_true", help="rebuild VTFs that already exist")
    args = ap.parse_args()
    srcs = sorted(p for p in args.images.iterdir() if p.suffix.lower() in (".jpg", ".jpeg", ".png") and p.stem.lower() not in SKIP)
    if not srcs:
        sys.exit(f"no images in {args.images}")
    VTF_DIR.mkdir(parents=True, exist_ok=True)
    VMT_DIR.mkdir(parents=True, exist_ok=True)
    made = 0
    with ThreadPoolExecutor() as pool:   # the DXT1 encoding runs in magick processes, so threads are enough
        for i, (name, new) in enumerate(pool.map(lambda p: build(p, args.force), srcs), 1):
            made += new
            if new:
                print(f"[{i}/{len(srcs)}] {name}", flush=True)
    keep = {p.stem.lower() for p in srcs}
    stale = [p for p in VTF_DIR.glob("*.vtf") if p.stem not in keep]
    print(f"{len(srcs)} maps, {made} converted" + (f"; not in the database any more: {', '.join(p.stem for p in stale)}" if stale else ""))


if __name__ == "__main__":
    main()
