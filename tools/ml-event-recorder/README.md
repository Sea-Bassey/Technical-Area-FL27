# ML event recorder

A research tool for **SP Football Life 2027** (Sider). It writes down the name of every screen exit the game makes,
so each button of the Master League menus can be tied to the name the game uses for it.

## Why

The game's menus are screens joined by flow scripts. Pressing a button makes the current screen leave with a named
result, for example `match` or `skipmatch`, through one routine in the executable (RVA `0xE42E60`:
`rcx` = the screen, `dl` = a flag, `r8` = the name). The flow script then decides where that name leads.
Knowing the names is the first step to starting those actions from a mod instead of from the menu.

## What it does, and does not

- Records: the name, the screen's class (the RVA of its vtable), the screen object itself, the flag, a running number, and your marker.
- Only reads. It changes nothing the game does, calls no game code and writes no save.
- Checks the routine's first 15 bytes before patching. Another build, or another mod already hooked there, and it does nothing.
  Technical Area's dismissal hook uses the same routine. From Technical Area 0.53 the two work together: the recorder
  is loaded first (at game start) and Technical Area asks to come next instead of patching the routine itself.

## Install

1. Copy `ml_event_recorder.lua` to `<game>\SiderAddons\modules\`.
2. Add `lua.module = "ml_event_recorder.lua"` to `<game>\SiderAddons\sider.ini`.
3. Start the game. `sider.log` says `ml_event_recorder 1.3: recording`.

Take the line out again when you are done.

## Use

Open the Sider overlay and switch to this module's page. Then, for each button you want to know about:

1. Press **M** (a new marker: "mark 1", "mark 2", ...). Say or note which button the marker is for.
2. Close the overlay and press that one button in the game.

Other keys on the module's page: **R** recording on or off, **C** clear the summary.

Output in `SiderAddons\modules`:

| File | What |
|---|---|
| `ml_events.log` | every exit as it happened: time, number, name, flag, screen class, screen object, marker |
| `ml_events_summary.txt` | each different name once: how often, flag values, screen classes, the marker it first came under |

The ring holds 64 exits between two reads (about a second apart); more than that in one second and the oldest are lost.

## Files

| File | What |
|---|---|
| `ml_event_recorder.lua` | the Sider module |
| `hook.asm` | the recorder's machine code, 130 bytes, commented |
| `build_hook.py` | assembles `hook.asm` (keystone), runs 12 checks (the last two with Technical Area's dismissal stub chained behind it) on it in an emulator (unicorn), prints the hex the module carries and checks the module has the same |
| `test_module.py` | the whole loop without the game: the module installs into a fake process memory, the patched routine is entered in the emulator, the log must show the presses |

    pip install keystone-engine unicorn lupa
    python build_hook.py
    python test_module.py

## Measured on

`FL_2027.exe` of 22 November 2026 (SP Football Life 2027, image base `0x140000000`). The routine's bytes are the same as in
Football Life 1.4. Mod Studio's caps do not touch this routine.

## Credit

The routine and its meaning were first used by Touchline's manager sacking (`MLManagerSacking.lua`), which turns the
name `match` into `skipmatch` there. The recorder is new code.
