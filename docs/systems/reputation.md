# Player reputation

Every player in Technical Area has a reputation of one to five stars. It says how well known he is, not how good he is. An ageing great can be a bigger name than a better young player, and a youngster nobody has heard of has to earn it.

The numbers below are the ones in the code on 26 December 2026.

## The five steps

Behind the stars is a score from 0 to 100.

| Stars | Known as | Score |
|---|---|---|
| ★☆☆☆☆ | Little known | 0 to 30 |
| ★★☆☆☆ | Known in his league | 31 to 49 |
| ★★★☆☆ | Well known | 50 to 70 |
| ★★★★☆ | International name | 71 to 84 |
| ★★★★★ | World star | 85 to 100 |

## Where it begins

Football Life keeps a fame figure from 0 to 7 for each player, which it never shows. That is his real-life reputation. Technical Area turns it into a score:

| Fame in the game | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|
| Score | 5 | 12 | 22 | 34 | 50 | 64 | 77 | 96 |

His rating has a usual score too, which is what a man that good normally has:

| Rating | 60 | 65 | 70 | 75 | 80 | 85 | 90 | 94 |
|---|---|---|---|---|---|---|---|---|
| Usual score | 8 | 16 | 28 | 42 | 58 | 75 | 90 | 97 |

On the first day the score is 65% real-life fame and 35% rating.

> Cole Palmer, rated 87, fame 6: 0.65 × 77 + 0.35 × 81 = **78**, four stars.

Two exceptions:

- For many lower-rated players the game's figure is meaningless. If it is more than 34 points away from what the rating suggests, it is ignored and the rating decides alone.
- Players the game creates during a career (regens) have no real-life past, so the rating decides alone for them too.

In the database we measured, 46,149 players had a rating to work with:

| Stars | Players | Examples (rating) |
|---|---|---|
| 5 | 19 | Harry Kane (92), Kylian Mbappé (90), Jude Bellingham (87), Lionel Messi (85), Cristiano Ronaldo (83) |
| 4 | 74 | Raphinha (88), Cole Palmer (87), Alexander Isak (86), Bukayo Saka (85), Luka Modrić (82) |
| 3 | 3,373 | Morgan Rogers (84), Ezri Konsa (83), Youri Tielemans (83), Ollie Watkins (82) |
| 2 | 9,742 | |
| 1 | 32,941 | |

## How it changes

Three things move the score.

### 1. Real life counts for less every season

The weight of his real-life fame falls by 22% a season, and his rating takes its place.

| Seasons since the start | 0 | 1 | 2 | 3 | 5 | 8 | 10 |
|---|---|---|---|---|---|---|---|
| Real-life fame | 65% | 51% | 40% | 31% | 19% | 9% | 5% |
| Rating | 35% | 49% | 60% | 69% | 81% | 91% | 95% |

So an old great keeps his name for some seasons after his legs have gone, and by the middle of a long career everybody is known for what he has done in your world.

### 2. What he does adds or takes away points

| What happened | Points | Who |
|---|---|---|
| Wins the Ballon d'Or | +12 | every player in the world |
| Second in the Ballon d'Or | +7 | every player |
| Third | +5 | every player |
| Fourth to tenth | +3 | every player |
| Eleventh to thirtieth, the rest of the nominees | +1.5 | every player |
| World team of the season | +6 | every player |
| Golden boot (most goals in any league) | +6 | every player |
| Team of the season | +3 | every player |
| Wins the Champions League with you | +5 | your players with 10 matches or more |
| Wins any other trophy with you | +3 | your players with 10 matches or more |
| Good form | up to +1.5 a month | your players |
| Poor form | down to -1 a month | your players |
| Hardly ever plays (under 15% of your matches, and not injured) | -0.3 a month | your players |

Prizes add up. A forward who wins the Ballon d'Or and the golden boot, and is in both teams of the season, gains 27 points that summer, though no more than 25 ever count at once.

Form is his average rating over his last five matches, held against the others in your side who play. A player rated higher is also expected to do better, by 0.025 for each point of rating. A month 0.4 above what is expected gives +0.9, one 0.4 below takes 0.9. Differences of less than about 0.14 are ignored. July and August do not count, and he must have played at least 30% of your matches. The game does not give us monthly form for other clubs' players, so only your own players have it.

