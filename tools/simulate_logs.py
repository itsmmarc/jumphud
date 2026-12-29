# Checks a generated menu without the game: plays aliases (their echo output, as the game would log it), merges the logged
# files over the .res like #base does (logged keys win), and writes the merged .res, which preview_res.py can draw.
# Usage, from the HUD root:
#   python tools/simulate_logs.py <cfg> <res> <merged.res> <alias> [<alias> ...]
#   e.g. python tools/simulate_logs.py cfg/jh/dev/settings_test.cfg resource/ui/mainmenu_settings_test.res out.res jh_settest_show
import re, sys
from pathlib import Path
cfg = Path(sys.argv[1]).read_text()
aliases = dict(re.findall(r'^alias (\S+) "(.*)"$', cfg, re.M))
files = {}
def run(name, current=None):
    for cmd in aliases[name].split("; "):
        cmd = cmd.strip()
        if cmd.endswith("_clear") and cmd in aliases and "sixense" in aliases[cmd]:
            files[cmd[:-6]] = []
        elif cmd.endswith("_log") and cmd in aliases:
            current = cmd[:-4]
        elif cmd.startswith("echo "):
            words = re.sub(r"([{}()':])", r" \1 ", cmd[5:]).split()
            files[current].append(" ".join(words))
        elif cmd == "console_unlog":
            current = None
        elif cmd in aliases:
            current = run(cmd, current)
    return current
for a in sys.argv[4:]:
    run(a)
def parse(tokens):
    out = []
    while tokens and tokens[0] != "}":
        k = tokens.pop(0)
        if tokens[0] == "{":
            tokens.pop(0); out.append([k, parse(tokens)]); tokens.pop(0)
        else:
            out.append([k, tokens.pop(0)])
    return out
def merge(base, over):
    for k, v in over:
        for item in base:
            if item[0].lower() == k.lower() and isinstance(item[1], list) == isinstance(v, list):
                if isinstance(v, list): merge(item[1], v)
                else: item[1] = v
                break
        else:
            base.append([k, v])
res = Path(sys.argv[2]).read_text()
tok = re.findall(r'"[^"]*"|[{}]', re.sub(r"//[^\n]*", "", res))
tok = [t.strip('"') for t in tok]
root = parse(tok[2:])
for f, lines in files.items():
    t = re.findall(r'[{}]|[^\s{}]+', "\n".join(lines))
    log = parse(t[2:])  # skip X {
    merge(root, log)
    print(f, "->", " ".join(lines)[:200])
def dump(items, d=1):
    s = []
    for k, v in items:
        if isinstance(v, list):
            s += ["    " * d + f'"{k}"', "    " * d + "{"] + dump(v, d + 1) + ["    " * d + "}"]
        else:
            s.append("    " * d + f'"{k}" "{v}"')
    return s
Path(sys.argv[3]).write_text('"x"\n{\n' + "\n".join(dump(root)) + "\n}\n")
