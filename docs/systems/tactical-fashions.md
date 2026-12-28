# Tactical fashions

From time to time many clubs take to the same way of playing. For two to four seasons most of your league presses high, sits deep, keeps the ball, kicks it long, goes down the wings or crowds the middle. Then it passes, and every club goes back to its own way. That holds for a club that has gone down since, too. A manager who is new at a club starts from his own plan.

It needs AI transfers v156.

In the game this has been seen at one club so far. If you notice it, or don't, tell us.

## The six fashions

| Fashion | What changes in the clubs' Game Plans | What helps against it | Dearer players |
|---|---|---|---|
| Everybody presses | Aggressive pressing, defensive line 2 higher, compactness 1 higher | Go long early, with somebody quick behind their line | DMF, CMF |
| Sitting deep | They drop off and counter, defensive line 2 lower, compactness 2 higher | Patience, and one more man at the back | CB |
| Keeping the ball | Possession play and short build-up, support range 2 shorter | Press the first pass, or wait in the middle | GK, CMF |
| The long ball is back | Long build-up and counter-attacks, support range 2 longer | Drop off and win the second ball | CF |
| Down the wings | Attacks on the flanks, compactness 1 lower | Defend wide, attack behind the full backs | LB, RB, LMF, RMF, LWF, RWF |
| Through the middle | Attacks through the centre, compactness 2 higher | Close the middle and play round them | AMF, SS |

## Who goes along with it

Clubs of your own league and of the leagues you follow. In the first season about 40% of them, then about 70%, and in the last season about 45%. Which clubs these are is drawn once per career. A club known for its own way of playing keeps it (the clubs with a `style` in `fl27_club_ways.txt`), and your own club is never touched.

The clubs change over in July, ten a day. TA keeps how each of them played before and works everything out from that, so after the fashion they play exactly as they did.

## How often

A new one can begin each July when none is on, but never in the season a career begins in: in 5 of 10 summers on Realistic, 7 on More, 9 on Full drama. The same fashion does not come back for six seasons. With **How much happens** off there are none, and clubs that had joined one go back the next July.

## What you notice

- A letter from the analysts at the end of August with the number of clubs that play like that, read from their Game Plans, and what helps against it. One each season, and one when it is over.
- The assistant's preview of an opponent, whose tips always come from the opponent's real plan.
- A question in the press room, and "In fashion" on the World page.
- Players for the positions that everybody wants cost an eighth more, and bids for yours are an eighth higher.

## Where it is

`TA_FASHION` in `src/technical_area.lua`: the kinds in `KIND`, the likelihood in `CHANCE`. The texts are in `content/fashion`, `content/preview/fashion.txt` and `content/press/fashion.txt`. The module's part is `club_style` in AI transfers.
