# Installing Technical Area

About five minutes. Technical Area never writes your save files or the game's own files.

[Install](#install) · [Check that it works](#check-that-it-works) · [Update](#update) · [Remove](#remove) ·
[Other career mods](#other-career-mods) · [Controllers](#controllers) · [Problems](#problems)

## Before you start

1. **Back up your Master League saves.** Copy the folder `Documents\SPGAME\Football Life\2027\save`
   somewhere safe before your first session.
2. You need **SP Football Life 2027**, game version 27.1.2, started through **Sider** (it comes with the game). `sider.ini` must
   have `lua.enabled = 1`, `luajit.ext.enabled = 1` and `livecpk.enabled = 1`, which is how it comes.
   The GigaPack is optional.
3. About 200 MB of free space.

**SP Football Life 2026 or PES 2021?** The installer takes them too, but nobody has tested them yet, so back up your saves first and
tell us what you see. Technical Area checks the game's own code before it changes anything: where the code differs it shows your
career and leaves transfers, budgets and the game's screens alone.

## Install

1. **Close the game.**
2. Download **`TechnicalArea-<version>.zip`** from [Releases](https://github.com/Sea-Bassey/Technical-Area-FL27/releases). The green
   Code button gives you a different file that lacks the pictures and modules.
3. **Unzip the whole folder**, anywhere you like. Do not run anything from inside the zip.
4. Double-click **`install.bat`**. It finds the game, or asks for its folder.
   If Windows says it protected your PC, choose **More info**, then **Run anyway**. The installer is a readable script
   (`install.ps1`), and Windows shows that notice for downloads it has not seen often.
5. Start the game through Sider, load a Master League career, and press **Alt+T** or push **both sticks** in.

To look first without changing anything, open a command window in the folder and run `install.bat -Check`.

**A new career on the standard FL27** starts with the first eleven names of the squad list, goalkeepers first. That is the game's own doing. Set your team
before the first match (Game Plan, Team Sheet, right stick for Auto Lineup Select), or simulated matches go badly.

### What the installer does

- Copies everything into `SiderAddons`. A file it replaces is kept in `SiderAddons\modules\technical_area\backup\<date>`.
- Leaves your own settings files alone (`.ini`, `settings.txt`), and keeps your transfers module if it is newer.
- Adds the module lines to `sider.ini` in the right order and sets `jit.enabled = 0`, because the LuaJIT compiler in Sider
  miscounts some loops. The old file stays as `sider.ini.before-technical-area`.
- Tells you when another career mod that changes the same things is on. It does not touch that mod.
- Writes what it did to `SiderAddons\modules\technical_area\install.log`.

### What comes in the download

| Module | What it does |
|---|---|
| `technical_area.lua` and `technical_area\` | the app, with crests, league logos, trophies, staff portraits, scene pictures and the maps |
| `fl27_ai_transfers.lua` | CPU clubs buy, sell and loan; Technical Area makes its deals and reads the leagues through it |
| `fl27_regens.lua` | gives the 16-year-olds who take retired players' places a new name, nationality and abilities; the Under 21s are promoted through it |
| `fl27_budget.lua` | board budgets and the wage ceiling |
| `fl27_write_guard.lua` | stops a game crash that modules writing to memory can trigger |
| `fl27_game.lua` | tells the other modules which game is running and where its career data is |
| `fl27_ml_home.lua` | a "Technical Area" item on the Master League home screen |
| `ML_FastForward.lua` | Continue and sim to a date (the game runs its own days) |

Optional, from [FL27-Toolkit](https://github.com/Sea-Bassey/FL27-Toolkit): `fl27_friendlies.lua` for summer tours and the All-Star
Tour. It works in Mod Studio's GigaPack world; in the game as it comes it only looks for now. Player pictures come from the minifaces in your own
livecpk folders; without them you get drawn faces.

### By hand

Copy the contents of `release\<version>\` into `SiderAddons`, then add these lines to `sider.ini`, in this order and after your
other `lua.module` lines, and set `jit.enabled = 0`:

    lua.module = "fl27_write_guard.lua"
    lua.module = "fl27_game.lua"
    lua.module = "fl27_ai_transfers.lua"
    lua.module = "fl27_regens.lua"
    lua.module = "fl27_budget.lua"
    lua.module = "technical_area.lua"
    lua.module = "fl27_ml_home.lua"
    lua.module = "ML_FastForward.lua"

## Check that it works

- The first screen is the Office, with your club, the next match and the league table.
- Settings, Inbox, saving and help, says "Everything Technical Area needs is in its place" under Install check.
- You can start it in a new career or in one you have played for years. In an old career the history begins the day you install it.
- The first time a career is open, a short walk-through sets up the text size, the colours and the Office, and goes round the pages if you like. After an update a card says what is new. Settings, Inbox, saving and help, plays either again.

## Update

Close the game and run `install.bat` from the new download. Your settings and career records stay.

## Remove

Close the game and double-click **`uninstall.bat`**. It takes out the module lines and the files the installer added. Modules you
had before stay. So do your career records, in `SiderAddons\modules\technical_area`, and the settings files of the transfers,
budget, regens and ML Home modules. To delete those too, run `uninstall.bat -Purge` from a command window. `jit.enabled` stays at 0, which is safe. Your career plays on without Technical Area,
and the signings and contracts you made stay, because they are in the game.

## Other career mods

Use one manager mod in a career. Touchline and The Gaffer change transfers, player growth or the sack as well, and two mods
changing the same thing will argue. The installer names the ones it finds; to turn a module off, put a `;` in front of its line in
`sider.ini`. CalcioM runs careers of its own, so it does not get in the way.

**Mod Studio's regens** (`fl26regen.lua`) and ours would both rename the young players, so the installer leaves ours out when it
finds that module on. To use ours, which the Under 21 promotions need, put a `;` in front of the `fl26regen.lua` line in
`sider.ini` and run `install.bat` again.

Face packs, kits, stadiums, gameplay and camera mods are fine.

## Controllers

Technical Area reads Xbox-type controllers. A DualShock 4 or DualSense works through Steam Input or DS4Windows; choose PlayStation
under Settings, Controls and screens to see its button names.

## Problems

Stuck on something that is not here? Ask in download-and-install on the [Discord](https://discord.gg/KhWJ58BSrZ).

| What you see | What to do |
|---|---|
| Alt+T does nothing | Start the game through Sider, and load a Master League career first. Then open `SiderAddons\modules\technical_area\install_check.txt`: it says what is missing and what to do. No such file means Sider did not load Technical Area: run `install.bat` again |
| Something is empty or a module is not running | Settings, Inbox, saving and help, **Install check** names what is missing or in the wrong place and what to do. **Copy the install check** gives a text to paste into a comment; it holds no name or folder of yours |
| The installer says the game is running | Close the game. If it is closed, end `FL_2027.exe` in Task Manager |
| The installer does not find the game | Choose the main folder of the game, the one that holds `SiderAddons` |
| "The release files are not beside this installer" | The zip was not unzipped, or only partly. Unzip all of it and run `install.bat` from the new folder |
| The installer asks for administrator rights | The game is in a protected folder such as Program Files. Windows asks once |
| Antivirus removes `ta.dll` | It draws over the game, which some scanners dislike. Restore the file, allow it, and install again. The Release page has the checksum of the zip |
| "This is a different build of the game" | It installs and runs. The parts that reach into the game switch themselves off and say so |
| A notice that the transfer module is not running | You loaded a save that is older than its files. The notice has a button that starts it again |
| Text too small or too large | Settings, Look, Size |

Still stuck, or it crashed? In the app: Settings, Inbox, saving and help, **Report a problem**. It saves a file in
`SiderAddons\modules\technical_area\reports\`, copies its text and opens the form. If the app does not open, use the **Bug** form
under [Issues](https://github.com/Sea-Bassey/Technical-Area-FL27/issues/new/choose) and add `sider.log`. Ideas go in the **Suggestion** form.