Because he is held against his own team-mates, form cannot lift a whole squad. A great season for the team shows in trophies and prizes instead.

### 3. Points fade

Every point is worth half after two years.

| A Ballon d'Or win | That summer | 1 year later | 2 years | 4 years | 6 years |
|---|---|---|---|---|---|
| Points | +12 | +8.5 | +6 | +3 | +1.5 |

All his points together can lift him by 25 at the most and pull him down by 15 at the most.

Winning the Ballon d'Or also raises the player's rating, as before, and a higher rating lifts his usual score as well.

## What it does

| | ★ | ★★ | ★★★ | ★★★★ | ★★★★★ |
|---|---|---|---|---|---|
| Wage he asks for | -4% | -2% | as rated | +6% | +12% |
| How badly he takes the bench | normal | normal | normal | 1.2 times | 1.4 times |
| Your commercial and sponsor income, for each such player | | | | +0.4% | +1% |
| Your supporters when he signs | | | | +3 | +6 |
| Your supporters when he is sold | | | | -3 | -6 |

- **Transfer fees** depend on the score, not on the stars. The market value already includes his rating, so only the fame beyond it counts: 1% for each point above or below the usual score of his rating, from 12% cheaper to 25% dearer. It works the same when clubs bid for your players.
  Whether the clubs' fees follow this in the game is not confirmed yet.
- **Income** from famous players is capped at 6% in all.
- **Moving to a smaller club**: four and five star players see sooner that your club is a step down for them.
- **The Ballon d'Or**: a big name gets up to two extra points in the [voting](ballon-dor.md), about half of what usually separates first and second. The reputation he won through the award itself is left out, so one win does not bring the next.
- **The dressing room**: from three stars up, a player has more weight in the hierarchy, 1.5 points for each star above two.
- **Letters**: once a month at most, when one of your players gains or loses a star. He has to be a full point past the line, so nobody goes up and down every month.

> Two players rated 82 with the same market value of €40 million. One has fame 5 in the game (three stars), the other fame 7 (five stars). The first club asks about 1% less than normal, the second about 20% more, so roughly €39.5 million against €48 million, before the other things that move a fee.

## Where to see it

- The player card: stars under Overall and Potential, with an arrow when his name has risen or fallen in the last half year.
- The player card, Season: the score as a bar, and the things that moved it most.
- Squad: under every name on the portraits, and in the last column of the extended table.
- Squad, Compare: one row for both players.

## Simulated careers

