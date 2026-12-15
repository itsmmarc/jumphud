# Makes the main menu, loading screen and inventory backgrounds from screenshots, and scripts/chapterbackgrounds.txt.
#   python tools/make_backgrounds.py
#
# The game picks one name from chapterbackgrounds.txt at launch and draws console/<name>_widescreen on a screen 16:10 or
# wider, console/<name> on a narrower one. Each background in BACKGROUNDS gets:
#   <name>_widescreen.vtf  the whole image stretched to 4096 x 2048 (4 MiB)
#   <name>.vtf             a centre 4:3 crop at 2048 x 2048 (2 MiB)
#   a VMT for each (copied from Valve's)
# DXT1 with no mips. Compared with BGR888 on 2026-12-11 (ImageMagick's encoder, see vtf.py): 41-46 dB PSNR at 1440p,
# no visible difference even brightened, since the screenshots are busy enough to hide the 4 x 4 blocks.
# loading_bg stays uncompressed BGR888 (96 MiB): its frames are 95-99% near-black gradients, which DXT1 mottles and
# tints (red and purple lost on the dark walls).
#
# loading_bg (statsummary.res's loading screen) is one 4096 x 2048 VTF with a frame per image (LOADING_OLD, then LOADING's), and its VMT
# shows a random one. UniformNoise gives a new number every frame, so the VMT keeps one ($pick) and takes a new one only
# when map time (CurrentTime) drops from over 1 second to under it, which happens once at the start of each load.
# Measured 2026-12-11 (listen server): map time stays under 1 s for the first ~20 s of a load, then steps up. About 20 s
# in, the game also resets the material's variables to their starting values, which counts as a first draw and picks
# again, so most loads switch image once, ~7 s before the end. Nothing in a VMT survives that reset.
from pathlib import Path

from PIL import Image

from vtf import HUD, write_vtf_photo

ASSETS = Path("D:/Gaming/TF2 Stuff/Assets/Backgrounds")
SHOTS = Path("D:/Marcus/Desktop/bgs/mainmenu")
BACKGROUNDS = {   # background_<name>: its image, in chapterbackgrounds.txt's order. None: no original found, the VTFs
                  # are kept as they are (only the VMTs are written)
    "ambition": None,   # only a decode of the DXT1 VTF exists (E:/Files/_DEV/jumphud bgs/ambition.png); both of
                        # its VTFs are that 4096 x 2048 image, so narrow screens get it squashed, not cropped
    "wamps": ASSETS / "wamps_bg2.jpg",
    "orbital": SHOTS / "20250620232354_1.jpg",
    "kestrel": SHOTS / "20251204173533_1.jpg",
    "nautica": SHOTS.parent / "jump_nautica_rc8_2.png",
}
LOADING = Path("D:/Marcus/Desktop/bgs/loading")
LOADING_OLD = ASSETS / "wampsloading_new2.jpg"   # the HUD's earlier loading screen, kept as the first frame
LOADING_SKIP = {"20250628150518_1.jpg",   # left out to keep loading_bg.vtf under GitHub's 100 MB file limit (5 frames is 120 MiB)
                "lilith.png"}             # removed 2026-12-15
