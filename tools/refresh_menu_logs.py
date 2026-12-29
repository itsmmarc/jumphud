"""Rewrite the HUD Settings menu's logged picks (tf/cfg/jumphud/jh_m_*.txt) with the current aliases.

A rebuild that renames or moves preview panels, or moves a setting to another section, leaves old picks pointing at panels that no longer exist, so the preview
shows defaults until each setting is picked again. This finds, for every jh_m_<setting>.txt, the pick alias in
cfg/jh/menu/settings_menu*.cfg whose output has the same control state (the part before the preview's keys), and writes what
that alias writes now. The game isn't needed (RCON can't log anyway: echo output goes to the RCON client); run
hud_reloadscheme afterwards. Only the menu's own jh_m_ files are written, never the HUD's settings.

    python tools/refresh_menu_logs.py          (from the HUD folder; -n lists what would change without writing)
"""
import re
import sys
from pathlib import Path

HUD = Path(__file__).resolve().parent.parent
LOGS = HUD.parent.parent / "cfg" / "jumphud"
CFGS = [HUD / "cfg/jh/menu/settings_menu.cfg", HUD / "cfg/jh/menu/settings_menu_logs.cfg"]
SKIP = {"jh_m_view", "jh_m_pop"}     # the open section and popover: rewritten by every click

aliases = {}
for m in re.finditer(r'(?m)^alias\s+"?([\w.]+)"?\s+"(.*)"', "\n".join(c.read_text(encoding="utf-8") for c in CFGS)):
    aliases.setdefault(m.group(1), m.group(2))
log_of = {}     # jh_m_x_log -> its file
for name, body in aliases.items():
    m = re.fullmatch(r"con_logfile cfg/jumphud/(jh_m_\w+)\.txt", body.strip())
    if m:
        log_of[name] = m.group(1)


def simulate(alias):
    """{file: text} that alias writes, following the menu's own aliases."""
    files, cur = {}, [None]

    def run(body, depth):
        for cmd in body.split(";"):
            cmd = cmd.strip()
            word = cmd.split(" ", 1)[0] if cmd else ""
            if word == "echo" and cur[0]:
                files[cur[0]] += cmd[5:] + "\n"
            elif word in log_of:
                cur[0] = log_of[word]
                files.setdefault(cur[0], "")
            elif word == "console_unlog":
                cur[0] = None
            elif word.endswith("_clear") and word[:-6] + "_log" in log_of:
                files[log_of[word[:-6] + "_log"]] = ""
            elif word in aliases and depth < 20:
                run(aliases[word], depth + 1)
    run(aliases[alias], 0)
    return files


def control_part(text):
    """The selection state: everything before the preview's keys, without whitespace or the closing braces (a pick
    logged before the preview existed ends right after it). Which list and section the row is in is left out, so a pick
    still matches after its setting moves to another section."""
    state = re.sub(r"\s+", "", text.split("PreviewColumn")[0]).rstrip("}")
    return re.sub(r"\b(List|Sec)_\w+\{", r"\1{", state)


writers = {}    # file -> [(alias, its output)]
for name in aliases:
    if name.endswith(("_log", "_clear")):
        continue
    for f, text in simulate(name).items():
        if f not in SKIP and text:
            writers.setdefault(f, []).append((name, text))

dry = "-n" in sys.argv
changed = 0
for f, cands in sorted(writers.items()):
    path = LOGS / f"{f}.txt"
    if not path.exists() or not path.read_text(encoding="utf-8", errors="replace").strip():
        continue    # empty: the default, which needs no log
    old = path.read_text(encoding="utf-8", errors="replace")
    match = [(a, t) for a, t in cands if control_part(t) == control_part(old)]
    if not match and f.endswith("_o"):
        # a colour picker's pick (jh_m_c<k>s_<colour>): the pickers are numbered in order, so a rebuild can change the <k>
        pick = lambda text: re.sub(r"^jh_m_c\d+s_", "", text.strip())   # noqa: E731
        match = [(a, t) for a, t in cands if pick(t) == pick(old)]
    if not match:
        print(f"?? {f}: no alias gives its control state (left alone)")
        continue
    alias, text = match[0]
    if re.sub(r"\s+", "", text) != re.sub(r"\s+", "", old):
        changed += 1
        print(f"{'would rewrite' if dry else 'rewrote'} {f} ({alias})")
        if not dry:
            path.write_text(text, encoding="utf-8")
print(f"{changed} log(s) {'to refresh' if dry else 'refreshed'}")
