# Captures the HUD Settings test bed in TF2 and the mockup's /testbed page in the same state, and puts them side by side
# with a difference image, to compare hover styles (or the resting look) control by control.
#
# Hover: TF2 is rebuilt with JH_FORCE_HOVER=1 (menu_kit draws every click area as hovered), and the mockup's CSS has
# every :hover rule made to match everything, so both show every hover style at once. Afterwards the test bed is rebuilt
# normally, even if a capture fails.
#
# Usage, from the HUD root (TF2 running with the hud_preview launch options):
#   python tools/compare_hover.py                       # both sections, hovered
#   python tools/compare_hover.py --state rest          # both sections, not hovered
#   python tools/compare_hover.py --section pickers --zoom 0 60 280 100 --zoom-scale 4
#   python tools/compare_hover.py --no-tf2              # reuse the last TF2 captures, recapture the mockup
#   python tools/compare_hover.py --section pickers --tag color --tf2-run jh_settest_open_color #       --mockup-click '[aria-label^=": Color,"]'        # with a popover open
# Needs: pip install playwright pillow; python -m playwright install chromium. Starts the mockup's dev server itself.
# Output: <out>/<section>_<state>.png (TF2 | mockup | difference), and the single captures next to it.
import argparse, os, re, subprocess, sys, time, urllib.request
from pathlib import Path
from PIL import Image, ImageChops, ImageOps

HUD = Path(__file__).resolve().parent.parent
MOCKUP = Path(os.environ.get("JH_MOCKUP_DIR", r"D:\Files\_DEV\jumphud-svelte"))
PREVIEW = Path(os.environ.get("HUD_PREVIEW", Path.home() / ".claude/skills/tf2-hud-editing/scripts/hud_preview.py"))
PORT = 5199
W, H, PX = 584, 432, 2  # the test bed's frame in units, and the pixels per unit both captures are brought to
SIZE = (W * PX, H * PX)

# Makes every :hover rule match every element, keeping its specificity (an attribute selector counts the same as a
# pseudo-class). Rewritten through the CSSOM, so linked sheets and rule order are kept; media queries aren't selectors.
FORCE_HOVER_JS = r"""() => {
    for (const el of document.querySelectorAll("*")) el.setAttribute("data-fh", "");
    let changed = 0, blocked = 0;
    const walk = (rules) => {
        for (const rule of rules) {
            if (rule.selectorText && rule.selectorText.includes(":hover")) {
                rule.selectorText = rule.selectorText.replace(/:hover\b/g, "[data-fh]");
                changed++;
            }
            if (rule.cssRules) walk(rule.cssRules);
        }
    };
    for (const sheet of document.styleSheets) {
        try { walk(sheet.cssRules); } catch { blocked++; }
    }
    return { changed, blocked };
}"""


# The test bed's cvar rows change real cvars: they're set to the mockup's defaults for the capture, then put back.
CVARS = {"tf_scoreboard_ping_as_text": "0", "viewmodel_fov": "54"}


def preview(*args, capture=False, full=False):
    # full: a full reload first (hud_reloadscheme; toggle mat_aaquality), which recreates the menu's panels. Needed when a
    # plain CExButton's border_default changes (the forced hover's outlines): hud_reloadscheme doesn't reapply it.
    cmd = [sys.executable, str(PREVIEW), "--full-reload" if full else "--no-reload", *args] + (
        [] if capture else ["--no-capture"])
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        sys.exit("hud_preview failed:\n" + r.stdout + "\n" + r.stderr)
    return r.stdout


def get_cvars():
    values = {}
    for name in CVARS:
        m = re.search(rf'"{name}" = "([^"]*)"', preview("--query", name))
        if not m:
            sys.exit(f"couldn't read {name}")
        values[name] = m.group(1)
    return values


def set_cvars(values):
    preview("--quiet-console", "--run", "; ".join(f"{k} {v}" for k, v in values.items()))


def build(force_hover):
    env = dict(os.environ, JH_FORCE_HOVER="1" if force_hover else "")
    subprocess.run([sys.executable, "tools/build_settings_test.py"], cwd=HUD, env=env, check=True,
                   stdout=subprocess.DEVNULL)


def capture_tf2(section, out, extra="", full=False):
    # Test logs cleared (the mockup's defaults), the section's log, then a reload. 2.25 px a unit at 1080p, scaled to 2.
    preview("--defer-frames", "60", "--run",
            f"jh_settest_reset; jh_settest_pop_clear; jh_settest_show; jh_settest_sec_{section}; {extra}; hud_reloadscheme", "--wait", "2",
            "--rect", "c-292", "c-216", str(W), str(H), "--pad", "0", "--scale", "0.888889",
            "--max-side", "4000", "--quiet-console", "--out", str(out), capture=True, full=full)
    Image.open(out).convert("RGB").resize(SIZE, Image.LANCZOS).save(out)