ITEMS = Path("D:/Marcus/Desktop/bgs/inventory/stratos.png")   # console/items_bg: the inventory background (inventorybackground_base.res)
VMT = """"UnlitGeneric"
{{
	"$baseTexture" "console/{texture}"
	"$vertexcolor" 1
	"$vertexalpha" 1
	"$ignorez" 1
	"$no_fullbright" "1"
	"$nolod" "1"
}}
"""
CONSOLE = HUD / "materials" / "console"
LOADING_VMT = """// the loading screen: a random frame, picked again for each map (made by tools/make_backgrounds.py)
"UnlitGeneric"
{{
	"$baseTexture"			"console/loading_bg"
	"$vertexalpha"			"1"
	"$alpha"				"1"
	"$translucent"			"1"
	"$vertexcolor"			"1"
	"$frame"				"0"

	"$now"					"0"
	"$last"					"99999"		// map time when it last drew; far ahead, so the first draw picks
	"$was"					"0"
	"$zero"					"0"
	"$one"					"1"
	"$noise"				"0"
	"$pick"					"0"
	"Proxies"
	{{
		"CurrentTime"		{{ "resultVar" "$now" }}
		"UniformNoise"		{{ "minVal" "0" "maxVal" "{top}" "resultVar" "$noise" }}
		"LessOrEqual"		{{ "srcVar1" "$now" "srcVar2" "$one" "lessEqualVar" "$last" "greaterVar" "$zero" "resultVar" "$was" }}	// $was: $last if time is under 1 s now, else 0
		"LessOrEqual"		{{ "srcVar1" "$was" "srcVar2" "$one" "lessEqualVar" "$pick" "greaterVar" "$noise" "resultVar" "$pick" }}	// it just dropped under 1 s: a new load, pick again
		"Equals"			{{ "srcVar1" "$now" "resultVar" "$last" }}
		"Int"				{{ "srcVar1" "$pick" "resultVar" "$frame" }}
	}}
}}
"""


def wide(im):
    """A centre 16:9 crop of an image wider than 16:9 (lilith.png is 2.1:1), so stretching it to the screen doesn't squash it."""
    w, h = im.size
    cw = round(h * 16 / 9)
    return im.crop(((w - cw) // 2, 0, (w - cw) // 2 + cw, h)) if w > cw + 2 else im


def background(name, src):
    for suffix in ("_widescreen", ""):
        (CONSOLE / f"{name}{suffix}.vmt").write_text(VMT.format(texture=name + suffix), encoding="utf-8")
    if not src:
        print(f"console/{name}: VMTs only")
        return
    im = Image.open(src).convert("RGB")
    w, h = im.size
    cw = round(h * 4 / 3)
    narrow = im.crop(((w - cw) // 2, 0, (w - cw) // 2 + cw, h))
    for suffix, img, size in (("_widescreen", im, (4096, 2048)), ("", narrow, (2048, 2048))):
        write_vtf_photo(CONSOLE / f"{name}{suffix}.vtf", img.resize(size, Image.LANCZOS), compress=True)
    print(f"{src.name} -> console/{name}")


names = []
for name, src in BACKGROUNDS.items():
    background(f"background_{name}", src)
    names.append(f"background_{name}")
loading = [LOADING_OLD] + sorted(p for p in LOADING.iterdir()
                                if p.suffix.lower() in (".jpg", ".jpeg", ".png", ".tga") and p.name not in LOADING_SKIP)
write_vtf_photo(CONSOLE / "loading_bg.vtf",
                [wide(Image.open(p).convert("RGB")).resize((4096, 2048), Image.LANCZOS) for p in loading])
(CONSOLE / "loading_bg.vmt").write_text(LOADING_VMT.format(top=len(loading) - 0.001), encoding="utf-8")
print(f"{', '.join(p.name for p in loading)} -> console/loading_bg, {len(loading)} frames")

write_vtf_photo(CONSOLE / "items_bg.vtf", wide(Image.open(ITEMS).convert("RGB")).resize((4096, 2048), Image.LANCZOS),
                compress=True)
print(f"{ITEMS.name} -> console/items_bg")

entries = "".join(f'\t{i}\t"{n}"\n' for i, n in enumerate(names, 1))
(HUD / "scripts" / "chapterbackgrounds.txt").write_text(
    "// the main menu backgrounds: one is picked at launch (made by tools/make_backgrounds.py)\n"
    f'"chapters"\n{{\n{entries}}}\n"BackgroundMaps"\n{{\n{entries}}}\n', encoding="utf-8")
print(f"scripts/chapterbackgrounds.txt: {len(names)} backgrounds")
