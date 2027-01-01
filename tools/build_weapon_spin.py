"""Builds models/vgui/ui_class01.mdl: an invisible model with a slowly spinning weapon_bone.

RocketLauncherModel and StickyLauncherModel in resource/ui/classselection_base.res attach the game's launchers to it.
It replaces the stock class menu backdrop because CModelPanel only loads models the server precaches.
Usage: python tools/build_weapon_spin.py (uses studiomdl from the game's bin/; restart TF2 afterwards)
"""
import math
import shutil
import subprocess
import tempfile
from pathlib import Path

HUD = Path(__file__).resolve().parent.parent
STUDIOMDL = HUD.parents[2] / "bin" / "studiomdl.exe"
NAME = "vgui/ui_class01"

SECONDS = 12  # per turn
FRAMES = 24  # keyframes per turn, the game blends between them

# weapon_bone relative to the middle of the weapon's mesh, so it spins about its middle
WEAPONS = {
    "rocketlauncher": (7.41, 0, -4.77),
    "stickybomb_launcher": (-8.57, -1.86, 1.18),
}

GAMEINFO = """"GameInfo"
{
	game "build"
	FileSystem
	{
		SteamAppId 440
		SearchPaths
		{
			game+mod |gameinfo_path|.
		}
	}
}
"""

NODES = 'version 1\nnodes\n0 "spin" -1\n1 "weapon_bone" 0\nend\n'


def animation(offset):
    lines = ["skeleton"]
    for i in range(FRAMES + 1):  # the last frame repeats the first, as looping sequences need
        lines += [
            f"time {i}",
            f"0 0 0 0 0 0 {math.radians(360 * i / FRAMES):.6f}",
            "1 {} {} {} 1.570796 0 1.570796".format(*offset),  # lays the weapon flat
        ]
    return NODES + "\n".join(lines + ["end", ""])


def main():
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        (tmp / "gameinfo.txt").write_text(GAMEINFO)
        # attached models only draw if this one has a mesh, so give it a hidden triangle
        corners = "".join(f"0 {x} {y} 0 0 0 1 0 0\n" for x, y in ((0, 0), (0.1, 0), (0, 0.1)))
        (tmp / "mesh.smd").write_text(
            NODES + "skeleton\ntime 0\n0 0 0 0 0 0 0\n1 0 0 0 0 0 0\nend\n"
            "triangles\ntoolsnodraw\n" + corners + "end\n"
        )
        qc = [
            f'$modelname "{NAME}.mdl"',
            '$cdmaterials "tools"',
            '$body "body" "mesh.smd"',
            '$bonemerge "weapon_bone"',
        ]
        for name, offset in WEAPONS.items():
            (tmp / f"{name}.smd").write_text(animation(offset))
            qc.append(f'$sequence "{name}" "{name}.smd" fps {FRAMES / SECONDS} loop')
        (tmp / "spin.qc").write_text("\n".join(qc) + "\n")
        subprocess.run([STUDIOMDL, "-nop4", "-game", tmp, "spin.qc"], cwd=tmp, check=True)
        for ext in (".mdl", ".vvd", ".dx90.vtx"):
            out = HUD / "models" / (NAME + ext)
            out.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(tmp / "models" / (NAME + ext), out)


if __name__ == "__main__":
    main()
