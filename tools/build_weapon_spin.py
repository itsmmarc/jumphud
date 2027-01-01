"""Builds models/vgui/ui_class01.mdl: an invisible model with a slowly spinning weapon_bone.

The weapon models in resource/ui/classselection_models.res and classselection_models_casual.res attach the game's weapons to it.
It replaces the stock class menu backdrop because CModelPanel only loads models the server precaches.
Skin 1 shows a medigun without its hose, copied from the game's: CModelPanel can't turn the hose's bodygroup off.
Usage: python tools/build_weapon_spin.py (uses studiomdl from the game's bin/; restart TF2 afterwards)
"""
import math
import shutil
import struct
import subprocess
import tempfile
from pathlib import Path

HUD = Path(__file__).resolve().parent.parent
STUDIOMDL = HUD.parents[2] / "bin" / "studiomdl.exe"
NAME = "vgui/ui_class01"
VPK = HUD.parents[2] / "bin" / "vpk.exe"
MISC_VPK = HUD.parents[1] / "tf2_misc_dir.vpk"
MEDIGUN = "models/weapons/c_models/c_medigun/c_medigun"

SECONDS = 12  # per turn
FRAMES = 24  # keyframes per turn, the game blends between them

# weapon_bone relative to the middle of the weapon's mesh, so it spins about its middle
WEAPONS = {
    "rocketlauncher": (7.41, 0, -4.77),
    "stickybomb_launcher": (-8.57, -1.86, 1.18),
    "scattergun": (-8.16, 0, -2.11),
    "flamethrower": (-26.53, 0.48, 4.76),
    "minigun": (-25.54, 3.08, 12.89),
    "wrench": (-9.92, -0.05, 1.99),
    "medigun": (-12.04, 0, 2.83),  # without its hose
    "sniperrifle": (-14.08, -0.76, -6.25),
    "knife": (-4.6, 0, -0.14),
}
# Lays the weapon flat. Melee weapons point along another axis
FLAT, FLAT_MELEE = "1.570796 0 1.570796", "3.141593 0 1.570796"
MELEE = ("wrench", "knife")
# weapon_bone_l relative to weapon_bone. The medigun hangs from it, and so does a part of the flamethrower
BONE_L = {"flamethrower": (0, -12.745, -1.486)}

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

NODES = 'version 1\nnodes\n0 "spin" -1\n1 "weapon_bone" 0\n2 "weapon_bone_l" 1\nend\n'


def animation(offset, flat, bone_l):
    lines = ["skeleton"]
    for i in range(FRAMES + 1):  # the last frame repeats the first, as looping sequences need
        lines += [
            f"time {i}",
            f"0 0 0 0 0 0 {math.radians(360 * i / FRAMES):.6f}",
            "1 {} {} {} {}".format(*offset, flat),
            "2 {} {} {} 0 0 0".format(*bone_l),
        ]
    return NODES + "\n".join(lines + ["end", ""])


