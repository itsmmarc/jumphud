# Checks the HUD Settings menu's animations (menu_anims.py) without the game: opens every section, clicks its buttons in
# many orders by running their real commands (aliases, logged files, events), and after each click compares every panel
# with what a reload would show from the logged files.
# Usage, from the HUD root, after build_settings_menu.py:  python tools/check_menu_anims.py [clicks per section] [seed]
import random
import re
import sys
from collections import Counter
from multiprocessing import Pool
from pathlib import Path

HUD = Path(__file__).resolve().parent.parent
TOKEN = re.compile(r'"([^"]*)"|([{}])|([^\s"{}]+)')
ANIMATED = {"bgcolor": "bgcolor_override", "fgcolor": "fgcolor"}     # an animation's name for a key, where it differs
IGNORED = {"controlname", "command", "actionsignallevel", "sound_depressed"}
ROOT = ("mainmenuoverride",)
MENU = ROOT + ("safemode",)


def read(path):
    return re.sub(r"(?m)(^|\s)//.*$", "", Path(path).read_text(encoding="utf-8"))


def flatten(text):
    """KeyValues text -> ({panel path: {key: value}}, its #base files). The first value of a key wins."""
    bases = re.findall(r'"?#base"?\s+"?([^\s"]+)', text)
    text = re.sub(r'"?#base"?\s+"?[^\s"]+"?', "", text)
    toks = [m.group(1) if m.group(1) is not None else m.group(2) or m.group(3) for m in TOKEN.finditer(text)]
    out, path, i = {}, [], 0
    while i < len(toks):
        if toks[i] == "}":
            path.pop()
            i += 1
        elif toks[i + 1] == "{":
            path.append(toks[i].lower())
            out.setdefault(tuple(path[1:]), {})
            i += 2
        else:
            out[tuple(path[1:])].setdefault(toks[i].lower(), toks[i + 1])
            i += 2
    assert not path, text[:200]
    return out, bases


ALIASES, LINES = {}, {}
for f in [*sorted((HUD / "cfg/jh/settings").rglob("*.cfg")), HUD / "cfg/jh/menu/settings_menu.cfg", HUD / "cfg/jh/menu/settings_menu_logs.cfg"]:
    for name, body in re.findall(r'(?m)^\s*alias\s+"?([^\s"]+)"?\s+"(.*?)"', f.read_text(encoding="utf-8", errors="replace")):
        ALIASES[name.lower()] = body
EVENTS = {n: [[w.strip('"') for w in re.findall(r'"[^"]*"|\S+', ln)] for ln in body.strip().splitlines()] for n, body in re.findall(
    r"event (\S+)\s*\{(.*?)\n\}", read(HUD / "scripts/animations/hudanimations_settings_menu.txt"), re.S)}
STATE = re.findall(r"jumphud/(\w+)\.txt", read(HUD / "resource/ui/mainmenu_settings_state.res"))
MAIN = flatten(read(HUD / "resource/ui/mainmenu_settings.res"))[0]
_files = {}


def split_file(base):
    if base not in _files:
        _files[base] = flatten(read(HUD / base.split("custom/", 1)[1].split("/", 1)[1]))[0]
    return _files[base]