def mockup_server():
    url = f"http://localhost:{PORT}/testbed"
    try:
        urllib.request.urlopen(url, timeout=2)
        return None, url
    except Exception:
        pass
    proc = subprocess.Popen(f"npx vite dev --port {PORT} --strictPort", cwd=MOCKUP, shell=True,
                            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    for _ in range(60):
        try:
            urllib.request.urlopen(url, timeout=2)
            return proc, url
        except Exception:
            time.sleep(1)
    proc.kill()
    sys.exit("the mockup's dev server didn't start")


def capture_mockup(sections, hover, outs, clicks=()):
    from playwright.sync_api import sync_playwright
    proc, url = mockup_server()
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch()
            page = browser.new_page(viewport={"width": 1900, "height": 1091})  # 2 px a unit, as in settings_test_bed.md
            for section, out in zip(sections, outs):
                page.goto(url, wait_until="networkidle")
                page.add_style_tag(content="*{transition:none!important;animation:none!important}")
                if section == "pickers":
                    page.get_by_role("button", name="Pickers").click()
                for selector in clicks:
                    page.locator(selector).first.click()
                page.mouse.move(0, 0)  # off the page, so nothing is really hovered
                if hover:
                    r = page.evaluate(FORCE_HOVER_JS)
                    print(f"mockup {section}: {r['changed']} :hover rules forced"
                          + (f", {r['blocked']} stylesheets unreadable" if r["blocked"] else ""))
                page.wait_for_timeout(300)
                page.locator("main.menu-frame").screenshot(path=str(out))
                Image.open(out).convert("RGB").resize(SIZE, Image.LANCZOS).save(out)
            browser.close()
    finally:
        if proc:
            subprocess.run(f"taskkill /F /T /PID {proc.pid}", shell=True, capture_output=True)


def compose(tf2, mock, out, zoom=None, zoom_scale=4):
    a, b = Image.open(tf2).convert("RGB"), Image.open(mock).convert("RGB")
    if zoom:
        box = tuple(int(v * PX) for v in (zoom[0], zoom[1], zoom[0] + zoom[2], zoom[1] + zoom[3]))
        a, b = a.crop(box), b.crop(box)
        size = (a.width * zoom_scale // PX, a.height * zoom_scale // PX)
        a, b = a.resize(size, Image.NEAREST), b.resize(size, Image.NEAREST)
    diff = ImageOps.autocontrast(ImageChops.difference(a, b).convert("L"))
    gap = 8
    sheet = Image.new("RGB", (a.width * 3 + gap * 2, a.height), (255, 0, 255))
    for i, im in enumerate((a, b, diff.convert("RGB"))):
        sheet.paste(im, (i * (a.width + gap), 0))
    sheet.save(out)
    return sum(ImageChops.difference(a, b).convert("L").point(lambda v: 255 if v > 24 else 0).histogram()[255:]) / (
        a.width * a.height)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--section", choices=("keys", "pickers", "both"), default="both")
    ap.add_argument("--state", choices=("hover", "rest"), default="hover")
    ap.add_argument("--no-tf2", action="store_true", help="reuse the last TF2 captures")
    ap.add_argument("--no-mockup", action="store_true", help="reuse the last mockup captures")
    ap.add_argument("--zoom", nargs=4, type=float, metavar=("X", "Y", "W", "H"),
                    help="also write a zoomed sheet of this area, in units from the frame's top left")
    ap.add_argument("--zoom-scale", type=int, default=4, help="pixels per unit in the zoomed sheet")
    ap.add_argument("--tf2-run", default="", metavar="CMDS",
                    help="TF2 commands before the reload, e.g. jh_settest_open_color to open a popover")
    ap.add_argument("--mockup-click", action="append", default=[], metavar="SELECTOR",
                    help="mockup elements to click, e.g. '[aria-label^=\": Color,\"]' to open the same popover")
    ap.add_argument("--tag", default="", help="added to the output names, to keep captures of different states apart")
    ap.add_argument("--out", default=os.path.join(os.environ.get("TEMP", "."), "jh_compare_hover"))
    args = ap.parse_args()

    out = Path(args.out); out.mkdir(parents=True, exist_ok=True)
    sections = ["keys", "pickers"] if args.section == "both" else [args.section]
    hover = args.state == "hover"
    tag = f"{args.state}{'_' + args.tag if args.tag else ''}"
    tf2 = [out / f"{s}_{tag}_tf2.png" for s in sections]
    mock = [out / f"{s}_{tag}_mockup.png" for s in sections]

    if not args.no_tf2:
        saved = get_cvars()
        try:
            set_cvars(CVARS)
            build(hover)
            for i, (s, o) in enumerate(zip(sections, tf2)):
                capture_tf2(s, o, args.tf2_run, full=hover and i == 0)
        finally:
            set_cvars(saved)
            if hover:
                build(False)
                preview("--quiet-console", "--run", "jh_settest_reset; jh_settest_pop_clear; hud_reloadscheme", full=True)
        print("cvars put back: " + ", ".join(f"{k} {v}" for k, v in saved.items()))
    if not args.no_mockup:
        capture_mockup(sections, hover, mock, args.mockup_click)

    for s, a, b in zip(sections, tf2, mock):
        sheet = out / f"{s}_{tag}.png"
        share = compose(a, b, sheet)
        print(f"{sheet}  ({share:.1%} of pixels differ noticeably)")
        if args.zoom:
            z = out / f"{s}_{tag}_zoom.png"
            compose(a, b, z, args.zoom, args.zoom_scale)
            print(z)


if __name__ == "__main__":
    main()
