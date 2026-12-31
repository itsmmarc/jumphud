"""Builds scripts/animations/hudanimations_hotbar.txt: the pause menu hotbar's clicks, shown without waiting for a HUD reload.

The hotbar's aliases log each change (cfg/jh/menu/hotbar.cfg, cfg/jh/binds/saveloc.cfg), so it's right after a reload, and run an
event here that shows the same change straight away. The save and teleport slots and Map Text don't reload at all. The other
toggles light their key, then reload, as their panels are only loaded while they're on.

Run from the HUD root: python tools/build_hotbar_anims.py
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "scripts/animations/hudanimations_hotbar.txt"
SLOTS = range(11)
TOGGLES = ["Soldier", "Demo", "Bars", "Inputs", "Health", "Ammo"]
ITEM = 16           # the slot lists' items: 16 apart, from 1 (resource/ui/mainmenu_hotbar.res)

lines = """// ===========================================================================================================================
// PAUSE MENU HOTBAR. Made by tools/build_hotbar_anims.py: change it there.
// ===========================================================================================================================
// Shows the hotbar's clicks (resource/ui/mainmenu_hotbar.res) without a HUD reload, or before it. Run by cfg/jh/menu/hotbar.cfg
// and cfg/jh/binds/saveloc.cfg, which also log each change so a reload shows the same.
""".splitlines()


def event(name, *runs):
    lines.extend([f"event {name}", "{", *("    " + r for r in runs), "}", ""])


def child(panel, name):
    return f"RunEventChild    {panel}    {name}    0.0"


def visible(panel, on):
    return f"SetVisible       {panel}    {int(on)}    0.0"


lines.append("// testhudanim needs sv_cheats 1, and this only runs if it worked: the next click can use animations (jh_hotbar_ready)")
event("Hotbar_Check", child("MainMenuOverride", "Hotbar_CheckRun"))
event("Hotbar_CheckRun", 'FireCommand      0.0    "engine jh_hotbar_ready"')
lines.append("// The same, then a reload once the key has had time to light up")
event("Hotbar_Reload", child("MainMenuOverride", "Hotbar_ReloadRun"))
event("Hotbar_ReloadRun", 'FireCommand      0.0    "engine jh_hotbar_ready"', 'FireCommand      0.05    "engine jh_reload_keepmenu"')

lines.append("// Toggles")
for t in TOGGLES:
    for state in ("On", "Off"):
        event(f"Hotbar_{t}_{state}", child("MainMenuOverride", f"Hotbar_{t}Key_{state}"))
        event(f"Hotbar_{t}Key_{state}", visible(f"{t}_On", state == "On"))

lines.append("// Map Text also sizes the messages' panel, like hudmessage_on.res and hudmessage_off.res: 2000 is wider than any screen")
for state, wide, tall in (("On", 2000, 480), ("Off", 0, 0)):
    event(f"Hotbar_MapText_{state}", child("MainMenuOverride", f"Hotbar_MapTextKey_{state}"),
          f"Animate          HudMessage    Wide    {wide}    Linear    0.0    0.0",
          f"Animate          HudMessage    Tall    {tall}    Linear    0.0    0.0")
    event(f"Hotbar_MapTextKey_{state}", visible("MapText_On", state == "On"))

lines.append("// Slot lists")
for name, save, tele in (("SaveMenu", 1, 0), ("TeleMenu", 0, 1), ("CloseMenus", 0, 0)):
    event(f"Hotbar_{name}", child("MainMenuOverride", f"Hotbar_{name}_Show"))
    event(f"Hotbar_{name}_Show", visible("SaveMenu", save), visible("TeleMenu", tele))

lines.append("// Picked slots: the dropdown's number, the list's marker, and the large bar's key (resource/ui/mainmenu_largesaves.res)")
for kind, key in (("Save", "LS"), ("Tele", "LT")):
    for n in SLOTS:
        name = f"Hotbar_{kind}_{n}"
        event(name, child("MainMenuOverride", f"{name}_Show"))
        event(f"{name}_Show", child(f"{kind}Slot", f"{name}_Value"), child(f"{kind}Menu", f"{name}_List"),
              child("LargeSaves", f"{name}_Large"))
        event(f"{name}_Value", *(visible(f"{kind}Slot_Value_{i}", i == n) for i in SLOTS))
        event(f"{name}_List", f"Animate          Selected    YPos    {1 + ITEM * n}    Linear    0.0    0.0",
              *(visible(f"Selected_Value_{i}", i == n) for i in SLOTS))
        event(f"{name}_Large", *(visible(f"{key}{i}_On", i == n) for i in SLOTS))
OUT.write_bytes("\r\n".join(lines).rstrip().encode() + b"\r\n")