class Game:
    def __init__(self, cheats=True):
        self.aliases, self.files, self.log = dict(ALIASES), {}, None
        self.cheats, self.reloads, self.ran = cheats, 0, set()
        self.names, self.names_for = {}, None
        self.reload()

    # what a reload shows: the logged files in their order (the first value wins), what they #base, then the menu
    def target(self):
        layers = []
        for f in STATE:
            text = self.files.get(f, "")
            if text.strip():
                tree, bases = flatten(text)
                layers += [tree] + [split_file(b) for b in bases]
        out = {p: dict(v) for p, v in MAIN.items()}
        for tree in reversed(layers):
            for p, v in tree.items():
                out.setdefault(p, {}).update(v)
        # a logged file can name panels of a list that isn't loaded: they don't exist
        return {p: v for p, v in out.items() if p == () or p == ROOT or "controlname" in v or p[-1] in ("scrollbar", "slider")}

    def reload(self):
        self.reloads += 1
        self.st = self.target()
        self.later = []
        self.colours = {p: {k: v[k] for k in ANIMATED.values() if k in v} for p, v in self.st.items()}
        self.seen = {p for p in self.st if self.shown(p)}

    def frames(self):
        """The next frames: a panel shown for the first time gets its colours from the .res (its scheme settings are only
        applied then), whatever an animation set, then the delayed events run."""
        def show():
            for p in self.st:
                if p not in self.seen and self.shown(p):
                    self.seen.add(p)
                    self.st[p].update(self.colours[p])
        show()
        for name, at in self.later:
            self.event(name, at)
        self.later = []
        show()

    def index(self):
        if self.names_for is not self.st:
            self.names_for, self.names = self.st, {}
            for p in self.st:
                self.names.setdefault(p[-1] if p else "", []).append(p)
        return self.names

    def find(self, name, at):
        hits = [p for p in self.index().get(name.lower(), ()) if len(p) > len(at) and p[:len(at)] == at]
        assert len(hits) <= 1, f"{len(hits)} panels named {name} below {'/'.join(at)}"
        return hits[0] if hits else None

    def event(self, name, at=ROOT):
        """Runs an event like the game: what one event starts runs after what's already waiting."""
        queue = [(name, at)]
        while queue:
            name, at = queue.pop(0)
            assert name in EVENTS, f"no event {name}"
            self.ran.add(name)
            for cmd, *a in EVENTS[name]:
                if cmd == "RunEvent":
                    (queue if float(a[1]) == 0 else self.later).append((a[0], at))
                elif cmd == "RunEventChild":
                    child = ROOT if a[0] == "MainMenuOverride" else self.find(a[0], at)
                    if child:
                        queue.append((a[1], child))
                elif cmd == "FireCommand":
                    self.run(a[1].removeprefix("engine "))
                else:
                    p = self.find(a[0], at)
                    if p and cmd == "SetVisible":
                        self.st[p]["visible"] = a[1]
                    elif p:
                        assert cmd == "Animate", cmd
                        key = a[1].lower()
                        self.st[p][ANIMATED.get(key, key)] = a[2]

    def run(self, text, depth=0):
        assert depth < 40, text
        assert len(text) <= 511, f"{len(text)} characters: {text[:80]}"
        for c in text.split(";"):
            word, _, rest = c.strip().partition(" ")
            word = word.lower()
            if word == "alias":
                name, _, body = rest.strip().partition(" ")
                self.aliases[name.lower()] = body.strip()
            elif word in self.aliases:
                self.run(self.aliases[word], depth + 1)
            elif word == "sixense_write_bindings":
                self.files[rest.split("/")[-1].removesuffix(".txt")] = ""
            elif word == "con_logfile":
                self.log = rest.split("/")[-1].removesuffix(".txt")
            elif word == "console_unlog":
                self.log = None
            elif word == "echo":
                if self.log:
                    self.files[self.log] = self.files.get(self.log, "") + rest + "\n"
            elif word == "exec":
                if rest.startswith("jumphud/"):
                    for line in self.files.get(rest.split("/")[-1].removesuffix(".txt"), "").splitlines():
                        self.run(line, depth + 1)
            elif word == "testhudanim":
                if self.cheats and rest.startswith("JH_M_"):
                    self.event(rest)
            elif word == "hud_reloadscheme":
                self.reload()
            else:
                assert not word.startswith("jh_m_"), f"no alias {word}"

    def shown(self, p):
        return all(self.st[p[:i]].get("visible", "1") == "1" for i in range(2, len(p) + 1) if p[:i] in self.st)

    def buttons(self):
        """The buttons that can be clicked: with a popover open, only its own and what closes it."""
        out = [p for p, v in self.st.items() if v.get("command", "").startswith("engine ") and "jh_m_" in v["command"]
               and "safemode 0" not in v["command"] and "speedomenu" not in v["command"] and self.shown(p)]     # not what closes the menu
        opened = [p for p in self.st if p[-1:] and p[-1].startswith("pop_") and self.shown(p)]
        assert len(opened) <= 1, f"two popovers are open: {opened}"
        if opened:
            out = [p for p in out if p[:len(opened[0])] == opened[0] or p[-1] in ("catch", "framecatch")]
        return out

    def differences(self):
        want = self.target()
        assert want.keys() == self.st.keys(), f"panels {list(want.keys() ^ self.st.keys())[:3]}"
        closed = [p for p, v in want.items() if p[-1:] and p[-1].startswith("pop_") and v.get("visible", "1") == "0"]
        bad = []
        for p, v in want.items():
            have = self.st[p]
            if v == have:
                continue
            hidden = next((c for c in closed if p[:len(c)] == c), None)
            for k in {*v, *have} - IGNORED:
                a, b = have.get(k, "1" if k == "visible" else None), v.get(k, "1" if k == "visible" else None)
                # inside a closed popover, and where it was, don't matter: opening it sets them
                if a != b and not (hidden and (p != hidden or k in ("xpos", "ypos")) and not k.startswith("no")):
                    bad.append(f"{'/'.join(p[2:])} {k}: {a}, a reload shows {b}")
        return bad


def touches(event, view):
    """Whether an event changes something in the section's list."""
    base = re.search(r"hudsettings/(\w+)\.res", ALIASES[view])
    return base and any(c[1].lower() == f"list_{base.group(1)}" for run in EVENTS[event] if run[0] == "RunEventChild"
                        for c in EVENTS[run[2]])


