# Rival bids

While you talk to a club about a player, another club can come in for him, on any day of the window. Until now that happened on deadline day only.

## What happens

- It can happen once in a deal, while you are still talking about the fee and at least three days of the window are left. Each day the chance is about one in twenty.
- The rival is a real club that could sign him: it has the money, the room and a use for him.
- The price goes up by 5 to 10%. If they had named a figure, it goes up too.
- The rival wants its answer by a certain day, four to eight days off. A scout with a good eye hears of it earlier, which gives you more time.
- **Agree a fee before that day and he is yours to talk to.** Otherwise the rival signs him two times out of three, really and in the game's own world. If not, it goes away and the price is what it was.

It shows on the deal, in the list of talks and in a letter. **How much happens** set to Off switches it off.

## Where it is

`NEG.rivals` in `src/technical_area.lua`. The texts are `rivalbid`, `rivalwon` and `rivalout` in `content/move`. The move itself is `rival_buy` in AI transfers.