def medigun_triangles(folder):
    """The first bodygroup (the gun, not the hose) of the game's medigun at full detail, as .smd triangles."""
    exts = (".mdl", ".vvd", ".dx90.vtx")
    for ext in exts:
        (folder / MEDIGUN).parent.mkdir(parents=True, exist_ok=True)
        subprocess.run([VPK, "x", MISC_VPK, MEDIGUN + ext], cwd=folder, check=True)
    mdl, vvd, vtx = ((folder / (MEDIGUN + ext)).read_bytes() for ext in exts)

    def ints(data, at, count=1):
        return struct.unpack_from(f"<{count}i", data, at)

    # the .vvd stores vertices sorted by level of detail, the fixups put them in the order the .vtx counts in
    fixups, fixup_at, vertex_at = ints(vvd, 48, 3)
    order = []
    for i in range(fixups):
        _, first, count = ints(vvd, fixup_at + 12 * i, 3)
        order += range(first, first + count)

    def vertex(i):
        # 16 bytes of bone weights, then position, normal and uv
        return struct.unpack_from("<8f", vvd, vertex_at + 48 * (order[i] if fixups else i) + 16)

    # first model of the first bodygroup in both files
    part = ints(mdl, 236)[0]
    model = part + ints(mdl, part + 12)[0]
    meshes, mesh_at, _, model_vertices = ints(mdl, model + 72, 4)
    vtx_part = ints(vtx, 32)[0]
    vtx_model = vtx_part + ints(vtx, vtx_part + 4)[0]
    lod = vtx_model + ints(vtx, vtx_model + 4)[0]
    vtx_meshes = lod + ints(vtx, lod + 4)[0]

    lines = []
    for m in range(meshes):
        start = model_vertices // 48 + ints(mdl, model + mesh_at + 116 * m + 12)[0]
        mesh = vtx_meshes + 9 * m
        groups, groups_at = ints(vtx, mesh, 2)
        for g in range(groups):
            group = mesh + groups_at + 25 * g
            _, verts_at, count, indices_at = ints(vtx, group, 4)
            indices = struct.unpack_from(f"<{count}H", vtx, group + indices_at)
            corners = [vertex(start + struct.unpack_from("<H", vtx, group + verts_at + 9 * i + 4)[0]) for i in indices]
            for i in range(0, count, 3):
                lines.append("spinner")
                for x, y, z, nx, ny, nz, u, v in reversed(corners[i : i + 3]):  # .smd winds the other way
                    lines.append(f"1 {x:.6f} {y:.6f} {z:.6f} {nx:.6f} {ny:.6f} {nz:.6f} {u:.6f} {1 - v:.6f}")
    return "\n".join(lines) + "\n"

# "$model" keeps the game from printing an error for each model on every frame
VMT = """// made by tools/build_weapon_spin.py
"UnlitGeneric"
{
	"$basetexture" "vgui/logos/jh/blank"
	"$model" 1
	"$translucent" 1
	"$alpha" 0
}
"""


def main():
    (HUD / "materials/vgui/logos/jh/classmenu/spinner.vmt").write_text(VMT)
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        (tmp / "gameinfo.txt").write_text(GAMEINFO)
        # attached models only draw if this one has a mesh, so give it a see-through triangle
        corners = "".join(f"0 {x} {y} 0 0 0 1 0 0\n" for x, y in ((0, 0), (0.1, 0), (0, 0.1)))
        (tmp / "mesh.smd").write_text(
            NODES + "skeleton\ntime 0\n0 0 0 0 0 0 0\n1 0 0 0 0 0 0\n2 0 0 0 0 0 0\nend\n"
            "triangles\nspinner\n" + corners + medigun_triangles(tmp) + "end\n"
        )
        qc = [
            f'$modelname "{NAME}.mdl"',
            '$cdmaterials "vgui/logos/jh/classmenu"',
            f'$cdmaterials "{Path(MEDIGUN).parent.as_posix()}"',
            '$texturegroup "skins" { { "spinner" } { "c_medigun" } }',
            '$body "body" "mesh.smd"',
            '$bonemerge "weapon_bone"',
            '$bonemerge "weapon_bone_l"',
        ]
        for name, offset in WEAPONS.items():
            (tmp / f"{name}.smd").write_text(animation(offset, FLAT_MELEE if name in MELEE else FLAT, BONE_L.get(name, (0, 0, 0))))
            qc.append(f'$sequence "{name}" "{name}.smd" fps {FRAMES / SECONDS} loop')
        (tmp / "spin.qc").write_text("\n".join(qc) + "\n")
        subprocess.run([STUDIOMDL, "-nop4", "-game", tmp, "spin.qc"], cwd=tmp, check=True)
        for ext in (".mdl", ".vvd", ".dx90.vtx"):
            out = HUD / "models" / (NAME + ext)
            out.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(tmp / "models" / (NAME + ext), out)


if __name__ == "__main__":
    main()