These careers were run through the real code. The ratings come from the rule that ages players every July, the stars from the reputation code. **What is invented is the luck**: match form and prizes were drawn at random, with better players having better chances (a player rated 89 or more wins the Ballon d'Or in one season out of ten, one rated 82 to 85 in one out of a thousand). All six players are made up, and each is always at your club. The Ballon d'Or's effect on the rating is left out.

Rating, score and stars are those of August, before the season in the same row. What he did shows in the row below it.

### A wonder kid

Left winger, 18, rated 78 and already famous in real life (6).

| Season | Age | Rating | Score | Stars | What he did that season |
|---|---|---|---|---|---|
| 2026/27 | 18 | 78 | 68 | ★★★☆☆ |  |
| 2027/28 | 19 | 85 | 73 | ★★★★☆ |  |
| 2028/29 | 20 | 88 | 80 | ★★★★☆ | golden boot, Ballon d'Or: 5th |
| 2029/30 | 21 | 89 | 91 | ★★★★★ | Champions League, team of the season, world team of the season, golden boot |
| 2030/31 | 22 | 90 | 100 | ★★★★★ | world team of the season |
| 2031/32 | 23 | 89 | 100 | ★★★★★ |  |
| 2032/33 | 24 | 89 | 100 | ★★★★★ | won the Ballon d'Or |
| 2033/34 | 25 | 89 | 100 | ★★★★★ | Premier League |
| 2034/35 | 26 | 88 | 100 | ★★★★★ | Ballon d'Or: 3rd |
| 2035/36 | 27 | 89 | 100 | ★★★★★ |  |
| 2036/37 | 28 | 89 | 100 | ★★★★★ | Premier League, Ballon d'Or: 27th |
| 2037/38 | 29 | 88 | 93 | ★★★★★ | Premier League |
| 2038/39 | 30 | 88 | 91 | ★★★★★ | team of the season, Ballon d'Or: 8th |
| 2039/40 | 31 | 85 | 87 | ★★★★★ |  |

### A late bloomer

Striker, 23, rated 70, hardly known (2), with the potential to be very good.

| Season | Age | Rating | Score | Stars | What he did that season |
|---|---|---|---|---|---|
| 2026/27 | 23 | 70 | 24 | ★☆☆☆☆ |  |
| 2027/28 | 24 | 75 | 27 | ★☆☆☆☆ |  |
| 2028/29 | 25 | 74 | 30 | ★☆☆☆☆ |  |
| 2029/30 | 26 | 79 | 51 | ★★★☆☆ |  |
| 2030/31 | 27 | 81 | 59 | ★★★☆☆ |  |
| 2031/32 | 28 | 82 | 70 | ★★★☆☆ | Premier League, Ballon d'Or: 14th |
| 2032/33 | 29 | 81 | 71 | ★★★★☆ |  |
| 2033/34 | 30 | 80 | 66 | ★★★☆☆ |  |
| 2034/35 | 31 | 80 | 60 | ★★★☆☆ | Premier League |
| 2035/36 | 32 | 80 | 68 | ★★★☆☆ |  |
| 2036/37 | 33 | 80 | 63 | ★★★☆☆ |  |
| 2037/38 | 34 | 79 | 55 | ★★★☆☆ |  |
| 2038/39 | 35 | 78 | 51 | ★★★☆☆ |  |
| 2039/40 | 36 | 76 | 43 | ★★☆☆☆ |  |

### A solid defender

Centre back, 26, rated 78, fame 4. He is good every year and wins little.

| Season | Age | Rating | Score | Stars | What he did that season |
|---|---|---|---|---|---|
| 2026/27 | 26 | 78 | 50 | ★★★☆☆ |  |
| 2027/28 | 27 | 78 | 50 | ★★★☆☆ |  |
| 2028/29 | 28 | 80 | 52 | ★★★☆☆ |  |
| 2029/30 | 29 | 80 | 52 | ★★★☆☆ |  |
| 2030/31 | 30 | 81 | 59 | ★★★☆☆ |  |
| 2031/32 | 31 | 81 | 60 | ★★★☆☆ |  |
| 2032/33 | 32 | 81 | 65 | ★★★☆☆ | Premier League, Ballon d'Or: 14th |
| 2033/34 | 33 | 81 | 67 | ★★★☆☆ |  |
| 2034/35 | 34 | 80 | 66 | ★★★☆☆ |  |
| 2035/36 | 35 | 79 | 61 | ★★★☆☆ |  |
| 2036/37 | 36 | 77 | 51 | ★★★☆☆ |  |
| 2037/38 | 37 | 75 | 44 | ★★☆☆☆ |  |
| 2038/39 | 38 | 73 | 38 | ★★☆☆☆ |  |

### Two world stars of 30, one living on pace and one on passing

Both begin at 90 with fame 7. First the quick right winger:

| Season | Age | Rating | Score | Stars | What he did that season |
|---|---|---|---|---|---|
| 2026/27 | 30 | 90 | 93 | ★★★★★ | Premier League |
| 2027/28 | 31 | 87 | 92 | ★★★★★ |  |
| 2028/29 | 32 | 85 | 90 | ★★★★★ | Ballon d'Or: 27th |
| 2029/30 | 33 | 85 | 87 | ★★★★★ |  |
| 2030/31 | 34 | 83 | 83 | ★★★★☆ | Ballon d'Or: 10th |
| 2031/32 | 35 | 81 | 72 | ★★★★☆ |  |
| 2032/33 | 36 | 78 | 62 | ★★★☆☆ |  |
| 2033/34 | 37 | 77 | 53 | ★★★☆☆ |  |
| 2034/35 | 38 | 75 | 53 | ★★★☆☆ |  |

And the playmaker:

| Season | Age | Rating | Score | Stars | What he did that season |
|---|---|---|---|---|---|
| 2026/27 | 30 | 90 | 93 | ★★★★★ | team of the season, world team of the season |
| 2027/28 | 31 | 90 | 100 | ★★★★★ | Ballon d'Or: 29th |
| 2028/29 | 32 | 91 | 100 | ★★★★★ | Premier League, Champions League, team of the season |
| 2029/30 | 33 | 91 | 100 | ★★★★★ | team of the season, world team of the season |
| 2030/31 | 34 | 91 | 100 | ★★★★★ | Premier League, team of the season, won the Ballon d'Or |
| 2031/32 | 35 | 91 | 100 | ★★★★★ | team of the season |
| 2032/33 | 36 | 90 | 100 | ★★★★★ | Premier League |
| 2033/34 | 37 | 88 | 100 | ★★★★★ | Premier League |
| 2034/35 | 38 | 88 | 100 | ★★★★★ |  |

### A regen from the academy

Central midfielder, 17, rated 62. He has no real-life past, so everything is earned.

| Season | Age | Rating | Score | Stars | What he did that season |
|---|---|---|---|---|---|
| 2026/27 | 17 | 62 | 11 | ★☆☆☆☆ |  |
| 2027/28 | 18 | 67 | 20 | ★☆☆☆☆ |  |
| 2028/29 | 19 | 72 | 34 | ★★☆☆☆ |  |
| 2029/30 | 20 | 77 | 51 | ★★★☆☆ |  |
| 2030/31 | 21 | 80 | 60 | ★★★☆☆ |  |
| 2031/32 | 22 | 81 | 69 | ★★★☆☆ | team of the season |
| 2032/33 | 23 | 80 | 68 | ★★★☆☆ |  |
| 2033/34 | 24 | 81 | 65 | ★★★☆☆ |  |
| 2034/35 | 25 | 81 | 73 | ★★★★☆ |  |
| 2035/36 | 26 | 80 | 63 | ★★★☆☆ |  |
| 2036/37 | 27 | 79 | 61 | ★★★☆☆ |  |
| 2037/38 | 28 | 79 | 58 | ★★★☆☆ |  |
| 2038/39 | 29 | 80 | 62 | ★★★☆☆ |  |
| 2039/40 | 30 | 80 | 62 | ★★★☆☆ |  |

### Five hundred careers of each

One career is one roll of the dice, so here is the average of 500 for each kind. Stars first, rating in brackets. The two world stars stop at 38.

| Kind | Year 1 | Year 3 | Year 5 | Year 7 | Year 9 | Year 11 | Year 13 | Ever 5 stars | Most stars, average |
|---|---|---|---|---|---|---|---|---|---|
| Wonder kid | 3.0 (78) | 4.2 (87) | 4.7 (88) | 4.8 (88) | 4.9 (89) | 4.8 (88) | 4.6 (86) | 97% | 5.0 |
| Late bloomer | 1.0 (70) | 2.5 (78) | 3.2 (82) | 3.4 (82) | 3.3 (81) | 2.9 (79) | 2.4 (76) | 13% | 3.7 |
| Solid defender | 3.0 (78) | 2.8 (79) | 2.8 (79) | 2.7 (78) | 2.5 (77) | 2.2 (74) | 1.8 (72) | 1% | 3.1 |
| World star on pace | 5.0 (90) | 5.0 (87) | 4.5 (84) | 3.6 (79) | 2.6 (75) |  |  | 100% | 5.0 |
| World star on passing | 5.0 (90) | 5.0 (89) | 5.0 (88) | 4.8 (86) | 4.4 (84) |  |  | 100% | 5.0 |
| Regen from the academy | 1.0 (62) | 1.7 (71) | 2.8 (80) | 3.4 (82) | 3.5 (83) | 3.6 (83) | 3.6 (82) | 25% | 4.0 |

What this shows:

- **Fame follows the player he becomes.** A gifted regen starts with one star and has three to four at his best. One in four becomes a world star at some point.
- **A big name outlives his legs, but not for ever.** The winger who lives on pace still has four to five stars after four years, when his rating is down to 84. Four years later he has two to three. The playmaker keeps his level and his name.
- **Being solid is not enough for a fourth star.** The defender stays just under three and slowly slips.
- **Your own players have no advantage.** Form counts against their team-mates, so a player does not become famous only by being at your club.
- **Stars do not jump about.** Over a career they changed 2.9 times on average.

## If you want it different

There is no switch for reputation at the moment. The numbers are choices, not facts from the game, so tell us if a player's stars look wrong to you or if fame moves too fast or too slowly.
