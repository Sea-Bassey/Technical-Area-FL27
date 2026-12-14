# Installing Technical Area

About five minutes. Technical Area never writes your save files or the game's own files.

## Before you start

1. **Back up your Master League saves.** This is a test build. Copy the folder
   `Documents\SPGAME\Football Life\2027\save` somewhere safe before your first session.
2. You need **SP Football Life 2027**, game version 27.1.2, started through **Sider** (it comes with the game), with
   `lua.enabled = 1`, `luajit.ext.enabled = 1` and `livecpk.enabled = 1` in `SiderAddons\sider.ini` (the defaults).

Everything else comes in the download:

| Module | What it does for Technical Area |
|---|---|
| `technical_area.lua` + `technical_area\` | the app itself, with crests, league logos, trophies, staff portraits and the world map |
| `fl27_ai_transfers.lua` (v125) | CPU clubs buy, sell and loan; Technical Area reads the league, squads and fixtures through it |
| `fl27_budget.lua` | board budgets, wage ceiling, the board's expectation |
| `fl27_write_guard.lua` | stops a game crash that memory-writing modules can trigger |
| `fl27_ml_home.lua` | a "Technical Area" item on the Master League home screen |
| `ML_FastForward.lua` | Continue and sim-to-a-date (the game runs its own days) |

## Install

1. **Close the game.**
2. Download `TechnicalArea-<version>.zip` from the **Releases** page and unzip it anywhere.
3. Double-click **`install.bat`**. It finds the game (or asks for its folder) and copies everything into `SiderAddons`.
   Before it replaces a file it keeps a copy in `SiderAddons\modules\technical_area\backup\<date>`. It never
   replaces a settings file you already have (`.ini`, `settings.txt`). If you already have a newer transfers module, it
   keeps yours. It adds the module lines to `sider.ini` in the right order and sets `jit.enabled = 0` (the LuaJIT
   compiler in Sider miscounts some loops). The old `sider.ini` stays as `sider.ini.before-technical-area`.
4. Start the game through Sider, load a Master League career, and press **Alt+T** (or press both sticks in).

To look first without changing anything, run `install.bat -Check`. Everything the installer did is written to
`SiderAddons\modules\technical_area\install.log`.

## Check that it works

- Alt+T opens the app over the Master League menu. The first screen is the Office.
- If nothing opens, look in `<game>\SiderAddons\sider.log` for lines that start with `[technical_area.lua]`. The first
  one names the version, and a line with "needs" or "not found" says what is missing.

## Update

Close the game and run `install.bat` from the new download. Your settings and career data stay.

## Remove

Close the game and double-click **`uninstall.bat`**. It takes out the module lines and every module and file the
installer added; modules you had before stay. Your Technical Area settings and career data stay in
`SiderAddons\modules\technical_area` unless you run `install.bat -Remove -Purge`.

## Something is wrong

In the app: Settings, Diagnostics, **Report a problem** copies what is needed and opens the form. Or open an issue with the **Problem** form (Issues, New issue). It asks for the version, what you did and the log lines,
which is what is needed to find it. Ideas go in the **Idea** form.
