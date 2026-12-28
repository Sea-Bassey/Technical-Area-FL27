# Technical Area

**A manager's office inside the Master League of SP Football Life 2027.** Press Alt+T, or push both sticks in, and the club
opens up over the game: the inbox, the board, the dressing room, transfer talks, scouts, money and the rest of the football
world. Close it and you are back in Master League, with your decisions already in the game.

Status: **1.0**. Back up your saves before you try it.

![Office](docs/images/office.jpg)

**[Download](https://github.com/Sea-Bassey/Technical-Area-FL27/releases)** · [Install](INSTALL.md) ·
[Every page, with pictures](FEATURES.md) · [How the systems work](docs/systems/README.md) · [What comes next](ROADMAP.md) · [Credits](CREDITS.md) ·
[Discord](https://discord.gg/KhWJ58BSrZ)

## A week in the job

It is Monday. The physio writes that your left back is out for three weeks. Your scout in Portugal has a name. The striker
you left out on Saturday wants a word, and he remembers what you promised him in August. You open talks with a club, they
want more, you offer part of it later, and the agent asks for a release clause. The press want ten minutes. Then you press
Continue, the days run in the game itself, and you play your match.

That is the idea: Master League between the matches, without leaving the game or putting the controller down.

- **An inbox that acts.** Match reports, injuries, contracts, agents, scouts, the board and the press write to you. The buttons on a letter do what it asks.
- **Real talks.** Fee, instalments, part exchange, loans, wages, years, role, bonuses and release clauses, with clubs and agents who counter, lose patience and say no, and rivals who bid for the same man. Deadline day runs hour by hour.
- **People who remember.** Moods, personalities, promises and team talks that change form in the game. Reporters recall what you said, players who left come back to face you, and a manager you keep meeting becomes a rival.
- **No two seasons alike.** Each has its own conditions. Now and then something big happens, from an embargo to a broken roof, and the papers follow it to the end. Clubs get rich or have to save, and the league votes on new rules.
- **Players with a name.** One to five stars of reputation that grow and fade, and a card that shows what moved them.
- **A team that knows each other.** Players who start side by side become a pair, new signings begin as strangers, and Squad, Chemistry shows who is who.
- **An academy.** Youths with their own characters, a director, mentors, loans and trial days, and coaches who can be wrong about them.
- **An Office your way.** Six layouts, from the next match to a newspaper front page, twelve colour themes, and text you can read from the sofa.
- **A board that judges you** on the targets you agreed, with money modelled on real clubs of your size.
- **Staff worth hiring.** An assistant who takes jobs off your hands, scouts you send around a map, coaches, a physio and a doctor, each with a page of their own and a job you can give them.
- **A world that goes on.** Every league and cup, how the season could end, awards, transfer news and records.
- **A career.** Job offers, club changes, sackings, challenges with a catch, and a review of every season you finish.

## How it differs from the other career mods

There are several good ways to get more out of a career in Football Life now, and they start from different ideas.

| | Where you use it | The idea |
|---|---|---|
| **Technical Area** | Over the game, on the same screen and with the same controller | The Master League you already play, with a club around it. It works on the running game and never writes the save file |
| [CalcioM](https://github.com/FabianZettl/calciom) | Its own program | A manager game of its own that uses Football Life to play the matches |
| [Touchline](https://github.com/ahmadsk-cell/Touchline) | Its own window beside the game | A desk next to Master League that reads the save, and writes a deal into it when you ask, after a backup |
| [The Gaffer](https://github.com/RicksTheGaffer/the-gaffer) | Its own window beside the game | A companion app for Master League in the style of Football Manager |

If you like a second screen or want to manage without the game open, one of the others may suit you better. If you want it all on
the television with a pad in your hands, that is what this one is for. Use one at a time in a career: they change the same things.
This was written in December 2026 from what each project says about itself, and they all move fast. Corrections are welcome.

## Install

1. Copy your saves somewhere safe: `Documents\SPGAME\Football Life\2027\save`.
2. Close the game, download `TechnicalArea-<version>.zip` from [Releases](https://github.com/Sea-Bassey/Technical-Area-FL27/releases) and unzip it.
3. Double-click `install.bat`. Start the game through Sider, load a Master League career and press **Alt+T**.

`uninstall.bat` takes it out again. Every step, updates and the usual problems: [INSTALL.md](INSTALL.md).

You need SP Football Life 2027, game version 27.1.2, started through Sider, with or without the GigaPack. The installer also takes
SP Football Life 2026 and PES 2021, but nobody has tested those yet and they may not work. Everything else is in the download. Take the zip from
Releases, not the green Code button: only the zip has the pictures and the modules Technical Area works with. The app is in English.

## Help test it

Play a week of your career and say how it went, also when nothing broke. The
[tester form](https://github.com/Sea-Bassey/Technical-Area-FL27/issues/new?template=tester.yml) tells us what you play and what you would like to try. Or come and say it on the [Discord](https://discord.gg/KhWJ58BSrZ).

## Good to know

- **Your save file is never written.** What you decide goes into the running game, and the game saves it when you save. Technical Area's own records are text files beside the module, kept for each save slot.
- **It has been tested on few PCs.** Your career is different, so tell us when something looks wrong.
- **Found a problem?** Settings, Inbox, saving and help, **Report a problem** collects the details and opens the form.

## Controls

Alt+T or both sticks: open and close. Left stick, D-pad or arrows: move. A or Enter: select. B or Esc: back. LB and RB:
pages. LT and RT: previous and next. X and Y: the views of a page. Right stick: scroll. Hold the right stick down, or press
F2, for the full list. PlayStation controllers work through Steam Input or DS4Windows, and Settings has their button names.

## What is in this repository

The installer, the documents and the newest build. The Lua is shipped compiled and the window is `ta.dll`; the source of the two
is not published. `install.ps1` is plain text, so you can read what it does before you run it.

## Licence and credits

[PolyForm Noncommercial 1.0.0](LICENSE): free to use and share, not for commercial use. Technical Area stands on other
people's work and ideas, and [CREDITS.md](CREDITS.md) says whose.

Fan-made. Not connected to Konami, SmokePatch or the Football Life team. Club names, crests and players belong to their owners.
