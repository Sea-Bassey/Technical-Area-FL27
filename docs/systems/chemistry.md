# Player chemistry

Two good players who have never met are not a pair yet. Technical Area keeps a figure for every two men in our squad: how well they know each other on the pitch, and how well they get on. The Chemistry view under Squad draws it for the eleven in our Game Plan.

The numbers below are the ones in the code on 26 December 2026. They were tested in simulated seasons. The effect on form has not been watched in a real match yet.

## Two figures for each pair

**Understanding**, 0 to 100, comes from playing side by side. **Getting on**, 0 to 100, comes from who they are and what has happened between them.

Chemistry = 0.7 × understanding + 0.3 × getting on

| Chemistry | In words | Line on the pitch |
|---|---|---|
| 75 to 100 | In tune | blue |
| 50 to 74 | Know each other | green |
| 25 to 49 | Getting used to each other | amber |
| 0 to 24 | Strangers | red, dashed |

## Understanding

After a match, two men who were on the pitch together close part of the gap to 100:

gap closed = 11% × how close they play × share of the match together × small factors

- **How close they play**: two centre backs count 1, a full back and the winger in front of him 0.9, a centre back and a holding midfielder 0.7. Men who hardly meet still learn a little (0.15).
- **Small factors**: 1.1 with a common language and 0.9 without, 1.1 when one of them is a quick learner (a professional, a thinker, a team player), 1.1 after a win and 0.8 after a defeat by three goals or more.

| Matches side by side, two centre backs, no common language | Understanding |
|---|---|
| 0 | 0 |
| 3 | 27 |
| 6 | 47 |
| 10 | 65 |
| 20 | 88 |

Matches we play use the minutes and positions the game itself counted. Simulated matches use the number of matches each man has played, with 85% of the time together, because nobody tells us who came off the bench.

Outside matches:

- Training alone brings any two men to 30, by 0.15 a day.
- Neighbours in the eleven gain a little more, up to 60, the better the squad knows the game plan.
- Extra work together closes 3% of the gap to 70 a day and ends at 66. Two pairs at a time.
- After three weeks without a match together it fades by 0.08% a day, about a quarter in a year.

**The first day.** Nobody can tell us who has played with whom before. The fourteen best are taken to know each other (about 62), the rest less (44 or 32), and youngsters twelve points lower. From then on every newcomer starts at nothing.

## Getting on

It starts at 48, with up to 8 points either way that belong to the pair: some people just do, and some don't.

| What | Points |
|---|---|
| The same country | +16 |
| A common language | +9 |
| Neither | -4 |
| Up to three years apart | +6 |
| Ten years or more apart | -5 |
| A mentor, leader or team player of 28 or more with a man of 22 or less | +12 |
| Two hot heads | -14 |
| One loud, one quiet | -8 |
| Both easy to be with | +6 |

On top of that comes what happens: wins, an evening out with the squad, a talk, a row. It can move the figure by 40 points at most and wears off by 1% a day.

## The eleven

Every two neighbours count by how close they play. With three or more in a line, two men with another between them count about a third. The figure for the side is the average of all of them. The back, the midfield and the front have their own.

> In a simulated career the first eleven began at 59. After six matches with the same men it stood at 71, at Christmas at 84. The next summer three men were sold and three came: 73 in August, 80 by the middle of September.

## What it changes

After a match, each starter may gain or lose one step of form:

chance = 20% × (his chemistry with the men around him - 60) ÷ 40, and never more than 20%

At 60 nothing happens. At 90 he gains a step after about one match in seven. At 40 he loses one after about one in ten.

Two simulated seasons with the same eleven were played with it and without it. The squad's average form was 3.54 with it and 3.47 without it, on a scale from 0 to 4. That is a side that never changes, so it is close to the most it can do. Settings, Inbox and events, "Chemistry shows in form" turns it off. The page then stays as information.

## What we can do

- **Keep two men together.** Nothing helps as much.
- **Train them together.** It gets a new pair started.
- **Sit them down.** Works four times out of five, three out of five with two hot heads: 14 points for getting on. When it doesn't, it costs 4. One talk a week, and one a month with the same two.

## What happens by itself

- Two men of whom at least one is a hot head, and who don't get on (below 32), may have words at training. Both are in a worse mood for a while, and they get on 15 points worse. Sixty days lie between two rows. "How much happens" in Settings sets how often, and Off means never.
- When a man leaves, those who were in tune with him miss him.
- The assistant writes when two neighbours have become a pair, once in six weeks at most. In the match preview he says when two men start side by side who hardly know each other.
