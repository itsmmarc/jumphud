# Times how long the HUD Settings menu takes to update after a click, in the running game over RCON (the
# tf2-hud-editing skill's hud_preview.py setup: -usercon, TF2_RCON_PASSWORD).
# Usage, from the HUD root, with the game at the main menu:
#   python tools/time_menu_reload.py [runs]
#
# A click runs "<alias>; hud_reloadscheme". The game answers RCON between frames, so the time until an echo sent after
# the command comes back covers the command (the reload rereads and reapplies every .res), and the time until a second
# request comes back also covers the next frame, which lays out and paints the reloaded panels. Each case is compared
# with a plain echo. Clicks are imitated with the menu's own view aliases (switching tabs), so nothing in the HUD
# changes.
import os
import statistics
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path.home() / ".claude/skills/tf2-hud-editing/scripts"))
from hud_preview import Rcon  # noqa: E402

RUNS = int(sys.argv[1]) if len(sys.argv) > 1 else 10
rcon = Rcon("127.0.0.1", int(os.environ.get("TF2_RCON_PORT", 27025)), os.environ["TF2_RCON_PASSWORD"], timeout=30)
rcon.run("exec jh/menu/settings_menu.cfg; exec jh/menu/settings_menu_logs.cfg; jh_m_pop_clear; cl_mainmenu_safemode 1; hud_reloadscheme", timeout=30)
time.sleep(2)


def timed(command):
    t0 = time.perf_counter()
    rcon.run(command, timeout=30)
    t1 = time.perf_counter()
    rcon.run("echo frame", timeout=30)
    t2 = time.perf_counter()
    return (t1 - t0) * 1000, (t2 - t0) * 1000


cases = [("echo (baseline)", ["echo a", "echo b"]),
         ("click: switch tab", ["jh_m_view_world; hud_reloadscheme", "jh_m_view_hud; hud_reloadscheme"]),
         ("click: open section", ["jh_m_view_world_projectiles; hud_reloadscheme", "jh_m_view_world; hud_reloadscheme"]),
         # the font list, in the section with the most popovers
         ("click: open popover", ["jh_m_open_mainfont; hud_reloadscheme", "jh_m_pop_clear; hud_reloadscheme"],
          "jh_m_view_hud_fonts; hud_reloadscheme")]
for name, commands, *setup in cases:
    if setup:
        rcon.run(setup[0], timeout=30)
        time.sleep(1)
    done, frame = [], []
    for i in range(RUNS):
        a, b = timed(commands[i % 2])
        done.append(a)
        frame.append(b)
        time.sleep(0.3)
    print(f"{name:22s} command {statistics.median(done):7.0f} ms   with next frame {statistics.median(frame):7.0f} ms"
          f"   (median of {RUNS}; range {min(frame):.0f}-{max(frame):.0f})")
rcon.run("jh_m_pop_clear; jh_m_view_hud; cl_mainmenu_safemode 0; hud_reloadscheme", timeout=30)
rcon.close()
