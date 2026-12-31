# HUD animation events that show a change in the HUD Settings menu without hud_reloadscheme. Used by
# build_settings_menu.py, which writes them to scripts/animations/hudanimations_settings_menu.txt.
#
# They're made from the same changes as the logged files, so what a click shows is what the next reload shows. A file only
# holds what differs from the default, so an option's event also puts back everything the setting's other options change.
#
# Animations find panels by name (the first match anywhere below the panel an event runs on, ignoring case), and names
# like Fill and On repeat, so an event goes down with RunEventChild through names that are unique where it looks.
#
# An animation can only set what's in ANIMATED. For anything else (text, images, fonts, positions that are a fraction of
# the parent) stack() makes a copy of the panel for each value, and the options change which copy shows.
from menu_kit import Panel

ANIMATED = {"BGColor_Override": "BgColor", "FGColor": "FgColor", "XPos": "XPos", "YPos": "YPos", "Wide": "Wide", "Tall": "Tall"}
SIZES = {"XPos", "YPos", "Wide", "Tall"}
COLOURS = {"BGColor_Override", "FGColor"}
# TF2 sets a panel's colours from the .res when it first shows (its scheme settings aren't applied while it's hidden), over
# what an animation set. So an event sets its colours again after these times, and jh_m_tint_<section> runs the colours
# picked since the last reload again after every click that may show something (build_settings_menu.py)
AGAIN = (0.01, 0.06)


def can_animate(panel, key, value):
    if key == "Visible":
        return True
    if key in SIZES:
        return isinstance(value, int) and isinstance(panel.keys.get(key), int)
    return key in ANIMATED


def subtree(panel):
    yield panel
    for c in panel.children:
        yield from subtree(c)


def _copy(panel, copies):
    """A copy of panel and what's in it. copies: id(original) -> its copies, added to."""
    new = Panel(panel.name, panel.keys["ControlName"])
    new.keys = dict(panel.keys)
    copies.setdefault(id(panel), []).append(new)
    for c in panel.children:
        sub = _copy(c, copies)
        sub.parent = new
        new.children.append(sub)
    return new


def index(logs):
    """id(panel) -> the (log, alias) options that change it, so stack() needn't go through every file each time."""
    out = {}
    for log in logs:
        for alias, changes in log.values.items():
            for p, _, _ in changes:
                out.setdefault(id(p), {})[(log.name, alias)] = log
    return out


def stack(panel, log, touched):
    """Replaces what log changes on panel that can't be animated: panel goes in a box the size of its parent (<name>_V, so
    its own position and size still work), with a copy of it for each other value. Every logged file that changes something
    in it then changes it in each copy. touched: index()."""
    keys = sorted({k for changes in log.values.values() for p, k, v in changes
                   if p is panel and not can_animate(p, k, v)})
    keys += sorted({k for changes in log.values.values() for p, k, v in changes if p is panel and k in SIZES} - set(keys)) \
        if SIZES.intersection(keys) else []
    default = tuple(panel.keys.get(k) for k in keys)
    picked = {}
    for alias, changes in log.values.items():
        new = {k: v for p, k, v in reversed(changes) if p is panel and k in keys}
        if new:
            picked[alias] = tuple(new.get(k, d) for k, d in zip(keys, default))
    variants = [default, *dict.fromkeys(v for v in picked.values() if v != default)]
    parent, at = panel.parent, panel.parent.children.index(panel)
    top = Panel(panel.name + "_V", "EditablePanel", 0, 0, "f0", "f0", panel.keys.get("ZPos", 0),
                MouseInputEnabled=int("Button" in panel.keys["ControlName"]))
    top.keys["Visible"] = panel.keys.get("Visible", 1)
    assert not any(c.name == top.name for c in parent.children), top.name
    copies = {}
    shown = [panel]
    panel.keys["Visible"] = 1
    for i, values in enumerate(variants[1:], 1):
        c = _copy(panel, copies)
        c.name = f"{panel.name}_{i}"
        c.keys.update(zip(keys, values), FieldName=c.name, Visible=0)
        shown.append(c)
    for c in shown:
        c.parent = top
        top.children.append(c)
    parent.children[at] = top
    top.parent = parent
    options = {}
    for i in {id(panel), *copies}:
        options |= touched.get(i, {})
    options |= {(log.name, alias): log for alias in picked}
    for (_, alias), other in options.items():
        out = []
        for p, k, v in other.values[alias]:
            if p is panel and k == "Visible":
                out.append((top, k, v))
            elif p is panel and other is log and k in keys:
                continue
            else:
                out.append((p, k, v))
                out += [(c, k, v) for c in copies.get(id(p), ())]
        if other is log and picked.get(alias, default) != default:
            out += [(shown[0], "Visible", 0), (shown[variants.index(picked[alias])], "Visible", 1)]
        other.values[alias][:] = out
        for p, _, _ in out:
            touched.setdefault(id(p), {})[(other.name, alias)] = other
    return len(variants)


