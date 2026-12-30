"""Builds how the input display's keys light up. It writes:
  cfg/jh/binds/skeys.cfg                 the aliases that send which keys are held
  materials/vgui/logos/jh/skeys/lit_*    the materials that read it and show or hide each key's lit panel (resource/ui/skeys_base.res)
Method from https://github.com/fishcrit/tf2-hud-inputdisplay: the WaterLOD proxy lets a material read r_cheapwaterstart and
r_cheapwaterend, so the held keys go after their decimal point, in thousandths, plus 1 so there's always a signal. Maps set these
too, but only to whole numbers: the materials ignore those and keep the last signal. Unlike testhudanim, it works without sv_cheats.
There are two groups of keys, one per command, as every combination in a group needs its own alias.
Usage, from the HUD root: python tools/build_skeys.py
"""
from pathlib import Path

HUD = Path(__file__).resolve().parent.parent
MATERIALS = "vgui/logos/jh/skeys"
CTAP_MS = 50        # how long a ctap lights duck

# group: letter in the alias names, command, its whole number, material variable, keys (bit 0 first)
MOVE = ("m", "r_cheapwaterend", 2000, "$cheapwaterenddistance", ["forward", "left", "back", "right"])
ACT = ("a", "r_cheapwaterstart", 1000, "$cheapwaterstartdistance", ["jump", "duck", "attack", "attack2"])
CTAP_BIT = 16       # in ACT: a ctap presses and releases duck too fast to be drawn, so each one flips this instead
# The game's rounded corner texture each key uses (8x800corner1-4: top left, top right, bottom right, bottom left)
CORNERS = {"attack": 1, "attack2": 2, "jump": 3, "duck": 4}


def write(path, lines):
    with open(HUD / path, "w", encoding="utf-8", newline="\r\n") as f:
        f.write("\n".join(lines) + "\n")


def states(group):
    letter, command, whole, _, keys = group
    out = []
    count = CTAP_BIT * 2 if group is ACT else 1 << len(keys)
    for n in range(count):
        parts = [f"alias jh_sk_send_{letter} {command} {whole}.{n + 1:03d}", "jh_sk_send"]
        for bit, key in enumerate(keys):
            held = n >> bit & 1
            parts.append(f"alias jh_sk_{key}_1 " + ("jh_sk_none" if held else f"jh_sk_{letter}{n + (1 << bit)}"))
            parts.append(f"alias jh_sk_{key}_0 " + (f"jh_sk_{letter}{n - (1 << bit)}" if held else "jh_sk_none"))
        if group is ACT:
            parts.append(f"alias jh_sk_ctap jh_sk_{letter}{n ^ CTAP_BIT}")
        line = f'alias jh_sk_{letter}{n} "{"; ".join(parts)}"'
        assert len(line) <= 510, (len(line), line)
        out.append(line)
    return out


def config():
    return [
        "// The input display's signal, made by tools/build_skeys.py. Materials can read r_cheapwaterstart and r_cheapwaterend, so the keys",
        "// held go after their decimal point. Method from https://github.com/fishcrit/tf2-hud-inputdisplay. It doesn't need sv_cheats.",
        "// jh_sk_<key>_1 is a key going down and jh_sk_<key>_0 is it coming up. They're run by cfg/jh/binds/keys.cfg.",
        'alias jh_sk_none ""',
        "",
        "// Both are sent each time, so the water stays right after a map changes them. Nothing is sent while the display is off",
        "// (cfg/jh/settings/speedo_toggles.cfg).",
        'alias jh_sk_send_on "jh_sk_send_a; jh_sk_send_m"',
        "alias jh_sk_send jh_sk_none",
        "",
        "// Movement. Keys held: " + ", ".join(f"{k} {1 << i}" for i, k in enumerate(MOVE[4])),
        *states(MOVE),
        "",
        "// The rest. Keys held: " + ", ".join(f"{k} {1 << i}" for i, k in enumerate(ACT[4]))
        + f". Each ctap adds or removes {CTAP_BIT}",
        *states(ACT),
        "",
        "jh_sk_m0",
        "jh_sk_a0",
        "alias jh_sk_send jh_sk_send_on",
    ]


def signal_vars():
    return [
        "    $cheapwaterstartdistance 0.0",
        "    $cheapwaterenddistance 0.0",
        "    $fraction 0.0",
        "    $fractionmax 1.0",
        "    $signalmin 0.0005",
        "    $signal 0.0",
        "    $zero 0.0",
        "    $scale 1000.0",
        "    $half 0.5",
        "    $two 2.0",
        "    $held 0.0",
        "    $rest 0.0",
    ]


