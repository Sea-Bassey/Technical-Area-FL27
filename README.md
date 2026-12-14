# Technical Area

An in-game manager app for **SP Football Life 2027** (the PES 2021 based community game). It opens over the Master League
with Alt+T or by pressing both sticks, and is used with mouse, keyboard or controller.

Status: public test (beta). Back up your saves before you try it.

## What it does

The full list, page by page with pictures: [FEATURES.md](FEATURES.md). What comes next: [ROADMAP.md](ROADMAP.md).

![Office](docs/images/office.jpg)

- **Office:** the Hub with a news desk, the next match, the calendar (pick a day and sim to it), and the media room.
- **Inbox:** match reports, injuries (with setbacks and early returns), contracts, board meetings, player talks, scout
  reports, the assistant manager's notes and the chairman's season review; in sections, each with buttons to act on it.
- **Squad:** simple, extended and portrait views (the game's minifaces, drawn faces or the crest), under 21s, and the
  dressing room: mood, personality, key notes and team talks that change form for real.
- **Player cards:** scout report, abilities, season (keepers' clean sheets from our results), contract.
- **Club:** board objectives and the tactics editor: shapes, styles, levels, positions, who joins the attack and the captain.
- **Finances:** budgets, wage bill and player values from the game; income and spending modelled on real clubs of the
  same size and league; month by month, wages against revenue, the most valuable players, seasons before.
- **Staff:** an assistant manager with six abilities and an adherence to orders, who can take the press, player talks,
  squad meetings and the scouts; named scouts sent to countries for weeks at a time, with costs, stages and reports.
- **World:** every league and cup, knockout brackets, a full-screen view. **Career:** every season and the trophy cabinet.
- Sidebar or top tabs, themes, HDR screens, Xbox or PlayStation button names.

## What you need

SP Football Life 2027 (game version 27.1.2) started through Sider. The download carries Technical Area and the modules
it works with (AI transfers v118, budget, write guard, ML Home, ML_FastForward); see [INSTALL.md](INSTALL.md).
Optional: minifaces in your livecpk folders (`common\render\symbol\player\<id>.dds`) for player pictures; ReShade
6.x (its effects pause while Technical Area is open).

## Install

Step by step for players: [INSTALL.md](INSTALL.md). Problems and ideas: the two forms under Issues.

Back up your saves (`Documents\SPGAME\Football Life\2027\save`), close the game, download the zip from Releases, unzip it
and double-click `install.bat`. `uninstall.bat` takes it all out again.

Settings are kept in `modules\technical_area\ta.ini`, a log in `ta.log`, and per-career data (inbox, moods, staff,
accounts, history) in text files beside them. Technical Area never writes the save file on disk.

## Controllers

Technical Area reads Xbox-type controllers (XInput). A DualShock 4 or DualSense works through Steam Input or DS4Windows;
choose "PlayStation" under Settings, Controls to see its button names in the help line.

Alt+T or both sticks: open and close. Left stick, D-pad or arrows: move to the nearest item that way. A / Enter: select.
B / Esc: back. Menu button / F1: sidebar, then the Hub. LB / RB: pages. LT / RT: previous and next (month, league,
player, section). X / Y: the views of a page. Right stick: scroll (both ways), sliders, card tabs, news stories, and
players on the tactics pitch. View button: full view on World. Hold the right stick down for the full list.

## Source and layout

The Lua module is here in full. The app's window, drawing and input live in `ta.dll`, which is provided as a compiled
binary; its C++ source is not published. The binary is covered by the same licence, and the libraries built into it
are listed in [CREDITS.md](CREDITS.md).

    src/technical_area.lua    the Sider module: reads the game through the other modules, keeps the inbox, moods, staff and accounts
    release/<version>/        ready-to-copy build: the Lua, ta.dll and the data files
    tests/                    the Lua test harness (Python with lupa)
    tools/                    helpers: crests and league logos from your own game files, the release zip

## Credits and licences

Technical Area is under the [PolyForm Noncommercial License 1.0.0](LICENSE): free to use, change and share, not for
commercial use. What it uses and who made it: [CREDITS.md](CREDITS.md).
