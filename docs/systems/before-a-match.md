# Before a match

Two things happen in the days before a match: the other club may change its plan for you, and your assistant writes down two plans of his own.

## The other club's plan

Three days before the match TA compares the best eleven of both clubs. The home side counts one point more.

| How they see it | What they change | On the Matchday page |
|---|---|---|
| 5 points or more better than us | Aggressive pressing high up, defensive line 2 higher, 1 more in attack | They come at us from the start |
| 2 to 4 better | Aggressive pressing, defensive line 1 higher | They push up a little for us |
| About as good as us | Nothing | |
| 2 to 4 weaker | Defensive line 1 lower, compactness 1 higher | They sit a little deeper for us |
| 5 or more weaker | They drop off and counter, defensive line 3 lower, compactness 2 higher, 1 more in defence | They wait at the back for the counter |

- A club known for its own way of playing keeps it (the clubs with a `style` in `fl27_club_ways.txt`). Only its defensive line moves, by one.
- The day after the match it plays its own way again.
- It is the plan they kick off with. What the game does with it during the match is the game's own business.
- The assistant's preview tells you when they have changed something.
- **Settings, Difficulty, "Opponents change their plan for us by strength"** switches it off. It is on by default.

## The assistant's two plans

Under "The keys" on the Matchday page your assistant says what he would change **if we go behind** and **if we are ahead late**. He starts from the first preset of our Game Plan and from how they play.

- **Put them in presets 2 and 3** writes both into the Game Plan: ahead late in preset 2, behind in preset 3. You choose them during the match.
- **Put mine back** restores what was in those two presets.
- A better assistant sees more. With one or two stars there is only the plan for going behind, in general words. With three he has both and thinks of this opponent. With four or five he also says who should come on for whom.

## Where it is

`TA_SETUP` and `TA_PLANS` in `src/technical_area.lua`. The texts are in `content/preview`.