def split(bit, result):
    """result = 1 if $held has this bit, else 0."""
    return [
        f'        Divide {{ srcVar1 $held srcVar2 $bit{bit} resultVar {result} }}',
        f'        Int {{ srcVar1 {result} resultVar {result} }}',
        f'        Divide {{ srcVar1 {result} srcVar2 $two resultVar $rest }}',
        '        Int { srcVar1 $rest resultVar $rest }',
        '        Multiply { srcVar1 $rest srcVar2 $two resultVar $rest }',
        f'        Subtract {{ srcVar1 {result} srcVar2 $rest resultVar {result} }}',
    ]


def material(group, key, corner):
    var, bit = group[3], 1 << group[4].index(key)
    ctap = key == "duck"
    look = [f'    $basetexture "vgui/hud/8x800corner{corner}"', "    $alphatest 1", "    $alphatestreference 0.1"] if corner \
        else ['    $basetexture "vgui/white"']
    out = ["// Made by tools/build_skeys.py", '"UnlitGeneric"', "{", *look,
           "    $translucent 1 $vertexcolor 1 $vertexalpha 1 $ignorez 1 $no_fullbright 1",
           "    $alpha 0.0      // 1 while the key is held", "", *signal_vars(), f"    $bit{bit} {bit}.0", "    $lit 0.0"]
    if ctap:
        out += [f"    $bit{CTAP_BIT} {CTAP_BIT}.0", "    $one 1.0", "    $flip 0.0", "    $lastflip 0.0", "    $change 0.0", "    $now 0.0",
                "    $ctaptime -100000.0", "    $since 0.0", f"    $ctaphold {CTAP_MS}.0     // how long a ctap lights the key, in ms"]
    out += ["", "    Proxies", "    {",
            "        // The signal from cfg/jh/binds/skeys.cfg is after the decimal point: the held keys plus 1, in thousandths",
            "        WaterLOD { dummy 0 }",
            f"        Frac {{ srcVar1 {var} resultVar $fraction }}",
            "        // Some maps use numbers too big for Frac, so count those as no fraction",
            "        LessOrEqual { srcVar1 $fraction srcVar2 $fractionmax lessEqualVar $fraction greaterVar $zero resultVar $fraction }",
            "        // No fraction: the map set it, so keep the last signal",
            "        LessOrEqual { srcVar1 $fraction srcVar2 $signalmin lessEqualVar $signal greaterVar $fraction resultVar $signal }",
            "        // 0.002 -> 2 -> 1.5 -> 1: the half keeps float rounding from reaching the next number",
            "        Multiply { srcVar1 $signal srcVar2 $scale resultVar $held }",
            "        Subtract { srcVar1 $held srcVar2 $half resultVar $held }",
            "        Int { srcVar1 $held resultVar $held }",
            "        // This key's bit", *split(bit, "$lit")]
    if ctap:
        out += ["        // Each ctap flips a bit: light up for $ctaphold after a flip", *split(CTAP_BIT, "$flip"),
                "        LinearRamp { rate 1000 initialValue 0 resultVar $now }",
                "        Subtract { srcVar1 $flip srcVar2 $lastflip resultVar $change }",
                "        Abs { srcVar1 $change resultVar $change }",
                "        Equals { srcVar1 $flip resultVar $lastflip }",
                "        LessOrEqual { srcVar1 $change srcVar2 $half lessEqualVar $ctaptime greaterVar $now resultVar $ctaptime }",
                "        Subtract { srcVar1 $now srcVar2 $ctaptime resultVar $since }",
                "        Abs { srcVar1 $since resultVar $since } // the clock restarts on a new map",
                "        LessOrEqual { srcVar1 $since srcVar2 $ctaphold lessEqualVar $one greaterVar $lit resultVar $lit }"]
    return out + ["        Equals { srcVar1 $lit resultVar $alpha }", "    }", "}"]


def main():
    write("cfg/jh/binds/skeys.cfg", config())
    for group in (MOVE, ACT):
        for key in group[4]:
            write(f"materials/{MATERIALS}/lit_{key}.vmt", material(group, key, None))
            if key in CORNERS:
                write(f"materials/{MATERIALS}/lit_{key}_corner.vmt", material(group, key, CORNERS[key]))
    write(f"materials/{MATERIALS}/blank.vmt",
          ["// Made by tools/build_skeys.py. Draws nothing: the corners a key's lit corner panel doesn't use",
           '"UnlitGeneric"', "{", '    $basetexture "vgui/white"', "    $translucent 1 $vertexcolor 1 $vertexalpha 1 $ignorez 1",
           "    $alpha 0", "}"])


if __name__ == "__main__":
    main()
