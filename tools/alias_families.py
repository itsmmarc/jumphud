# Lists each alias family in the given cfg files as prefix_{option|option},
# with the file under tf/cfg/jumphud/ it logs to. Colour options collapse to
# <20 colors>, and numbered options to a range. Skips _clear, _log and _resN.
# Usage, from the HUD root: python tools/alias_families.py cfg/customization/*.cfg

import re, sys, os
colors = set("white tan grey black maroon red salmon orange yellow olive green forest teal cyan blue navy purple violet pink magenta".split())
for path in sys.argv[1:]:
    print("=====", os.path.basename(path))
    names=[]; files={}
    for line in open(path, encoding="utf-8", errors="replace"):
        m = re.match(r'\s*alias\s+"?([^"\s]+)"?\s+"?(.*)', line)
        if not m: continue
        n,b=m.group(1),m.group(2)
        if re.search(r'_res\d*$',n): continue
        fs=re.findall(r'(?:sixense_write_bindings|con_logfile)\s+(?:cfg/)?jumphud/([^\s;"]+)', b)
        if re.search(r'_(clear|log)$',n):
            p=re.sub(r'_(clear|log)$','',n); files.setdefault(p,set()).update(fs); continue
        names.append(n)
    groups={}; order=[]
    for n in names:
        p,_,s=n.rpartition('_')
        if p not in groups: groups[p]=[]; order.append(p)
        groups[p].append(s)
    for p in order:
        opts=groups[p]
        cs=[o for o in opts if o in colors]
        rest=[o for o in opts if o not in colors]
        if len(cs)>=15: rest.append("<20 colors>")
        if all(o.isdigit() for o in rest) and len(rest)>4: rest=[f"{rest[0]}..{rest[-1]}"]
        f=files.get(p) or files.get(p.rpartition('_')[0]) or set()
        print(f"  {p}_{{{'|'.join(rest)}}}" + (f"  -> {', '.join(sorted(f))}" if f else ""))
