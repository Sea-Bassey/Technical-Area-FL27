# Rival managers

A manager you keep meeting can become your rival. He stays one when he moves to another club, and when you do.

## How a manager becomes a rival

Every match against a manager counts:

| What | Points |
|---|---|
| A match | a quarter of a point |
| Somebody won | a quarter more |
| By three goals or more | 1.5 more |
| In a cup | 1 more |

The points fade by half each year. A manager you have met at least three times becomes a rival at 5 points on Realistic, 4.5 on More and 4 on Full drama. You have at most three rivals at a time, and never two new ones within two months. With **How much happens** off there are none.

## Who leads

- **He has the better of you:** two wins more than you.
- **You have the better of him:** two wins more than he has.
- **Even:** anything between.

When that changes, you get a letter with the whole list.

## What it does

- **He moves:** when the game gives a rival another club, you are told where he works now and when you meet. Your former clubs' matches against him count as well.
- **Match days:** the assistant's preview, the match report and the press room know who sits on the other bench. A win against a rival gives 2 points with the supporters and 1 with the board, a defeat takes as much.
- **The market:** while you have the better of him, his club asks a tenth more for its players and comes for yours sooner.
- **World** lists your rivals, their clubs and the record.
- **It fades** when you have not met for a year and a half, or when he is down to 2 points.

Measured over 40 simulated careers in a league of 20: the first rival comes after a bit more than two seasons on Realistic, there are between one and two at a time after that, and about six different ones in 15 seasons.

Everything here comes from the matches of your own career and the clubs the game gives a manager. Nothing is made up about a real person, and nobody is quoted.

## Where it is

`TA_FOE` in `src/technical_area.lua`: the points needed in `NEED`, the most at a time in `MOST`. The texts are in `content/foe`, `content/preview/foe.txt`, `content/report/foe.txt` and `content/press/foe.txt`.