def check(view, clicks, seed):
    rng = random.Random(seed)
    g = Game()
    g.run("jh_m_probe")
    assert g.aliases["jh_m_refresh"] == "jh_m_refresh_later", "the probe didn't turn the animations on"
    g.run(f"{view}; jh_m_pop_clear; hud_reloadscheme")
    here = g.files.get("jh_m_view", "")
    done, slow, late_ok = Counter(), Counter(), 0
    views = {v["command"] for v in g.st.values() if re.search(r"engine jh_m_view_", v.get("command", ""))}
    for n in range(clicks):
        options = [p for p in g.buttons() if g.st[p]["command"] not in views and (p, g.st[p]["command"])]
        low = min(done[p] for p in options)
        p = rng.choice([p for p in options if done[p] == low])
        done[p] += 1
        cmd = g.st[p]["command"]
        before, files = g.reloads, dict(g.files)
        g.run(cmd.removeprefix("engine "))
        g.frames()
        bad = g.differences()
        assert not bad, f"{view}: {'/'.join(p[2:])} ({cmd}):\n  " + "\n  ".join(bad[:6])
        assert g.files.get("jh_m_view", "") == here
        if g.reloads > before:
            slow[re.search(r"(?<=body/)\w+|pop_\w+|menu/\w+", "/".join(p)).group(0)] += 1
        elif any(g.files.get(f, "") != files.get(f, "") for f in g.files if f not in ("jh_m_pop", "jh_m_psel")):
            assert g.aliases["jh_m_late"], f"{cmd}: nothing reloads the HUD when the menu closes"
    # the colours the clicks didn't get to, run like their buttons do
    tint = next((m.group(0) for v in g.st.values() if (m := re.search(r"jh_m_tint_\w+(?=; jh_m_refresh)", v.get("command", "")))), "")
    g.run("jh_m_pop_clear; testhudanim JH_M_close")
    for pick in [a for a in g.aliases if re.fullmatch(r"jh_m_\w+_p_\w+", a)]:
        event = "JH_M_" + pick[5:].replace("_p_", "_")
        if event in EVENTS and event not in g.ran and touches(event, view):
            g.run(f"{pick}; testhudanim JH_M_close; {tint}")
            g.frames()
            bad = g.differences()
            assert not bad, f"{pick}:\n  " + "\n  ".join(bad[:6])
    # without cheats, every click has to reload
    h = Game(cheats=False)
    h.run("jh_m_probe")
    h.run(f"{view}; jh_m_pop_clear; hud_reloadscheme")
    for n in range(min(clicks, 60)):
        p = rng.choice([p for p in h.buttons() if h.st[p]["command"] not in views])
        before, cmd = h.reloads, h.st[p]["command"]
        h.run(cmd.removeprefix("engine "))
        assert h.reloads > before or p == MENU + ("catch",), f"{view}: without cheats, {cmd} doesn't reload"
        assert p == MENU + ("catch",) or not h.differences()
    # closing the menu gives the HUD the settings
    if g.aliases["jh_m_late"]:
        before = g.reloads
        g.run(next(v["command"] for v in g.st.values() if "safemode 0" in v.get("command", "") and "jh_m_late" in v["command"]).removeprefix("engine "))
        assert g.reloads > before
    left = [p for p in g.buttons() if not done[p] and g.st[p]["command"] not in views]
    return view, len(done), sum(done.values()), len(left), dict(slow), g.ran


def job(a):
    try:
        return check(*a)
    except AssertionError as e:
        return a[0], str(e)


if __name__ == "__main__":
    clicks = int(sys.argv[1]) if len(sys.argv) > 1 else 400
    seed = int(sys.argv[2]) if len(sys.argv) > 2 else 0        # another one clicks in other orders
    views = [a for a in ALIASES if re.fullmatch(r"jh_m_view_\w+", a) and not re.search(r"_(c\d+|clear|log)$", a)]
    ran, failed, total = set(), 0, 0
    with Pool(6) as pool:
        for r in pool.imap(job, [(v, clicks, seed * 1000 + i) for i, v in enumerate(views)]):
            if len(r) == 2:
                failed += 1
                print("FAILED", r[1])
                continue
            view, buttons, n, left, slow, events = r
            total += n
            ran |= events
            print(f"{view[10:]}: {buttons} buttons, {left} not clicked{', reloads: ' + str(slow) if slow else ''}")
    missed = sorted(e for e in EVENTS if not re.fullmatch(r"JH_M_\d+", e) and e not in ran)
    print(f"{total} clicks, {failed} sections failed; {len(EVENTS)} events, {len(missed)} picks never clicked {missed[:12]}")
    sys.exit(bool(failed))