def stack_all(log, touched):
    """Stacks every panel the log changes in a way animations can't."""
    todo = {}
    for changes in log.values.values():
        for p, k, v in changes:
            if not can_animate(p, k, v):
                todo[id(p)] = p
    for p in todo.values():
        stack(p, log, touched)


def _names(panel):
    """How many panels below this one have each name."""
    counts = {}
    for p in subtree(panel):
        if p is not panel:
            counts[p.name.lower()] = counts.get(p.name.lower(), 0) + 1
    return counts


class Events:
    """The events. root: the SafeMode panel, with the panels build_settings_menu.py splits off still in place."""

    def __init__(self, root, logs):
        self.root = root
        self.lines = []
        self.made = {}         # an event's body -> its name, so equal ones are only written once
        self.counts = {}       # id(panel) -> _names(panel)
        self.ways = {}         # id(panel) -> hops(panel)
        self.owners = {}       # (id(panel), key) -> the logged files that change it
        for log in logs:
            for changes in log.values.values():
                for p, k, v in changes:
                    self.owners.setdefault((id(p), k), set()).add(log.name)

    def hops(self, panel):
        """The panels to go through from the root to panel: each name is unique below the one before it. Always through the
        list it's in, so a list that isn't loaded costs no search, or the preview column."""
        if id(panel) in self.ways:
            return self.ways[id(panel)]
        chain, p = [], panel
        while p is not self.root:
            chain.append(p)
            p = p.parent
            assert p is not None, f"{panel.name} isn't in {self.root.name}"
        chain.reverse()        # from just below the root down to panel
        out, at = [], self.root
        while chain:
            if id(at) not in self.counts:
                self.counts[id(at)] = _names(at)
            counts = self.counts[id(at)]
            i = next((i for i, c in enumerate(chain) if c.name.startswith("List_") or c.name == "PreviewColumn"), None)
            if i is None:
                i = next((i for i in range(len(chain) - 1, -1, -1) if counts[chain[i].name.lower()] == 1), None)
            assert i is not None and counts[chain[i].name.lower()] == 1, f"no unique name on the way to {'/'.join(panel.path())}"
            out.append(chain[i])
            at, chain = chain[i], chain[i + 1:]
        self.ways[id(panel)] = out
        return out

    def _event(self, node, name=None, also=()):
        """Writes the event for one panel's part of the changes ({"lines": [...], "children": {name: node}})."""
        body = [*node["lines"], *also]
        for child, sub in node["children"].items():
            body.append(f"\tRunEventChild {child} {self._event(sub)} 0")
        key = tuple(body)
        if name is None:
            if key in self.made:
                return self.made[key]
            name = self.made[key] = f"JH_M_{len(self.made)}"
        self.lines += [f"event {name}", "{", *body, "}"]
        return name

    def add(self, name, changes, runs=()):
        """An event that makes these (panel, key, value) changes, then runs other events. The first change for a panel's key
        wins, as in the files."""
        top, done = {"lines": [], "children": {}}, set()
        for p, k, v in changes:
            if (id(p), k) in done:
                continue
            done.add((id(p), k))
            assert can_animate(p, k, v), f"{name}: an animation can't set {k} to {v} ({'/'.join(p.path())})"
            node, way = top, self.hops(p)
            for h in way[:-1]:
                node = node["children"].setdefault(h.name, {"lines": [], "children": {}})
            if k == "Visible":
                node["lines"].append(f"\tSetVisible {p.name} {int(v)} 0")
            else:
                value = f'"{v}"' if " " in str(v) else v       # an RGBA colour
                node["lines"].append(f"\tAnimate {p.name} {ANIMATED[k]} {value} Linear 0 0")
        # straight to the lists and the preview column (their names are only used once): one event less for every pick
        in_menu = {n: c for n, c in top["children"].items() if n.startswith("List_") or n == "PreviewColumn"}
        for n in in_menu:
            del top["children"][n]
        if top["lines"] or top["children"]:
            in_menu[self.root.name] = top
        self._event({"lines": [], "children": {"MainMenuOverride": {"lines": [], "children": in_menu}} if in_menu else {}}, name,
                    [f"\tRunEvent {r}" + ("" if " " in r else " 0") for r in runs])

    def option(self, name, log, alias, runs=(), among=None):
        """The event for one of a setting's options (log.values[alias]). among: the options it's one of, if not all."""
        among = among or list(log.values)
        full = list(log.values[alias])
        for a in among:
            for p, k, v in log.values[a]:
                others = self.owners[(id(p), k)] - {log.name}
                assert not others, f"{log.name}: {others} also changes {k} of {'/'.join(p.path())}"
                assert k in p.keys, f"{log.name}: {'/'.join(p.path())} has no default {k}"
                full.append((p, k, p.keys[k]))
        colours = [c for c in full if c[1] in COLOURS]
        if colours:
            self.add(f"{name}_t", colours)
            full = [c for c in full if c[1] not in COLOURS]
            runs = [*runs, f"{name}_t", *(f"{name}_t {t}" for t in AGAIN)]
        self.add(name, full, runs)
