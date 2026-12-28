# Credits

Technical Area began with other people's work. None of them made it or answers for it.

## Where the ideas came from

- **CalcioM, PES M and the PESM Coaching Zone** by Fabian Zettl: the largest single influence. The meaning of the game's match statistics, the world map and its data, club challenges, the season told in chapters, "how much happens" and the half-time rules all started from his projects, which he shares under the MIT licence with his notes.
- **Touchline** by ahmadsk-cell: showed that the game's own dismissal can be reached from a module. Technical Area's sacking stands on that code.
- **FL Dugout** by SofyanKG: its showcase video gave the ideas for five things in 1.0: teaching a player a skill, rival bids on any day of the window, opponents that change their plan by strength, the assistant's two plans, and the New face button. The ideas only; none of its files or code are used.
- **LM AI Director** by Adriel: the planner behind the CPU clubs' transfers. Our transfers module is a port of it.
- **Crow, also known as KonEllin**: found how the game runs its own days, which is what Continue and sim to a date use.
- **Football Manager, and the career modes of the FIFA and FC games**: the standard for what an inbox, a scout's report, a press conference and a deadline day should feel like.
- **juce and nesa24** for Sider, and the **SP Football Life team** for the game: without either there is nothing here.

## What is used, and under which licence

Technical Area is under the PolyForm Noncommercial License 1.0.0 (see `LICENSE`): free to use, change and share, not for commercial use. The work below keeps its own licences; their texts are in [THIRD-PARTY.txt](THIRD-PARTY.txt).

| What | Source | Licence |
|---|---|---|
| Dear ImGui 1.91.9 (`vendor/imgui`) | Omar Cornut and contributors, https://github.com/ocornut/imgui | MIT |
| stb_image (`vendor/stb`) | Sean Barrett, https://github.com/nothings/stb | MIT / public domain |
| ReShade add-on headers (`vendor/reshade`) | Patrick Mours, https://github.com/crosire/reshade | BSD 3-Clause |
| Sider | juce and nesa24, https://github.com/juce/sider | used at runtime, not shipped |
| PES M / CalcioM | Fabian Zettl, https://github.com/FabianZettl/pesm | MIT. The half-time rule table idea and the layout of the game's live match statistics come from it; Its direct-match module (calling the game's routines from a Sider module, flow files) showed the way for the home screen buttons of 0.56; no code of it is used there. |
| CalcioM 2.2 (`assets/regeln/arbeitserlaubnis.toml`) | Fabian Zettl, https://github.com/FabianZettl/calciom | MIT. The tables of the work permits for England (`TA_PERMIT`) are his, taken from the FA's rules for 2026/27; the code is written anew. The ideas for the rest plan, next season's squad, notes on the shortlist and talks with a wish come from the same version. |
| PESM Coaching Zone | Fabian Zettl, https://github.com/FabianZettl/pesm-coaching-zone | MIT. What the fields of the game's match statistics mean (`src/match_stats.h`; written anew). |
| Touchline (`MLManagerSacking.lua` 0.1.0) | ahmadsk-cell, https://github.com/ahmadsk-cell/Touchline | PolyForm Noncommercial 1.0.0, https://polyformproject.org/licenses/noncommercial/1.0.0. The code cave, the two hook sites and the guards that call the game's own manager dismissal (the `TA_SACK` block in `technical_area.lua`) are taken from it. Technical Area as a whole is under the same licence. |
| World map: country outlines (`modules/technical_area/geo/countries.txt`) | Natural Earth 1:50m Admin 0, https://www.naturalearthdata.com | public domain |
| World map: club grounds (`geo/clubs.txt`) | Wikidata, https://www.wikidata.org (club, home venue, coordinates) | CC0 |
| World map: towns (`geo/towns.txt`) | GeoNames cities15000, https://www.geonames.org | CC BY 4.0 |
| World map idea and the three data sets as prepared | CalcioM 1.3 (`assets/geo`, `tools/geo_bauen.py`), Fabian Zettl, https://github.com/FabianZettl/pesm | MIT. `tools/geo/build_geo.py` turns its files into the ones TA reads; the drawing in `ta.cpp` is written anew. |
| Letters: Sofia Sans and Sofia Sans Extra Condensed (`src/ta_fonts.h`) | The Sofia Sans Project Authors, https://github.com/lettersoup/Sofia-Sans | SIL Open Font License 1.1. Cut to the weights and letters TA draws by `tools/make_fonts.py`. |
| zig (build toolchain) | https://ziglang.org | MIT |

Player names, club names and crests belong to their owners and are read from the user's own game at runtime.
Journalists, staff names and quotes inside the app are invented.

## Trophy pictures
The pictures in `modules/technical_area/trophies` (77 competitions) come from the **sortitoutsi Football Manager Trophies Megapack** (version 2026.12), a free community pack: https://sortitoutsi.net/graphics/megapack/1429. They were cropped, reduced and renamed to this game's competition ids; nothing else was changed. Thanks to sortitoutsi and everyone who contributes to the pack. The trophies themselves belong to their competitions.

## Modules in the download
The AI transfers, budget, write guard, ML Home and ML_FastForward modules come from [FL27-Toolkit](https://github.com/Sea-Bassey/FL27-Toolkit) (PolyForm Noncommercial 1.0.0). The AI transfers module is a port of LM AI Director 1.3.0 by Adriel (MIT). ML_FastForward's day-loop hook was found and documented by Crow aka KonEllin (dynamicrealism.net, DR UCL League Phase "H17").

## Crests, league logos and portraits
Club crests and competition logos in `crests` and `comps` are the game's own emblems, taken from the game's files for clubs and competitions the usual logo packs do not cover; they belong to their owners. The staff portraits in `avatars` and the scene pictures in `scenes` (board room, media room, arrivals and the rest) were made for Technical Area with an image generator and show no real people or places.
