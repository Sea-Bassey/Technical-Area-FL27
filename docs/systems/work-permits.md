# Work permits in England

At an English club, a player from outside Britain and Ireland needs a work permit before he can join. It is off until you turn it on: Settings, Difficulty, **Work permits in England**.

## The points

He needs 15. They follow the FA's rules for 2026/27, a little simplified.

| For | Points | What we go by |
|---|---|---|
| His country | 0 to 10, or a permit at once | Whether he is called up, his rating, and his country's step in the FIFA ranking of 20 July 2026 (first 10, 20, 30, 50, the rest) |
| His minutes in the league | 0 to 12 | His starts and appearances this season, and the league he plays in |
| Europe or South America | 0 to 15 | A club in the league phase of a cup, and his minutes |
| His club's place in the table | 0 to 6 | The table, and before the tenth match how good the clubs are |
| The strength of the league | 2 to 12 | Six bands: the five big leagues are the first |

No points are needed by a regular of a strong national team, or by a man who plays at least three league matches in ten for another English club.

**Young talents.** A man of 23 or younger without the points can still come if his country calls him up or he plays at least one match in ten. The Premier League and the Championship allow four such men at a club, League One and League Two two. A place is free again when one of them has the points, plays regularly or leaves.

## Examples

| Player | Points | Permit |
|---|---|---|
| Plays every match for the champions of Portugal, not in his national team | 10 + 5 + 10 = 25 | yes |
| Plays one match in four for a mid-table side there | 10 | no |
| Regular for Spain at a small club anywhere | none needed | yes |
| Plays every match for the champions of Thailand, 27 years old | 2 + 1 + 2 = 5 | no |
| The same at 20 | 5 | yes, on a place for talents |

## Where you see it

His card says it before any talks: under Contract, and in the scout's verdict with the points one by one. The scouting page and the shortlist count him among those we have no hope of getting. Talks do not open, and the game's own transfer screens refuse him too (with fl27_ai_transfers v162 or newer).

## What is simpler than in real life

- The game knows who is called up, but not who plays for his country. We estimate that from his rating.
- A free agent's last league is taken for a modest one.
- There is no panel to appeal to.
- The clubs of the computer do not keep to it.
- After the career is loaded it takes a short while until all clubs are read. Until then nobody is stopped. They are read again once a week.

## Where it is

`TA_PERMIT` in `src/technical_area.lua`. The tables come from CalcioM 2.2 by Fabian Zettl (MIT) and were compared with the FA's document. The bands of the leagues, the points a league gives and the 15 match it; the finer steps of the other tables are taken as CalcioM has them.
