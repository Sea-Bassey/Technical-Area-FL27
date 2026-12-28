# Rules that change

The clubs of your league vote for new rules from time to time. A rule counts for a few seasons and is then voted out, so the way you build a squad changes with it.

## The rules

| Rule | What it says | What it does to the other clubs of the league |
|---|---|---|
| Home-grown quota | At most 17 players of 22 and over from abroad | One signing fewer in a window |
| Squad limit | At most 25 players of 22 and over | One signing fewer in a window |
| Loan limit | At most 3 players on loan from other clubs | nothing |
| Spending rule | Fees paid less fees received in a season: at most 12% of the yearly income | Three tenths less money |
| Nobody under 18 from abroad | Players from abroad can be signed once they are 18 | nothing |
| Cheaper tickets | Matchdays bring in a tenth less | nothing |
| Even split of the television money | The clubs at the top get 15% less from television, those in the lower half 15% more | nothing |

"From abroad" goes by nationality: the game does not know where a player was trained. If you are far above the number in the quota or the squad limit when it is voted for, the number is higher (19 or 21, and 27 or 30), so that it can be reached.

## The year of a rule

1. **February or March:** the clubs vote. A letter tells you the rule and where you stand. You have until the end of the summer window.
2. **1 July:** it counts. World lists it under "Rules of our league".
3. **September and February:** when the window has closed, they count. Each player too many costs 1.5% of the yearly income, 6% at most and never more than half of the transfer money, and some of the board's trust.
4. **After three to five seasons:** it is voted out in May and ends on 30 June.

A signing that a rule forbids is stopped, in Technical Area and on the game's own transfer screens, and the reason is shown. A rule belongs to its league: if you move to a club in another one, it stays behind.

## How often

At most two at a time, and a rule does not come back for six seasons. The chance of a vote each year is 30% on Realistic, 45% on More and 75% on Full drama. With **How much happens** off there are no rules.

## Where it is

`TA_RULES` in `src/technical_area.lua`: the rules in `KIND`, the likelihood in `CHANCE`, the spending limit in `SPEND`, the fine in `FINE`. The texts are in `content/rule` and `content/press/rule.txt`.
