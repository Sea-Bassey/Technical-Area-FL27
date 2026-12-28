# The Ballon d'Or

Technical Area works the race out on the first day of every month, for all the leagues the game follows, and gives the award at the end of the season. The thirty best are on World, Awards.

The numbers were set by holding them against the real votes of 2011 to 2026. On those seasons they pick the real winner in 10 out of 15, and have him in the first three in 13. In four of the other five, a World Cup, a European Championship or a Copa América decided the vote, and Technical Area cannot see international football.

The numbers are the ones in the code on 26 December 2026.

## Who can win

A player must have played at least half of his club's league matches, and never fewer than five.

## The sum

**1. His league season**

| | Points |
|---|---|
| Start | 65 |
| Average rating | 18 for each full point above 6.5 |
| Goal | 0.4 |
| Assist | 0.4 |

This is then multiplied by his league:

| League | Factor |
|---|---|
| Premier League, La Liga, Serie A, Bundesliga, Ligue 1 | 1.00 |
| Portugal, Netherlands, Belgium, Turkey, Scotland, Austria, Switzerland, Brazil, Argentina, Mexico, United States, Saudi Arabia | 0.82 |
| Other first divisions | 0.70 |
| Second divisions | 0.62 |

The first in the table get 1% more, and a little less down to fifth place.

**2. Europe**

| | Goal | Assist | Rating above 6.5 |
|---|---|---|---|
| Champions League | 0.8 | 0.4 | 2 for each full point |
| Europa League | 0.5 | 0.3 | |
| Conference League | 0.4 | 0.2 | |

**3. How far his club went**

| | Won it | Lost the final | Lost the semi-final |
|---|---|---|---|
| Champions League | 10 | 4 | 2 |
| Europa League | 2 | 0.8 | 0.4 |
| Any other cup | 1.5 | 0.6 | 0.3 |
| Conference League | 1 | 0.4 | 0.2 |
| League title | 3 | | |

Only the furthest round counts, so a winner has 10 and not 16. The points count from the day his club gets there, before the match is played. The loser of a super cup played over one match gets nothing.

**4. His name**: up to 2 points for his [reputation](reputation.md). Nothing below a score of 40, one point at 70 and two at 100. What he gained from the Ballon d'Or itself is left out.

**5. The jury**: up to 6 points either way for the season, and up to 1 for the talk of the month. Small differences are much more likely than big ones. They are drawn for each career, player and season, so loading a save does not change the vote.

## An example

| | Striker, champion of England | Midfielder, Champions League winner in Spain |
|---|---|---|
| Rating, goals, assists | 7.50, 27, 6 | 7.45, 9, 14 |
| League season | (65 + 18 + 10.8 + 2.4) × 1.01 = 97.2 | (65 + 17.1 + 3.6 + 5.6) × 1.00 = 91.3 |
| Champions League | 5 goals, 1 assist, 7.2: 5.8 | 4 goals, 4 assists, 7.5: 6.8 |
| Trophies and finals | 3 | 10 |
| Name | 90 points of reputation: 1.7 | 75 points: 1.2 |
| **Before the jury** | **107.7** | **109.3** |

The midfielder leads by less than two points, so the jury decides.

## Does the same player always win?

He should not, but a truly dominant one can. We made up 250 worlds and gave out 35 awards in each:

| | The same winner two years running | Different winners in 35 years |
|---|---|---|
| Without reputation | 17.6% | 12.3 |
| With reputation, as it is now | 18.2% | 11.8 |

So reputation barely changes who wins. The players in this test are simpler than those in the game. It shows the difference between the two rows, not how often one man will win in your career.

## What it brings

- The winner's rating and value go up.
- **Reputation**: +12 for the winner, +7 for second, +5 for third, +3 for places four to ten and +1.5 for the rest of the thirty.
