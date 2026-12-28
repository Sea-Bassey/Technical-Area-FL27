# A world that shifts

Now and then something happens to another club that lasts for seasons. It comes from your own league in at least half the cases, or from one that you follow. You read about it in a letter, once more every September, and when it ends. The World page lists the clubs that are changing.

It needs AI transfers v155.

## What can happen

| What | To which club | How long | What changes there |
|---|---|---|---|
| New owners with money | A club from the middle of its league | 3 to 5 summers | Four times the transfer money, two more signings a window, and bigger names want to come |
| It has to save | One of the four strongest of its league | 2 or 3 summers | Less than a third of the money, one signing fewer, and nobody is kept from leaving |
| A golden generation | A club outside the first two, with at least four players of 21 or under | 3 summers | The potential of every player of 21 or under goes up by 2 each July, to 94 at most |

These clubs really buy, sell and grow by it: the transfer module plans their windows with those numbers. Clubs that belong to a group or sign only from home never get new owners, nor do clubs in Germany, where the members keep the majority.

## How often

The setting **How much happens** decides. Something can begin before the summer window and before the winter window. Three can go on at once, one of each kind, and a club that has been through one is left alone for eight years. Measured over 400 simulated seasons:

| Setting | A new one begins | Going on at a time, on average |
|---|---|---|
| Off | never | 0 |
| Realistic | in 2 seasons of 5 | 1.3 |
| More | in 3 seasons of 5 | 1.9 |
| Full drama | in 4 seasons of 5 | 2.5 |

## What it means for you

- **New owners:** they come for your players more often, also for better ones than their own, and pay about a third more. What they sell costs 15% more.
- **It has to save:** its players cost a quarter less, and it buys nobody from you.
- **A golden generation:** the letters name its best youngsters. They cost what they are worth, and they are worth more every summer.
- The assistant mentions it before you play such a club, and the press asks about it once.

Your own club is never one of them. If you take over a club while something is going on there, nothing of it counts while you are there.

## Example

A made-up world, 30 summers with and without:

| Club | Spent a summer | Rating of its best signing | Players who left | Rating of the best who left |
|---|---|---|---|---|
| Middle of the table, as it was | 23 million | 71 | 1.6 | 67 |
| The same with new owners | 84 million | 78 | 0.3 | hardly anybody |
| One of the biggest, as it was | 50 million | 70 | 2 | 83 |
| The same when it has to save | 57 million | 78 | 4 | 86 |

The big club took in 365 million in those summers instead of 140. It spends more in a summer than before because it has to replace four men, but only a small part of what it gets for them.

## For those who change files

The kinds, their length and effects are in `TA_SHIFT.KIND`, the likelihood in `TA_SHIFT.CHANCE`, both in `src/technical_area.lua`. The texts are in `content/shift`, `content/preview/shift.txt` and `content/press/shift.txt`.
