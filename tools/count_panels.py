# Counts the panels each setting row and popover makes in a generated menu .res, by control type, to find what's worth
# merging. Usage, from the HUD root: python tools/count_panels.py [file.res ...] (default: the settings menu and its sections)
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

HUD = Path(__file__).resolve().parent.parent
paths = [Path(a) for a in sys.argv[1:]] or [HUD / "resource/ui/mainmenu_settings.res",
                                            *sorted((HUD / "resource/ui/hudsettings").glob("*.res"))]


def parse(tokens, i):
    """Returns ({name: [children dicts]}, next index); a panel is a dict with its keys and '_children'."""
    node = {"_children": []}
    while i < len(tokens):
        word, brace = tokens[i]
        if brace == "}":
            return node, i + 1
        if tokens[i + 1][1] == "{":
            child, i = parse(tokens, i + 2)
            child["_name"] = word
            node["_children"].append(child)
        else:
            node[word] = tokens[i + 1][0]
            i += 2
    return node, i


root = {"_children": []}
for path in paths:
    text = re.sub(r"//[^\n]*", "", path.read_text(encoding="utf-8"))
    root["_children"] += parse(re.findall(r'"([^"]*)"|([{}])', text), 0)[0]["_children"]


def count(p):
    return 1 + sum(count(c) for c in p["_children"])


def walk(p):
    yield p
    for c in p["_children"]:
        yield from walk(c)


data = json.loads((HUD / "tools/mockup_settings.json").read_text(encoding="utf-8"))
kind = {}
for page in data["pages"]:
    for sec in page["sections"]:
        for g in sec["groups"]:
            for s in g["settings"]:
                kind[s["id"]] = s.get("control") or s["type"]
rows, pops = defaultdict(list), defaultdict(list)
for p in walk(root):
    if p.get("_name") == "Body":
        for r in p["_children"]:
            if r["_name"] in kind:
                rows[kind[r["_name"]]].append((r["_name"], count(r)))
    n = p.get("_name", "")
    if n.startswith("Pop_") and n[4:] in kind:
        pops[kind[n[4:]]].append((n[4:], count(p)))
    elif n.startswith("Pop_Picker"):         # a shared colour picker (build_settings_menu.shared_color)
        pops["color picker"].append((n[4:], count(p)))
total = sum(1 for _ in walk(root)) - 1
print(f"{len(paths)} files: {total} panels")
for title, table in (("rows", rows), ("popovers", pops)):
    print(f"\n{title}: type, count, panels each (min-max), total")
    for k, v in sorted(table.items(), key=lambda kv: -sum(n for _, n in kv[1])):
        ns = [n for _, n in v]
        print(f"  {k:12s} {len(v):3d}  {min(ns):4d}-{max(ns):<4d} {sum(ns):6d}")
