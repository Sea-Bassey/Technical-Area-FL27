# Changelog

## 0.99.74 (2026-12-13)
Needs the transfer module at v124 for this fix (older ones behave as before).

- Calendar: when the All-Star Tour match went into the summer tour, the club it replaced stayed on the calendar until the next game day, though the game's own schedule had changed. The transfer module kept the fixtures for the day; its list is now dropped at the moment the match joins.

## 0.99.73 (2026-12-13)
From the first All-Star Tour match seen in the game (the fixture joined the August tour).

- The all-stars have their crest in Technical Area (crests\\5129.png); before, the tile showed the letters WS.
- Calendar: the star on the All-Star Tour match is small and sits in the bottom corner. It was large and covered the round's name.

## 0.99.72 (2026-12-13)
The All-Star Tour, first step. Checked with the test harness; the August match itself has not yet been seen in the game.

- The all-star match is now the All-Star Tour: the season's best go round the world to play its champions. The letter, the calendar tile and the wording say so.
- The tour comes only for champions: a league title or a continental cup. A domestic cup alone no longer brings it. A league title did not bring the invitation at all before (only cup finals were looked at); it does now.

## 0.99.71 (2026-12-13)
Needs the transfer module at v123. Checked with the test harness; the offer itself was proven in the game by the transfer module's own test (an offer made, shown on the game's screen, accepted, the manager moved).

- Career, The job: "Game offer" is back beside each club under Who is looking, on a route that works. The game's own code makes the offer when the next day passes, and it then shows on the game's List of Offers, where it is accepted or turned down. Answering from here is still the game's to do.

## 0.99.70 (2026-12-13)
From a session on 0.99.67, with the transfer module's log beside it.

- Career, The job: "Turn it down" on the game's offer and "Game offer" beside a club are gone. In the game, a club turned down here stayed on the List of Offers as "Offer Received", and a club added here did not appear: the game keeps its live offers somewhere the saved list does not reach. The offer is still shown, and "Answer in the game" opens the game's menu, where both answers work.

## 0.99.69 (2026-12-13)
The demo as an advert: shorter, with more pop-ups. Checked with the test harness and the offline screenshot rig; not yet seen in the game.

- Under three minutes (about 2:40) in 34 parts: the best of each page rather than every tab.
- The awards night plays in the demo: the Golden Boot, the manager of the year, the Ballon d'Or and our season, a card each.
- The app's own pop-ups appear as things are done: objectives agreed, an answer given, a tactic saved, a team talk, an offer sent, a request to the board, a scout sent.
- The demo's data has last season's prizes (Career > Awards: Our prizes, the Ballon d'Or, manager of the month), the season's headlines and the board's new targets on top of the Inbox, and a career summary of three seasons (148 matches, nine trophies).
- The red dot is smaller, and its controller badge stays readable.
- The intro and end cards say it all happens inside Football Life 2027.
- The awards night shows the cups won without their ids.
- ta.log gets one line when the demo ends: its frames, the average and worst frame time, and how many took over 50 ms.

## 0.99.68 (2026-12-13)
From a session on 0.99.67. Checked with the test harness and the offline screenshot rig.

- The demo: the red "Technical Area stopped updating" banner came up while it played. The demo pauses the looks at the game on purpose (0.99.65) and the banner read that as a stop; sider.log had no error. The banner no longer counts the time the demo plays.
- Settings: "Support Technical Area" beside Report a problem opens the GitHub Sponsors page. The repository has a Sponsor button too (.github/FUNDING.yml).

## 0.99.67 (2026-12-13)
The match card. Checked with the test harness and the offline screenshot rig; not yet seen in the game.

- A match is now drawn the way television shows it: both crests stacked on a glossy panel in the home club's colour, a picture behind, the score, and the result's colour along the bottom edge. No league's or broadcaster's marks are used.
- Office: the last result leads Recent results as a card with a headline under it (press it for the match facts), and Next match opens with a preview card carrying the date.
- The papers: a match report leads with the card in place of the plain photograph.
- Match facts: the card is the pop-up's header.

## 0.99.66 (2026-12-13)
A crash, from the crash record (ta.dll 0.99.64, null read in a hover tip) and reproduced in the rig (TA_FLATLEAK=1).

- Career, The job: hovering "Accept in the game" while an offer waited crashed the game. Two tables that do not scroll ("Them against us" on the offer card, "Season by season" on a player's card) asked for a setting meant for scrolling tables; it fell to the next window opened, the hover tip. Both no longer ask for it. World, Transfer news asked for it even when it had no rows to show and opened no table: it now asks only when the table opens. A test holds every use to scrolling tables.

## 0.99.65 (2026-12-13)
The demo, longer and smoother. Checked with the test harness and the offline screenshot rig; not yet seen in the game.

- About three and a half minutes in fifty parts, each caption with a line of detail. New parts: players speak, the Under 21s, the four tabs of a player card (report, abilities, season, contract), another club's page, free agents, done deals, the boardroom, sponsors, coaching, medical, the career's awards. The player card is the best outfield player's.
- Roma are in their third season, with every trophy they could have won: two league titles, two Coppa Italia, two Supercoppa Italiana, the Europa League, the Champions League and the UEFA Super Cup.
- The pointer moves only to what it presses (no drift between clicks). A label beside it says what the controller is doing: LS as it travels, A as it presses, RS as the page scrolls. The intro card says the red dot is the left stick.
- The end card ends on "...and much, much more".
- Recording shows a banner (and no captions): the recording walk only gathers the pages' data, Play is the show.
- While the demo plays, the Lua module does not look at the game (ta_demo_playing): its looks took 75 to 218 ms each in the game and made the demo stutter.

## 0.99.64 (2026-12-13)
The demo, after its first run in the game. Checked with the test harness and the offline screenshot rig; not yet seen in the game.

- An intro card (the name letter by letter, what it is, controller, mouse and keyboard) and an end card.
- A red pointer travels to each tab and sub-tab and clicks it before the page changes, and the pages scroll. About forty parts in two minutes: the Office, the calendar, the Inbox, the board meeting, the press room, the papers, the studio, the rumour desk, tactics, the squad's five views, a player card, the shortlist, a negotiation, three Finances pages, three Staff pages, four World pages, match facts, the career and past seasons, the sidebar, Settings and five themes.
- The board meeting and the other pop-ups open once the page under them has settled (before, the page change closed them at once).
- Captions are drawn in their own fonts at their real size on a solid card (they were enlarged from the small font, which looked hazy).
- The career is filled out for show: two earlier seasons with a league title and two cups in the trophy cabinet, and their squads in Past seasons.
- The screenshot rig finds its stand-in fonts again (it had been drawing everything in the fallback font).

## 0.99.63 (2026-12-13)
The game's job offer as a card of its own. Checked with the test harness and the offline screenshot rig; not yet seen in the game.

- Career, The job: "An offer in the game" is a card across the top of the page. The club (crest, country, stadium, the manager there now, a status chip), the club against ours (league place, best XI, average age, last season, and one line on whether it is a step up or down), and the answer.
- "Turn it down" takes the club off the game's List of Offers, after two questions (transfer module v120, remove_manager_offer). It is refused once an offer is accepted.
- "Accept in the game" opens the game's Management Career menu. Accepting cannot be written from here: the game keeps the agreed contract in its own offers screen, not in the career's list.

## 0.99.62 (2026-12-13)
The game's own job offers. Checked with the test harness and the offline screenshot rig; not yet seen in the game.

- Career, The job: "An offer in the game" shows the club on the game's own List of Offers and whether we have accepted it, with where to answer it. It needs the transfer module at v119 (manager_offers). Only the first club of the game's list is shown: the game's screen listed one club while the list held four, and what the others are is not known yet.
- Career, The job, Who is looking: "Game offer" beside Apply puts that club on the game's own List of Offers, after a question (transfer module v119, add_manager_offer). Not yet proven in the game: try it on a copy of the save first.

## 0.99.61 (2026-12-13)
A self-running showcase for making videos. Checked with the test harness and the offline screenshot rig; not yet seen in the game.

- Settings, Controls: "Play the demo" walks through the best of Technical Area in about two minutes on recorded data, with a bold caption for each part and the button that gets there: the Office, the Inbox, a board meeting, a press conference, the papers, tactics, a player card, Compare, a negotiation, Finances, Staff, the World, transfer news, match facts, the career, both layouts, and five themes picked at random. Nothing reaches the game while it plays, and the theme, layout and page come back when it ends. Any press stops it. It shows only where a demo folder has been set up.
- "Record the demo data" plays the same walk on the career that is loaded and keeps what each page needed, so the demo can play later from any screen.
## 0.99.60 (2026-12-13)
Season on season, for our club and for every other one. Checked with the test harness and the offline screenshot rig; not yet seen in the game.

- League tables (our own and every league on World) have a "Last" column: where each club finished the season before, green when it stands higher now and red when lower, with the points on hover. A club that came up or down reads "new". The places come from the table the transfer module files for each season, so the column appears from a career's second season.
- Another club's page: "Last season" (place, points) and "Record" (won, drawn, lost, goals) in The Club panel.
- Career, History and trophies: "This season against last". The points this pace ends on beside last season's total, and four paired bars (points, goals scored, goals conceded a game, matches won): the bright bar is this season so far, the grey one the whole of last season.
- Career, Past seasons: goals, assists and rating carry the change against the same player's season before.
- A player's card, Season: "Season by season", his finished seasons with us beside this one (overall, appearances, minutes, goals, assists, rating), green or red against the season before.

## 0.99.59 (2026-12-13)
The turn of the season, shown. Checked with the test harness and the offline screenshot rig; not yet seen in the game.

- The season's end and the new season each get a card over everything, shown once. The season's end (the day the review is filed): where we finished against the target, the points, the silver, the top scorer and the player of the season, the squad, the board's confidence, and what the summer brings. The new season (the first look in July): last season in short, the squad a year on, and what the season asks first, with its dates: the board meeting, the season review, the sponsors, the window, the captain and the training plan. Each line opens its page.
- Career, Past seasons: the season in one strip (place against the target and against the season before, points, silverware, goals, players used, clean sheets), four boards with the first five for goals, assists, average rating and minutes, then every player's line as before.
- The Old Boys, the game's testimonial side, have a badge (crests\9999998.png).
- The timing tool: every function of the transfer and budget modules that a look at the game calls is timed. Once a minute sider.log has a line "timing by call" naming the ten most expensive, their cost a look and how often they ran, and the parts of a look are split finer. 0.99.55's fix did not move the 69 ms a look, and offline every read of the game is free, so the next speed fix starts from this line.

## 0.99.58 (2026-12-13)
The first turn of a season (1 July 2027), from the crash record, the career's files and the screenshots.

- A crash on the calendar on 2 July: the crash record points at the calendar reading the first and last match of the fixture list, which is empty for the first days of a new season. The calendar no longer reads an empty list.
- The calendar follows the season: once the date is in July, last season's matches are off it, the month strip starts again at July, and today's month is always in reach. With no fixtures drawn yet it shows the new season's empty months.
- The season was entered twice. In July the game still shows last season's finished table, and it was filed again under the new season: a second season review, a second board verdict, the bonuses paid again, and the season twice under Career. Nothing is filed between July and September now, and a doubled season already in a career's file is read as one.
- The tip over the yellow "not saved" marker was dark letters on a dark box. Every tip uses the theme's text colour.
- A letter left unread for 90 days counts as read.
- Past seasons: a player with more starts than appearances (the game counts them apart) shows his starts as appearances.

## 0.99.57 (2026-12-13)
- Settings, Controls: "Play the tour". Technical Area walks through its pages on its own, for a screen recording: Office, Inbox, the calendar, the papers, the studio and the rumour desk, Club and Tactics, the squad views, Finances, Staff, Transfers, the World views and Career, three to four and a half seconds each (about 100 seconds in all), with the button that gets there drawn at the bottom of the screen. Any button, click, Esc or Space stops it. Pop-ups are left out.

## 0.99.56 (2026-12-12)
- Settings, Controls: "Show button presses". Each new press of the controller (face buttons, bumpers, triggers, Menu and View, stick clicks, the left stick and D-pad directions, the right stick) shows as a button at the bottom of the screen for a second and a half, so a screen recording shows what was pressed. Xbox or PlayStation names follow the button-names setting. Off by default.

## 0.99.55 (2026-12-11)
Notes on 0.99.54 from the first session. Checked with the test harness (two new tests) and the offline screenshot rig.

- Continue opened the game's empty match menu (GK v GK) on a day with no match. sider.log showed the fast forward module already walking the menu to Forward Time by itself ("menu go: start on hub") when Technical Area pressed the home screen's match button as well; that press opened the match menu and cancelled the run. When the module drives the menu, Technical Area no longer presses anything on a day without our match.
- A free agent can sign for another club while we are still talking to him (the transfer module's clubs shop in the same pool). The talks now close with a "Beaten to it" letter naming the club, checked daily and at the signing. Before, the history said "the signing could not be done here: not a free agent" and the deal hung for weeks.
- Renewal talks: "Delegate to the assistant" sits between "Send the offer" and "Walk away".
- Speed: the transfer module's status() reads game memory and a file on every call, and one look made 18 calls. It is read once a look per module now. The two slowest parts in the timing line ("players waiting and the press room", "the inbox, home screen...") were 45 ms of a 55 ms look.
- Report a problem and Send a suggestion open the forms on the public repository, Technical-Area-FL27.

## 0.99.54 (2026-12-11)
The feature batch for the public beta. Checked with the test harness (nine new tests) and the offline screenshot rig; not yet seen in the game.

- Awards (#49): World has a fifth view, Awards: the three races as cards, the league's prizes and the full race table. Career, Awards shows ours: our three best in the squad ranking, our prizes, how often each of ours made the team of the week, and our manager of the month wins.
- The board (#61, #39, #40): "Ask the board" opens a pop-up for transfer money and wages: how much (modest, the usual, nearly double), what it is for, and by when. The size and the reason change the odds and the amount. The meeting shows "What the board expects" and says what signing does. A meeting left alone is chased after 7 days and signed without us after 14 (board trust -4).
- Press room (#56): "Cut it short" ends it quietly; "Walk out" ends it with a scene. Both make the papers the next day; the reporters remember.
- Hide ratings (#57): a Difficulty switch in Settings. Ovr and abilities of other clubs' players show as ?? until a scout has seen them (shortlist, scout reports, single-player scouting).
- Letters (#45, #46): reminders due the same day come as one letter; more letter kinds fold into one (setbacks, early returns, training knocks, new playing styles, payments, the papers); the team of the week letter changes with how many of ours made it, and notes a habit.
- Squad (#13, #12, #11): a new signing rated 78 or more may ask for a shirt number (yes or no, his mood follows). Players rated 85 or more have gold names. Three more squad roles: Regular starter, Hot prospect (22 or under) and Back-up (goalkeepers); two rows in the role picker.
- The assistant (#47, #41): any renewal's talks can be handed to him ("Delegate to the assistant"), with his renewal instructions, even when renewals are not delegated. His stars set how many talks run at once: 5 with one star, up to 9 with five. The Talks card shows "running / allowed". Clubs bidding for our players do not count.
- Youth coach (#8): an eighth staff post on Coaching, on the coaches' market. His stars set how much our 21-and-unders learn in training (x0.85 to x1.3): their own work, new positions and playing styles.
- Rivals' under-21s (#9): once a month, the scout with the best eye for potential writes about the best under-21s at the other clubs of our own league (scout assignments never covered our league). New names each month; they join the scout reports.
- Report a problem: writes modules/technical_area/reports/report_<date>_<time>.txt with the version, the page you were on, the game date, our sider.log lines, the last 40 lines of sider.log from every module and the end of ta.log; copies it and opens the Bug form. GitHub forms are now "Bug" and "Suggestion".

## 0.99.53 (2026-12-11)
- World, league tables: the three cards under the table (last round, top scorers, top assists) gave way to one picture that fills the space. The last and the next round now sit side by side in the league centre, above "Reading the league"; the league's scorers and assists were already there.
- League centre: "Reading the league" is tighter (less padding in its cells, shorter rows, a smaller ring).
- Finances, the boardroom: the "N on course, N open, N behind" line under the objectives bar is gone; the bar stays.
- Dressing room: the squad web is a circle no wider than its card (it was stretched sideways and ran past the edges).
- Calendar: the month strip fills its months grey and light grey in turn. "Calendar" and the month sit on the same centre line as the buttons. The fast forward module's own message shows only while it runs to a date: at rest it could still hold "no Master League loaded" from before the save was loaded.
- Office: "Contracts ending soonest" is gone.

## 0.99.52 (2026-12-11)
- World: LaLiga, the Bundesliga, the Eredivisie and 61 other competitions showed no logo. Their emblems are only inside the game's archives (dt15_x64.cpk), not in any livecpk folder. tools/crests/cpk_emblems.py writes them as modules/technical_area/comps/emb_NNNN.png, and Technical Area reads that folder after the livecpk folders.

## 0.99.51 (2026-12-11)
Notes on 0.99.49 as seen in the game. Checked with the test harness (two new tests) and the offline screenshot rig at 1366x768, 1920x1080 and 2560x1440; not yet seen in the game.

- Squad, First team and Under 21s: the strip of charts above the table is gone. Dressing room: the strip across the top is gone too; "The room" and "Assistant's read" are back in the right column.
- Team talk: every choice of Tone, Message and "What you want to see" is its own rounded button with a gap to the next. The "N meetings left this week" line is gone; the diary only speaks when a third meeting in a week is tried.
- World, league tables: the whole table always shows (the rows give up padding in a long division rather than scroll). Under it: the last round, the league's top six scorers and its top six for assists; the leader's name in gold. The lists across every league we follow are top six too.
- World, left pane: its title sits on the card's band like every other card's.
- World, league centre: every card has its title on the band. The race has a row for every club (place, crest, name, points as a bar in the colour of what the place is worth, the gap to the top, the last five, points) and the rows share the card's height. Attack and defence is as tall as the race, with larger crests on plates, bolder grid numbers, both axis titles on straight lines, a line on top saying how to read it, and our club named.
- World, league centre, the squads: Age comes before BEST XI (was "Best eleven"), the U23 and best player columns are gone, rows are 8% taller and the club's name has room. "The squads in detail" opens a sheet with every figure: place, points, manager, age, BEST XI, players, 23 or under, squad value, wages, best player, and the league's totals.
- World, league centre, loading: it read one club a look, so twenty clubs took twenty looks at about one a second. The frames between looks now read a club every third frame, and a league read today is kept, so coming back to it costs nothing.
- World, league centre, reading the league: a full-width section under the squads in place of the narrow column. A written paragraph, then eight blocks: how the games have gone, above their weight, below their weight, what a point costs in wages, the lines that matter (the gap at the title and at every zone's edge), the goals, the extremes, and how the squads are built.
- World, transfer news: released players and free agents rated under 60 or older than 36 are not shown. Rows are 8% taller with more room between columns; age and rating have their own sortable columns. The left column has four more cards (best player to move, loan of the window, the old head, busiest buyer). "Ages of players bought". Small letters on the cards are larger.
- World, transfer news: "Transfer round-up" opens a sheet for the whole window: six figures, the thirty biggest deals with what each player is valued at, every club's business (in, out, spent, received, net; sortable), where the money went by position and age, and our own business.

## 0.99.50 (2026-12-11)
The rest of the notes on 0.99.48: the newspaper, the studio, the boardroom, charts on Coaching, Settings and a speed review. Checked with the test harness (two new tests, one extended) and the offline screenshot rig; not yet seen in the game.

- The papers, front page: the newest piece leads, wide, with its picture; beside it "How the press has us", each paper's pieces by how they read (kind, straight, hard) and what they did in the stands and the boardroom. The other pieces are tiles below. The mark on each tile is a word, not an arrowhead, and the standfirst is no longer cut through its last line.
- The papers, a piece open: a broad page in the middle of the screen with one gap between every block. Masthead, a section band in the paper's colour, headline, byline with how it landed; then the story on the left (score box with both crests, the photograph, two columns of the same weight, a line pulled out large) and a side column on the right (the man of the piece, our last five, next up, the table around us, bars for the stands and the boardroom). The weather has a drawn sky.
- Match reports are fuller: how the match went, the marks out of ten (best three and the lowest) and a word from the dressing room. Press pieces add how the room took it and who it reached.
- The studio: each pundit gives his own mark, the banner shows the studio's marks for every show with the average, the ratings card leads with the team's average, and there are two new cards, the phone-in (three questions, yes and no) and talking points drawn from the ratings and the score.
- Finances, the boardroom: the mood is a dial with a word; "What they asked of us" lists the board's objectives with their state; "What we have built" shows the four buildings stage by stage, the ticket price and what is with the board. The directors are one line.
- Staff, Coaching: three charts across the top: what a session is worth for each post, ours against the best on the market, and the coaches' wages split by post.
- Settings: four sections instead of eight (Look; Controls and screens; Money, club and world; Inbox, saving and help), each a full page of cards. Diagnostics opens with a switch.
- Speed: building a frame was measured offline for every page (0.05 to 0.6 ms, nothing slow). The game's log shows the look at the game, once a second, taking 55 ms on average, and nothing offline says which part: every part of a look is now timed and the minute's log line names the six slowest ("timing by part"). Cleaning a field for the window skips numbers and text with nothing to clean (a tenth off a look in the test rig; the output is the same to the byte).

## 0.99.49 (2026-12-11)
First batch from the notes on 0.99.48 in the game. Checked with the test harness (two new tests) and the offline screenshot rig; not yet seen in the game.

- World, league centre: the race shows the top ten (and our club if it is lower); the squads table has squad value and wages a week, and the best player column fits; the attack and defence chart has axis titles, grid lines, labelled averages and named corners; "Best attack" names the club (it took the last word of the name, so "Juventus FC" read "FC"); the list of leagues is short and a "Reading the league" card fills the rest.
- World, transfer news: story cards on the left (the window in figures, biggest move, best value, shock deal, one for the future, best free signing), the deals in the middle with a distinct header, day rows and drawn arrows, and on the right the biggest spenders and sellers, where the money went and the ages bought. Loans were always "0": they carry no day, sorted behind the transfers and were cut by the shared cap of 80. They have their own cap now, and the totals count the whole window.
- World, league tables: the Champions League, Europa League, Conference League and relegation places are coloured (the mark was drawn outside the cell and clipped away); last round, next round and top scorers sit under the table; the map is a world map with a new colour scheme, the home country picked out and its neighbours named.
- World, left pane: one list with a Leagues and Cups switch, logos, a star for followed competitions and group captions. The fold triangles are gone.
- Compare is rebuilt as one engine for two or three of a kind. Squad, Compare takes players; World has a fourth view, Compare, for players, clubs, leagues and managers. Each has cards with "vs" and Swap between them, Change and Remove on every card, Clear all, a place to add a third, a picker (our squad, the shortlist, the league, and a search of the whole world), a radar, bars for every figure, the facts and a reading in plain words. A player our scouts have not watched shows only what anybody can know: no abilities, a rough rating band, and a button to have him watched. Club pages have a Compare button.
- Finances, Budgets and the plan: the wage side of "Transfer and wage budgets" is shown a week when wages are set to weekly (the figures were a year's under a "Weekly wages" label); the budget plan has a ring of where a year's revenue goes with every part named; a new card, "What the wage room buys", fills the space under Financial Fair Play.
- Squad, Dressing room: the room's mood, the spread of moods and form and the assistant's read sit across the top; Tone, Message and "What you want to see" (was "Ask them for") are one full row each; "Say it another way" and "Address the squad" share a centred row. Two squad meetings a week (four before).
- Squad, First team and Under 21s: a strip of charts above the table (numbers, the four lines, ages, and contract years or the three nearest the first team).
- Club: the nine links are one row across the page, in a working order.
- Calendar: a strip of the season's months replaces the two arrow buttons (each month says how many matches it holds), the titles line up with the buttons, weekends are a shade lighter and days behind us a shade darker.
- Rumour desk: a story nobody answered gets the press office's "no comment" after five days, with no effect on anybody; every story fades and leaves the desk twelve days after it was printed.
- Sidebar: a drawn sign for every page, a filled pill for the chosen one, the inbox count in a badge, plus and minus for folding, and the next match at the foot when there is room.
- Settings, Look: two cards side by side with a preview of the player pictures.
- Still to come from the same notes: the newspaper, the studio, the boardroom, charts on Coaching and a speed review.

## 0.99.48 (2026-12-11)
The medical team is hired. Checked with the test harness (one new test) and the offline screenshot rig; not yet seen in the game.

- Staff, Medical: the head physio and the club doctor are posts, hired like the coaches. Nine people are on the market each month (seven before), with at least one physio and one doctor; offers, counters, the signing-on payment and release work as they do for coaches. The fitness coach is shown there too and is still hired on Coaching.
- Head physio: his stars set how often rehab has a setback (a quarter more at one star, a quarter less at five) and how tight his return estimates are. This was a fixed figure for the whole career; the man in the post at the start is the same name with the same rating as before.
- Club doctor (new): his stars set how long a training injury lasts (a quarter longer at one star, a quarter shorter at five) and how often a player comes back ahead of schedule (a fifth rarer at one star, a fifth likelier at five). A career starts with a doctor of the club's level.
- Injury letters are signed by whoever holds the physio's post.
- Released staff leave a one-star caretaker, as with coaches.

## 0.99.47 (2026-12-11)
World, Squad, Staff and Finances, from the notes on the 0.99.46 screens. Checked with the test harness (two new tests) and the offline screenshot rig; not yet seen in the game.

World
- Three views, in this order: League tables, League centre, Transfer news. Y (or F3) moves to the next one.
- League centre (new): one league drawn rather than tabled. A band in the league's colours with the season in five figures; "The race" (every club's points as a bar in the colour of what its place is worth); "Attack and defence" (every crest placed by goals scored and conceded a game, four labelled quarters, ours ringed); "The squads" (best eleven, average age, players aged 23 or under, wage bill and best player for each club, sortable; read two clubs a look, so it fills over a few seconds); "The players" (goals, assists or ratings with faces and bars). Its league list holds the ten big leagues, our country's first four divisions, and every league starred or followed.
- League tables: the table has the whole column. The map, now "Club map", sits at the top of the right column, larger, with a dark sea, solid land and white dots. The league's scorers, assists and ratings moved to the league centre; three scorers and a button stay here.
- Transfer news: full width (no league list beside it). Above the list: the money spent with counts of transfers, loans and free agency moves; the three or four biggest deals as cards with the player's face and both crests; the five biggest spenders as bars (fees paid, with fees taken in as a line under each). Ages read "24 y/o".
- "No club" is "Free agency" everywhere.

Shortlist cards (Transfers and Scouting)
- One line of facts: position, age, overall, playing style. The form line is gone. The Offer and Remove buttons are smaller and sit on the value's line, to the right.
- A shortlisted player we have since signed shows our crest and his real overall.

Cards
- A card whose list is scrolled keeps its title: the band is painted again at the top of the card.
- Player card, Scouting: "Choose who watches him" opens a small pop-up of our scouts, each with his face, his stars and what a scout of his rating brings back.

Finances
- Income, Expenses and the season card share one height. Each line of the key is a single row with its share drawn behind it; lines at nothing are named. The season's figures are one row of four under the chart, and the month chart shows the whole season with the months to come faint.
- The accounts in full: six key figures (income and expenses a week, wages as a share of expenses, the biggest source and cost, the summer forecast) and a month-by-month table with a running total.

Squad
- Compare (new view): two players side by side. A radar of six areas (seven with a goalkeeper), every ability as a pair of bars, the facts with the better figure in bold, how many abilities each leads, where each is better, and a few plain lines on rating, age, value and wages. Pick from our squad or the shortlist, or press Compare on any other club's player card. Potential is not shown.

Staff
- Medical (new view): the head physio, the treatment room (each injured player with the physio's range for his return as a bar) and a risk watch (tiredness, workload against what his age allows, today's risk and what to do). It shows what training and the physio already work out; no rule changed.

## 0.99.46 (2026-12-11)
- World: a map under the league table, "Where they play". Every club is a dot on its ground; the club under the cursor in the table (ours at first) shows its crest on a gold disc, and a dot opens that club's page. Grounds come from Wikidata; a club it does not know goes to the biggest town its name holds, and if none, it is a pale dot near the middle of the country (the map says so). Country outlines from Natural Earth. The data lives in modules\technical_area\geo (about 2 MB) and is built by tools/geo/build_geo.py; the installer copies it.
- Pop-ups: the short note at the bottom is now a solid rounded chip (green when something was done, amber for a warning), up to three at once with the newest at the bottom. Presses that used to change something without a word now confirm it: the shortlist, training focus, positions, styles and workloads, kit numbers, match instructions, assistant duties, deal parts, sponsor terms, replies and budget moves.

## 0.99.45 (2026-12-11)
- Season review keeps every July. The transfers module only knows the latest one, so Technical Area now saves each review (srvhist_<career>.txt) as it appears. With two or more kept, a bar on top picks a season, or "Over the years": every player's rating after each July with its change, and what the years added up to. An older save hides the Julys that have not happened in it yet.

## 0.99.44 (2026-12-11)
Fixes and polish from the first play-through of the 0.99.4x builds. Checked with the test harness (one new test) and the offline screenshot rig.

Fixes
- Continue no longer says the fast-forward module is missing. 0.99.42 believed the module's status file only when it was under two minutes old, but the module does not write it on every frame for long spells; now any status written since this game session began counts.
- Shortlist cards showed the weekly wage as the playing style ("7500") and the form as a release clause ("RC €0K"): the shortlist file keeps an empty last field, which moved the extras along by one.
- Letters saved to the inbox file lost the breaks between their figure tiles ("Drew 1-1 Where"): the save replaced the separator with spaces. Old letters get them back when read.
- Tactics: a player dragged on the plan before the first game day passed snapped back, because the game refuses changes until then. The move is kept, shown on the pitch, and written when the day changes; dragging him again replaces the waiting move instead of queuing a second one.

Transfers
- A club that ended talks can be asked again: two to four times a window (fixed for each player), each time 15% dearer and with less patience. After that it will not discuss him until the next window.
- Shortlist and Done deals: three cards a row in the same style (a tinted band, the player, the money along the foot), with more room between lines. A shortlisted player we have signed shows "Signed: one of ours" and no Make an offer button.
- Done deals: every date carries its year; the totals show €0K, not "None".

Pages
- Search: a clearer magnifier button, and the clear button is a red round cross inside the right end of the box.
- Training focus pop-up: narrower and tighter, with a border round the sheet and each column.
- Letter tables (the match report's run of results): a framed table with a filled header row, only as wide as its columns, and the run now has the date, the result in colour, the venue and the competition.
- Tactics: Fluid formation and Switch presets side by side; the Left / Right / Forward / Back buttons are gone (the mouse drags a player, the right stick moves him).

Crests
- tools/crests/cpk_crests.py writes the game's own emblem for every club that no logo pack in livecpk has (Viking FK and 92 others on the test PC) to modules/technical_area/crests, where Technical Area looks first.

## 0.99.43 (2026-12-10)
- Page titles are plain on every page: Squad and Sponsors lose the coloured band they had in the top tabs layout, so they match the rest.

## 0.99.42 (2026-12-10)
The 1.0 polish, third part: the items left open after 0.99.41 (issues #96 to #99). Checked with the test harness (two new tests for older saves, one for the fast-forward file, one for old cup dates) and the offline screenshot rig.

Older saves
- Loading an older save of a club you have since left is no longer a new job: the history goes back with it and that club's letters stay. A move to a new club keeps the old letters in numbered .old copies, one per move.
- TA's save points now include the manager's record (reputation, jobs).
- An older save with no TA copy: an ultimatum, a dismissal or a resignation dated after the save is taken back, with promises made and talks opened after it. The season's accounts carry no dates and stay.

Pages
- Calendar: a club's old cup dates go once the club changes.
- Inbox: "Match report" on a result letter opens that match's facts (it opened the next match). Each player talk starts with the default tone and message, and shows what the answer will do.
- World: a cup before its draw says so instead of an empty bracket; a competition that cannot be read says so after three seconds; a league or cup with no leaders shows none, not the last one's.
- Tactics: each change is reported in plain words at the foot of the screen, amber when refused (the byte list is in sider.log).
- Wages: "left for wages" a week is the yearly room by the week everywhere, so the week and year views agree.
- Staff: scouts on the market are cards, like the assistants and coaches. Captain: "Not read yet" or "Not in the eleven: pick one", not "Not known".
- No career loaded: the Club, Squad, Training, Staff, Tactics, World and Office pages show a designed empty state.

Transfers and money
- Deal buttons use the inbox colours: green to sign, send or accept, red to walk away or turn down, grey for the card and Remove.
- Deadline day: names in Our talks stop short of the hour label; a talk with no expected hour shows no label.
- Days skipped by a fast-forward still count: the transfer request two weeks after a blocked move, and the 1 July loyalty bonus.
- A counter-offer lapses after a week with nothing said. Talks that ended without a deal leave the file half a year later.
- A sponsor signed during the season pays for what is left of it to 30 June, not a whole year.
- Match income is booked by date: a June match first seen in July goes into the season it was played in.
- Season review: it waits for the last league match of the season (leagues of three or four rounds), and one missed in June is written in July or August while the finished table is still there.
- Continue trusts the fast-forward module only when its status file was written in the last two minutes (it writes every two seconds).

Speed
- The Inbox splits each letter once per update, not several times a frame; the instruction cards share one copy of the squad; dressing room notes are shortened in one pass.
- TA's save point is copied on its own thread.

## 0.99.41 (2026-12-10)
The 1.0 polish, second part (issues #96 to #99), with two faults from the first session with 0.99.40. Checked in the offline screenshot rig (180 screens, three sizes, three scales, both layouts) and by the tests; not yet seen in the game.

From the first session
- Pointer mode ("Left stick moves a pointer"): a real mouse that moves takes over from the red dot at once. The dot stayed live for ten seconds after the stick last moved and overruled the mouse for all of that time, so the mouse seemed dead (longer with a stick that drifts). The dot starts again from where the mouse was.
- On-screen keyboard: it also opens when a search box is entered with A under the dot (in pointer mode A is a mouse click), and the A that opens it is no longer typed as its first letter.

Asking first
- One question pop-up, with the safe answer under the cursor and the action in red, before: accepting an offer for a player, turning an offer down, walking away from talks or from a sponsor, promoting an under-21, releasing a scout, calling a scout back, clearing the scouting reports, setting workloads by age, and copying over a tactics preset or set-up.

The screen
- Top tabs: a search button beside the clock opens a search page (player or club, the whole world). Back or Close shuts it.
- Top tabs: Continue / Play the match has its own place in the row, so the wordmark and the spacing give way before it does.
- Calendar on small screens: the note beside Today ends in "..." (whole on hover), and "MATCHDAY 12" becomes "MD 12" on a narrow cell.
- Training on small screens: session names, tile labels and the coaches' strip shrink to their tile; "Shape drilled" takes its own row when the first is full.

Pages
- One way to show a date ("12 Sep", with the year when it is not this one): the Office's next match, the Calendar's picked day, the save window, contract tooltips. A letterhead carries the letter's date, not today's.
- Search and filters ignore accents ("odegaard", "muller"). Each squad list (ours, the under 21s, another club) has its own filter, a clear button and a "nobody matches" note.
- Calendar: today reads "today", not "already behind us".
- "Looking him up...", "Looking the club up..." and "Looking the league up..." say "not found in this save" after three seconds.
- Career: no scorer shows "-" (it printed " (0)"); a cup-only season is "Cup winners!", not "Champions!"; the podium shows "van Dijk", not "Dijk". Season review: "Most improved" and "Biggest drop" show "-" when nobody moved.
- "Play him next" remembers the player, not his place in the list.
- Wording: the press room says once a week; Matchday between clubs points to the Career page.

Money
- Moving money between budgets: no more than is there, both halves or neither, shown in the chosen currency.
- An offer above the transfer budget or the wage room says so before it is sent; "Pay his clause" is greyed when the budget cannot pay it.
- A rival who wins a bidding war no longer inherits the first club's part-exchange player.
- A player who moved this window, or whose club ended the talks, stays blocked after his deal is removed from the list. Hidden deals that block nothing are pruned.
- Once the deadline clock has shut the window, every screen and command sees it shut for the rest of the day.
- A sale that goes through in July is booked as a sale, not as the board's grant. A coach's pay-off is in the accounts only when it was paid.
- 999.6K reads "1.00M". The release letter uses the chosen currency.

Master League
- Between clubs, commands that act for a club (transfers, budget, training, staff, shirt numbers) are refused.
- A shirt-number swap that fails half-way never leaves two players in one number, and says what happened.
- The season review waits for the board's target instead of printing "target 0".
- No file is written for an unknown career ("inbox_nil.txt").
- The saved team sheet is kept until it is really back; after three refusals the manager is told.

## 0.99.40 (2026-12-10)
The 1.0 polish, first part: one release for the batches planned as 0.99.37 to 0.99.40 (issues #96 to #99). Not yet seen in the game: checked in the offline screenshot rig and by the tests.

The screen
- The window takes 97% of the screen each way (it was 95% by 92.5%). The size of everything follows the smaller of the screen's height against 1080 and its width against 1920, so 16:10, 4:3 and 5:4 screens fit across; it is worked out again when the game's window changes size.
- Top tabs: the sections never run under the clock. On a narrow screen or a large Size the wordmark goes first, then the sections sit closer, then the clock drops the date (it is on the tooltip).
- Continue, "Do this first" and the unsaved pill show in both layouts. "Do this first" goes to the most urgent thing on the list, not always the Inbox.
- Rows that ran off the edge wrap or shorten: the Club page's links, the Office's to-do lines and card titles (ending in "..." with the whole text on hover), the line under each Finances figure. The income and expenses keys go under their rings when a card is narrow. On a short screen the Office's columns keep their height and the page scrolls.
- Every pop-up is centred and never taller or wider than the screen.

Controller and keys
- One press does one thing: LB/RB, X/Y, B and the menu button no longer act on the page behind a pop-up, the tour or a text box. Back keeps its own history per opening and skips pages shut between clubs.
- The hints name the buttons of the controller style chosen in Settings. Five kinds of control that the D-pad could not reach can now be reached.
- An on-screen keyboard for the controller comes up when a search box is entered with the pad (Settings > Controls to turn it off). A real keyboard still types into the box while it is up.

Names in other scripts
- Chinese, Japanese, Korean, Thai and Arabic names are drawn instead of "?". Only the letters in use are taken from the Windows fonts that have them; Arabic is joined and runs right to left.

Inbox
- An answer-by date only on letters that ask for something; doing what a letter asks (signing at the board meeting, opening contract talks, answering the assistant) counts as the answer.
- Archived letters are out of the unread count and off the Office. "Archive read" leaves letters still waiting for an answer and can be undone. A letter waiting for an answer is never folded under a newer one. The weekly brief no longer removes flagged letters when the inbox is full.
- Each short reply says what it does before it is sent.

Money and transfers
- Part exchange when buying: the club's counter is for the money that goes with our player (15M plus a man they valued at 10M against a 30M ask came back as 27.75M plus the man).
- Small sums are exact: what is too small to move the budget is carried in the accounts and goes with a later payment (a 50K payment arrived as 100K, a fee under 50K cost nothing).
- Signing-on fees and appearance, goal, assist and loyalty bonuses leave the transfer budget when they fall due. They were only written into the accounts.
- Every open deal is looked at again each day: talks close when the player is no longer ours or has left the club we were talking to, a part-exchange man who has gone drops out, an offer left a week without an answer is withdrawn, and a move stuck at "agreed" for two weeks is closed.

Master League
- One error costs one part: each part of the daily update and of the look at the game runs on its own, is logged once ("lua ERROR (contained)") and named in a note, and the rest carries on. Before, everything stopped until the game was restarted. Needs coroutines in the game's Lua; without them it runs as before.
- The same save loaded again on the same game day, at the first look of a session: if Technical Area's files changed after the game last saved, they go back to the copy made at that save. Save points are named by the game's day even while the app is closed.
- Every file is put together in memory and written in one go.
- Saving page: the saves are looked for in the Documents folder as Windows knows it (moved to OneDrive or another drive), and the page names the folder it looked in (#5).

Tools
- tools/shots: the app's own drawing code built for Linux and drawn to PNG at any screen size, layout and Size, from a state file.

## 0.99.36 (2026-12-08)
- The "Continue" button did not show (I do not see Continue). It was drawn after the "Do this first" pill and hid itself when the room left of the clock was too small, which with unread letters it always was. Continue is now drawn first, and "Do this first" appears only where it still fits (the Inbox tab carries the unread count either way).

## 0.99.35 (2026-12-08)
- One "Continue" button in the top bar (a better way of advancing through days). It moves the calendar to the first thing that needs the manager: the next match, an answer due from a club or an agent, a letter with an answer-by date, or deadline day. Its tooltip names the day and the reason. On a match day it reads "Play the match" and goes to it. On deadline day with talks still open it warns first and leaves the day only on a second press. The date menu and the calendar keep their own jumps.

## 0.99.34 (2026-12-08)
Deadline day.
- The window's last day runs on a clock of its own, 9 AM to 11:59 PM. The Transfers page opens with a Deadline Day panel: the clock and "Wait an hour", our open talks with the hour each answer is expected, and the day's moves at other clubs as they land.
- Talks hurry as the window runs out: in the last three days an answer comes the next day; on the last day it comes in hours, as many as it would have taken days. A slow club asked late does not answer in time, and the page says so ("May not answer in time").
- What is not agreed by 11:59 PM is over, each with an "Out of time" letter; so is everything still open if the game's day ends before the clock. An agreement needs about an hour of paperwork: struck after 11 PM it may not be registered ("Too late").
- Through the day: late bids for our players, a rival bidding for our target (their price goes up, once a deal), sellers holding out for more at 6 PM and 10 PM. A "Deadline day" letter in the morning and "The window is shut" at the end, with who came in, who left, the net spend and what the papers make of it.
- The clock is Technical Area's own: it does not move the game's hour.
- Tactics: the button to the game's screen reads "ML's Game Plan".

## 0.99.33 (2026-12-08)
Batch 13 of the 1.0 test (Roma save): the fixes. The deadline day and calendar ideas are a proposal, not built.
- "To next match" on a day with no match of ours no longer presses the game's match button (it opened a match of two empty teams, GK v GK): it runs the calendar to the match day, as the Matchday page does.
- Press: one press conference a week at most, four questions at most. The papers follow the conferences, so they come weekly too.
- Team of the week: a place nobody fits (no left back with three matches yet) goes to the best man left from the same line.
- Transfer news: "Collapse all" and "Expand all" put the table back in date order first (the days only fold in date order) and no longer run off the panel. Club names for real deals are looked up before those for releases, and a name not found is asked for again.
- Tactics: no heading over each style switch (the name is on the tooltip). New "The game's Game Plan" button opens the game's own screen.

## 0.99.32 (2026-12-08)
- Transfer news: a move with no buyer is shown as "Released" with no club as the destination, and a man signed with no club as "Free agent signing" (both read "?" and "Free" before). They have their own "Free agents" filter and stay out of "Transfers". The list keeps the newest 80 deals and the newest 60 of these, so a deadline day of releases no longer pushes the deals off the page.

## 0.99.31 (2026-12-08)
Batch 12 of the 1.0 test (Roma save).
- Offers for our players: the offer page opens with four tiles (their offer, his value, the offer against his value, what comes off the wage bill). New "Player in the deal": ask for one of their players as part of the price, with money on top or as a straight swap (our price at nothing). They put their own value on him and will not include a first-team man; he joins on the wage and contract he had with them once our player has gone, and a letter says so.
- Done deals: three cards to a row, smaller, with a tinted band for the kind of deal and its date, the player under it and the money along the foot.
- The papers: tiles of one size in a grid of three or four, the date on the masthead band. The newspaper has a lead photograph, tighter type, and "Next up" and "The table" boxes under the story.
- Inbox: the answer area is as tall as what stands on it, on every kind of letter (a talk's reply row no longer leaves a gap under the letter).
- Top bar: the amber pill reads "Unsaved: N game days", never runs under the clock, and says what is true: the game saves after a match and when you leave Master League, not on skipped days.
- Staff: candidate cards have air between the stars and the row under them. Match instruction cards read "27 y/o | 82 Ovr" and "0 / 5 played".

## 0.99.30 (2026-12-08)
- Crash fixed (8 December, Staff page): the match instruction cards kept a pointer into the squad list while the list was still growing, so the pointer could be left on freed memory. The row is now looked up once the list is whole.
- Inbox: the answer bar is slimmer and the buttons sit centred between the line and the foot of the letter. An old height limit on the letter was still applied on top of the bar and left an empty strip under the buttons.
- Player card: the words under the three fitness gauges are shorter ("steady", "up and down", "lasts the match"), and a word that is still too long is drawn smaller, never cut.

## 0.99.29 (2026-12-08)
- Inbox: the Flag and Archive buttons carry their own icons, built into the app and tinted by the theme. The flag is red on a flagged letter; an archived letter shows a folder, and a click brings it back to the inbox.

## 0.99.28 (2026-12-08)
Batch 11 of the 1.0 test (Roma save), the three features.
- Scouting one player: another club's player has a Scouting tab on his card. Send a scout to watch him for a week (it costs the same as a short trip); his dossier arrives in the Inbox and stays on the card. What it holds depends on the scout's stars: his potential as a range and the scout's call (every scout), the abilities that matter in his position beside our best man's (two stars), what a deal would cost in fee, wage and contract (three), a chart of his next five seasons and what he is like (four), where he fits in our side (five). A better eye for potential gives a narrower range, a better judge a tighter fee. A scout watching a player is away, like one on a trip.
- Kit numbers: "Change number" on your own player's card opens every number from 1 to 99 on one sheet, with the name of whoever wears it. A free number is taken with one click, a worn one is swapped with its owner; a gold dot marks the numbers his position traditionally wears. The game's own squad list shows the change.
- League tables: the coloured edge that says what a place is worth runs the whole height of the row, the key to the colours sits on the competition's band at the top right when there is room, and our own row is gold in every competition.

## 0.99.27 (2026-12-08)
Batch 11 of the 1.0 test (Roma save), the fixes.
- Controller and keyboard no longer reach the game behind the app. MEGAHighlights' free camera puts its own filter on the game's controller and keyboard just before Technical Area does; Technical Area saw a hook it did not know and stood aside. It now sits in front of whatever is there.
- Inbox: the answer buttons sit on a bar of one height at the foot of every letter, centred in it, with the letter scrolling above; slimmer buttons in fuller colours.
- Every "i" note sits beside the title of the card it belongs to.
- Staff: match instruction text keeps clear of the Remove button; assistant managers and coaches on the market share one card (face, name, stars, what he expects, and the action row inside the card).
- Shortlist: "Club | 29 y/o | value" on one line, no wage, and the two buttons inside the card (a click on the card opens his card).
- Training: the focus menu is one sheet with Attributes, New position and Playing style side by side, the same for every player. Workload is a level from 1 to 7 that you set with a click on the bars (4 is the normal week; the bed rests him); the column sorts. Old Light, Normal, Extra and Rested settings become levels 2, 4, 5 and rested.
- Player card: a place in the order is judged against the places our line-up has in that position (the second of two centre backs is a starter); "Would start for us" for another club's player. Fitness and consistency is a card of three gauges under the verdict. The growth chart's change label no longer sits on the year. "Release him" is a red button at the end of the "His future here" row. Ability names in capitals (Weak Foot Usage, Weak Foot Accuracy, Form Stability), and the eight form pips fit on one line.
- Release popup: the wording follows the transfer module's rule (v117 finds a club for a player who would start there).

## 0.99.26 (2026-12-07)
- Training: a playing style to learn (like learning a position). The focus list has a fourth group, "Playing style", with the styles that belong to the player's position. He works on it beside his focus, slower than a position (with a three-star technical coach about 60 training days at 21, 100 at 26, 140 at 30), and at the end the transfer module (v116, set_playing_style) writes the new style to the game and a letter says so.

## 0.99.25 (2026-12-07)
- Training letters: one letter a month, "The month on the training ground", in place of the weekly notes and the separate progress letters. It names the men carrying more than their age allows, the tired, the fresh young men with room for more, the sharp, form that moved, the steps earned and what training injuries cost. A training injury and a newly learned position are still told the day they happen.
- Training page: "Set workloads by age" gives every man the most work his age lets him carry. It weighs the matches he plays and the week's sessions against his mark on the seven-point scale: light if normal work would take him over it, extra only for a fresh man with two points to spare. Injured men and men you are resting are left as they are.

## 0.99.24 (2026-12-07)
Batch 10 of the 1.0 test (Roma save).
- Transfer news: moves dated after today are hidden (they came from a timeline the save was taken back from); a move between two clubs of the same name says the country ("Liverpool (Uruguay)"); fees of 70M+ are gold, 25M+ blue, the rest plain.
- Finances: player sales can no longer be more than the sales that really happened (deals you made, or a rise in the budget with a fall in the wage bill). Anything above that moves to cash injections.
- Inbox: the reply menu is readable (paper and dark text), the buttons stay in a row after a reply, new flag and archive icons, and letters now use italics for speech, green for good news, red for bad and a yellow marker for dates and targets.
- Staff: match instructions are cards with the player's picture, position, age and progress; a coach's "expects" range sits level with his name, so the cards are shorter.
- Shortlist: position after the name, "???" for what we do not know, more room above the buttons, a pastel green "Make an offer" and a pastel red "Remove".
- Training: rows centred, the focus list opens by group (No focus, Attributes, Positions), the progress bar runs white to green to neon green, and workload is a seven-point scale with a colour for each point. A player can carry less as he ages (7 up to 24, 6 to 27, 5 to 29, 4 to 31, 3 to 33, then 2; a keeper one more): above his mark he tires faster and is hurt more easily, and the assistant eases him off.
- Player card: strengths, weaknesses and fitness moved to the right column under the skills; ten key abilities for each position; the profile and development texts say something about the player; the first verdict on another club's player weighs his rating against our men in his position, the other positions he covers, his age against the best years for that position and his stamina for that position.
- Scout reports: each player is written up in context: best and worst abilities for his position, where he would stand with us, his stage of career, value and contract, and a verdict, in varied wording.
- Abilities tab: a "Feet and body" panel, and for outfield players a rating for every position he can play.
- Every page, card and tab that could be blank now has a default view saying what will appear there and when.

## 0.99.23 (2026-12-06)
Two ideas taken from CalcioM 1.3.
- Vice-captain: pick one under the captain on the Tactics page. When your captain is not in the eleven, the vice-captain wears the armband; when the captain is back, he gets it back (kept in cap_<career>.txt).
- Cup brackets: your club's way through the rounds is drawn in gold, the ties you played and the lines between them.

## 0.99.22 (2026-12-06)
More on the World page (all of it).
- League tables: a green or red arrow by each place, for the places gained or lost since the last round (kept in moves_<career>.txt).
- Top scorers and top assists across our league and the top division of every country we follow.
- Managers in and out: sackings and new appointments at the clubs of those leagues, newest first (managers_<career>.txt).
- Transfer news: a fee filter (any, 10M+, 50M+) beside the kind and league filters.

## 0.99.21 (2026-12-06)
- Letters no longer shake: a letter just the height of its room got a scrollbar, lost the width to it, wrapped onto one more line, lost the scrollbar again, and so on every frame. The text is now laid out at the width it has with a scrollbar, shown or not.
- The assistant's pick is for the next match only: the day after it your own team sheet comes back by itself (kept in tacundo_<career>.txt, so it holds across a restart).

## 0.99.20 (2026-12-06)
Batch 8 of the 1.0 test (Roma save).
- Finances: money from the boot room showed as player sales (€183.9M), and sponsor payments did too. Every change Technical Area makes to the transfer budget is now booked where it is made; boot room money, and any jump in the budget Technical Area did not see happen, is a cash injection: shown under income, not counted as income or profit.
- Letters: targets ("6th or higher"), "no bonus", changes ("short → long", "7 → 5") and the firm a finance letter is about are highlighted; money and clubs are bold.
- Tactics: preset numbers in bold red; a wider pitch; "Assistant's pick" sets the eleven and the bench the way he would (the man for the place, then overall and form, the injured left out), and "Undo" puts your own team back.
- A timing line in the log once a minute (how long Technical Area's look at the game takes), to find any slow part.

## 0.99.19 (2026-12-06)
- Press rumours keep their background facts after a restart (the save line wrote one field too few).
- When Technical Area goes back to an older save point, a letter says so (the notice before was a brief toast, often gone before the app was open).
- A missed answer-by date: your assistant sends the neutral reply for you, in one letter a day. Missing a board letter costs a little of the board's trust, a contract letter a little of that player's mood.
- Sponsor deals signed before 0.99.15 get a target place from the firm (no bonus with it, as none was agreed).

## 0.99.18 (2026-12-06)
- Loading an older save in the same session now takes all of Technical Area's records back to it (until now that needed a restart): the save point is put back and every record in memory is read again.
- "Not saved for N game days" in the top bar on every page when the game has stopped writing the career's save (it was only on the Saving page).

## 0.99.17 (2026-12-06)
- Match preview: four paragraphs in the assistant's voice. The man to watch is judged on what matters in his position (a centre back on defending, pace, the air and the ball at his feet, never his finishing), with his two best qualities, his weak point only when there is a real one, and what it means for us. How they play and what we would change are one paragraph.
- Match report: the competition, the day and the verdict in one paragraph under the figures; the next match says how long we have to recover.
- Real arrows (→) instead of "->" in the preview and on the player card.

## 0.99.16 (2026-12-06)
Batch 7 of the 1.0 test (Roma save).
- Letters: figures as tiles work at last (the push turned their "||" into spaces, so the medical letter showed "%% Out for;;..." and lost "My range"); the list's preview shows only words, never markup.
- Letters read as paragraphs: a sub-heading over a paragraph becomes its bold opening words ("**The next match.** Today, away at...").
- Signatures: smaller, in ink, then one line "Name | Role, Club" with a tiny crest; only personal letters are signed (not news, reports, results or notices).
- Flag and Archive are round icon buttons at the top right; the answers' buttons wrap to a new line instead of running off the letter. "TO DO" sits on a highlighted strip.
- The date on a letter carries the year ("16th August, 2026"); attachment labels sit in the middle of their squares.
- Deal center: the contract sheet has its own width (its values were drawn over the "So far" column).
- Staff: coaches on the market as cards.
- Sponsors: three packages from each sponsor (Guaranteed, Balanced, Performance), with the terms to adjust in a fold under them; deal cards show the target as badges and the bonuses as chips.

## 0.99.15 (2026-12-06)
Sponsor revamp (#42, #50, #60).
- Bonuses: every deal has four, each a share of the yearly fee: a trophy, the sponsor's target met, a top-four finish, and each league win. They are paid each July with a season report letter. (The old trophy bonus was saved but never paid.)
- Targets: each sponsor names the place it expects, from where our best eleven ranks in the league (big names ask a place more).
- Sponsor reputation (0 to 100, starts at 50): targets met raise it, missed ones lower it, a trophy adds 4. It sets how many offers come (1 to 3 per deal), their size, the sponsors' patience, and whether the big names (a quarter of the companies, 60+) talk to us.
- Fees: also follow our league position and reputation, and are about 30% higher.
- Sponsors page: reputation in the header; deal cards show the target against where we stand and every bonus; offer cards add the target, patience, a slider per bonus and a "how it will land" line.

## 0.99.14 (2026-12-06)
- Inbox: the digest is weekly now: small news and club stories in one letter a week ("The week's news"), each item under its date.
- Transfers: "To spend" and "Weekly wage room" values sit on their labels' line.
- Shortlist cards: the value and wage line sits beside the photo, not over it.

## 0.99.13 (2026-12-06)
Inbox features.
- Signatures: letters are signed by hand, in ink (Segoe Script), with the writer's typed name, role, club and ground under it. Each sender has one name for the whole career.
- Threads: letters about one player, or one sponsor, show once in the list (the newest) with how many there are; the letter lists the rest of the conversation.
- Flag and Archive: Flag keeps a letter (and the inbox never drops it); Archive moves it to the new Archive section. "Clear read messages" is now "Archive read": nothing is deleted. A Flagged section lists the flagged ones.
- Search: a box over the inbox, matching sender, subject and text.
- Attachments: player card, contract and match report as file cards under the letter.
- Replies: three short answers on board, contract and agent letters; board answers move the board's view by a point, answers about one of our players his mood by two.
- Answer by: letters that need an answer carry a date (contracts 14 days, agents 5, the board 7, players 3); a reminder the day before; "Overdue" after. Nothing else happens when one passes.
- Morning digest: the day's small news and club stories in one letter (Settings can turn it off).

## 0.99.12 (2026-12-06)
- Inbox: the section headings show again on the paper (they were drawn in the theme's pale accent, invisible on white, which made letters look empty); the paper is a warmer, softer colour; the section chips are readable on it.
- Inbox: every letter ends with a signature: the club's crest, who wrote it, the club and its ground.
- Settings, Inbox and events: Letters "On paper" or "Theme colours".

## 0.99.11 (2026-12-06)
Batch 5 of the 1.0 test (Roma save).
- Fixed a crash: confirming a release clause payment crashed the game (the confirm box's text asked for three words and was given two).
- Inbox: each message is a sheet of light paper with dark ink, From and To with addresses, and a sign-off. The list reads like a mail app: sender and date, the subject, then the first words of the letter.
- Inbox buttons: all on one row at the foot of the message ("What we signed" with the rest), in pastel colours that always mean the same: green does what the letter asks, red refuses, blue opens a page, yellow leaves it for later, grey looks at something.
- Tactics: "Copy..." is now "Copy to...".
- Transfers: a player who has moved in this window (to us, from us, or between CPU clubs) cannot move again until the next one. No talks open for him, no bids come in for him, and we cannot list him.

## 0.99.10 (2026-12-06)
Batch 4 of the 1.0 test (Roma save), with the inbox and tactics revamps.
- Inbox: each message reads like an email: the sender's picture, From and To, the date, the subject large, its category and a red "Needs your answer" chip. The answer buttons sit together at the bottom right. Letters carry figures as tiles, bars, highlighted dates and amounts, and a boxed line saying what to do (injuries, running-down contracts, the window, match reports, board papers, players asking for a word).
- Tactics: each preset button shows its shape (4-2-3-1); a Copy menu puts this phase's positions onto any other phase or preset, or the whole preset (phases, styles, sliders, instructions) onto another. The XI and SUB bars move to their own line when the top line is full (74.8 no longer wraps a digit a line).
- World: the search finds leagues, clubs and players again in the World page.
- Sponsor offer: the length is a row of 1 to 5 year buttons, and the buttons sit level.
- Shortlist: Make an offer in blue, Remove in red, His card, and each card shows value, wage, style, form and release clause.
- Staff: the "available this month" list is smaller when every post is filled; the coaches' card has no blank gap.
- Boardroom: the cards are tall enough for their text.
- The office sign is in the league's language.
- The paper: smaller, newsprint coloured and textured, priced in your currency, with an "Elsewhere in today's edition" box of non-football news and the weather.
- The diagnostics moved to Settings, Help.

## 0.99.9 (2026-12-05)
Batch 3 of the 1.0 test (Roma save).
- Friendlies: pre-season games no longer count in the form, the club's records, the head to heads, the board's or the press's judgement. The paper still covers them, as friendlies ("It counts for nothing"), the studio skips them, the preview says so, and a tour game no longer brings "knockout tie" cameras.
- Sponsors: the offer cards are as tall as their content again (0.99.8 squashed them).
- The paper: names readable on the page (ink blue); the story in full-width columns with a photograph of the player it names; a rule and folio line at the foot; the match found up to three days back.
- World: the top seven leagues are starred again, once, by name (old stars pointed at the wrong leagues); an x in the search box clears it.
- Walk-through: the title sits beside the step number, "5 / 11" on the right, the progress bar below.
- Hover texts wrap in a small box everywhere; the reputation one is short.
- The office sign: one of ten slogans, kept for as long as we are at the club.
- Partners: small logos on every page at the bottom right (beside the "i"); on the Club page in the top card, with the full Partners card at the foot of the page.
- Empty pages: Season review counts down to 1 July with what moves a rating; Talks, Done deals, transfer news, scout reports and the trophy cabinet each get their own sketch.

## 0.99.8 (2026-12-05)
The rest of the 1.0 test polish.
- Shortlist: the names we follow are cards (face, position, club crest or Free agent, age, rating, Make an offer, Remove) on Staff > Scouting and on a new Transfers > Shortlist tab. Free agents keep their "???".
- Sponsors: each partner has a home city, a founding year, a line about itself and what it expects of us; signed cards show a year's money, what is still to come, the trophy bonus and a pip for each year of the deal.
- Letters: the window letters carry tables (the money, the squad by area, contracts ending, who came and went); the contract letter lays out the player as a table; the match report ends with the last five results.
- Empty pages: Talks, World transfer news, Career history and the assistant's instructions show the same designed empty state as the others.

## 0.99.7 (2026-12-05)
Fixes and polish from the first days of the 1.0 test (Roma save).
- Bugs: shortlisted free agents keep their "???" rating; the academy report says "already better than our weakest" instead of "within touching distance" when he is above him; the walk-through shows once in every new career (Settings can still replay it); the board meeting window stays centred; a deal under Talks opens from any Transfers view; only LT/RT switch sub-tabs (the right stick scrolls and moves sliders); the scout's wage no longer wraps a letter a line.
- Advance: each card shows the day the run really ends ("Stops 5 Aug" when a match comes first), and on a match day the cards wait with "We play today".
- Transfers: the window reads SUMMER 2026/27 or WINTER 2026/27, with the money on the same line; the release clause is one of the Clauses (a chip, set or removed like the others); an RC chip on the contracts list for players with a release clause, the amount in the tooltip.
- Letters: dates read "5th August"; tables inside letters; transfer news opens with a headline and a table of the day's moves with links to players and clubs; a new welcome letter from the chairman, "Welcome to the office"; injury letters in paragraphs with the physio's signed estimate; a letter's button opens the exact part of the page (sponsors, boardroom, scouting); "for the gate" reworded.
- Club and Finances: the Partners card shows the four slots, taken or open, with name, money and years; an open sponsor slot reads "The market pays about".
- World: the folding LEAGUES and CUP COMPETITIONS headers match the other cards' title bands.
- Empty pages: Past seasons, Done deals and scout reports show an emblem, what will appear and when, and a sketch of the rows to come.
- Removed the 0.99.6 "ratings check" log line.

## 0.97.0 (2026-12-03)
- Faces: minifaces the game keeps inside its own archives (Data\dt14_all.cpk, dt15_x64.cpk, download\*.cpk) are read when no loose file exists (Sørloth, Joelinton, Wissa had none). The table of contents is read once; packed files are unpacked.
- Inbox: groups Today, The last three days, The last week, Older, each folding away (Older starts folded), with the count; each message shows its date. The assistant's week in brief: training notes, the fitness coach's week, players fit again and the after-match instructions in one letter a game week, a section each, newest first. A new match preview replaces the older ones.
- All-star: the board's letter "The World XI All-Star Tour": their eleven on a pitch with faces, a gold card with the tour's star crest and their manager (the latest manager of the month who is not us); filed under To action. The calendar shows the match against World Selection as a gold tile with a star, and now runs through the summer.
- Awards: one page. Four cards on top with faces: the three leaders of the Ballon d'Or race and our best man; then team of the week, manager of the month and the season's Ballon d'Or; team of the season and team of the year; the race and our squad ranking.
- The papers: a piece opens as a newspaper page: the paper's masthead in serif between rules with the date, issue and price, a kicker, the headline, the standfirst, the byline, a score box with "The timeline and the stats" (the match facts window) for a match report, and the story in two columns.
- Delegation: Settings, The club and the world: "The assistant renews contracts". He opens talks with players who have a year or less left and matter (the best twenty, or 23 and under), two a week, offers what the agent asks, accepts up to 15% more, signs, and writes to us; listed men, men who signed in the last year and men too unhappy to talk are left to the manager.
- Transfers: a "Done deals" view: spent, received, net, in, out and the wages added; a card for each completed deal with his face, position, age, rating, the other club's crest, the fee, the wage and years, and the date.
- Leader tables: G/A (goals/assists) in one column.

## 0.96.0 (2026-12-03)
- Career, History and trophies: the career at a glance as eight tiles on top (season, matches, won-drawn-lost, win rate, goals, trophies, best league finish, reputation); the trophy cabinet; the league position by season beside a new Head to head card: every manager we have faced (as of 0.96 each match notes the other manager; older matches go to the club's manager of today), played, W-D-L, goals, a won/drawn/lost bar and the last score, derbies in red; then season by season, then every club record.
- Awards in three parts: The Ballon d'Or race (with our squad ranking), Week and month (team of the week, manager of the month), The season's awards (Ballon d'Or podium, team of the season, team of the year).
- Moods (new numbers): the daily target starts at 62 (was 58); competition for places counts only within 2 of the last starter (was 4) and costs at most 10; game time counts after 8 matches (was 5), -15 / -7 (was -20 / -10); an unhappy leader drags the room only below 25 (was 35).
- Leader tables: G and A (was Goals, Assists).

## 0.95.0 (2026-12-03)
- Inbox: a "Needs our answer" block at the top of All; the rest grouped by day under a band (Today, Yesterday, the weekday, then the date); each message on two lines (the subject, then its section in colour and the sender) with the section's bar down the left and a dot while unread.
- Release: while the transfer module is still building its lists, the window waits and asks again on its own (it said "try again in a few seconds"). The cost in the wording agreed with Transfers v109 and Budget v6.16: "His remaining wages, X a year, will come off the wage budget until <date>", the total, and that the wage budget gets it back the day after his old contract ends.
- Finances, Players and wages: "Wages still being paid", released players whose wages still come off the wage budget (`release_charges()`), and the budget module's note on how the wage cap is set (`rules().wage.note`).
- Best in the league, top scorers, assists and performers: the value column is titled (Avg rating, Goals, Assists) instead of "#".
- The squad web and the dressing-room ladder: the explanation text under them is gone (point at a face for the details).

## 0.94.0 (2026-12-03)
- Release a player (transfers v107 `release_player`): "Release him" on our player's card. A dry run first; the window shows what it costs (his yearly wage off the wage budget until his contract would have ended, and the total), where he goes (the club that fits him, or free agency), or why it cannot be done; then Release him or Keep him. A letter records it.
- Finances: "The accounts in full", one window with the month, the season and the last calendar year side by side for every line of income and spending, what goes into each line, its share of the season as a bar, the totals, and the three results on top.

## 0.93.0 (2026-12-03)
- Walk-through: kept in front of the app on every page (on the Inbox the page took the front and the card vanished); a new look: the step's number in a circle, a progress strip, the text, a "Try it" box, Back and Next on the right with Next focused, Skip as a small link.
- Tactics: a change the game is not ready for (just after loading a career) is kept and sent on the first day; no need to advance a day first.
- Ballon d'Or race: the scrolled rows, arrows and bars are clipped to the table (they ran over the card's title).
- Finances: Sponsors as a fifth part of the page. The season card: the projected profit or loss large on its own line, income and expenses by the summer, what is still to come, each week from here, days to the end of June (the profit was squeezed into a one-letter column).
- Club page: one row of club records; every record on Career, History and trophies.
- After a promotion, his old under-21 card is the celebration card itself (picture, confetti, what happens now) instead of an empty record; the last promotion is kept past a restart.
- World: a new user's stars go to the top seven leagues (England, Spain, Italy, Germany, France, the Netherlands, Portugal).

## 0.92.0 (2026-12-02)
- Settings in sections: a list on the left (Look, Controls, Money and units, The club and the world, The game's screens, Inbox and events, Pre-season and all-stars, Saving and help), each with a line about it, and the chosen section's cards on the right. Nothing removed; only grouped.
- The walk-through: the first time the app opens, eleven cards, one per page, each taking you to its page with what it is for and one thing to try. Back, Next, Skip. Settings > Saving and help shows it again.
- Saving and help: a line on TA's own save points, the version, feedback.

## 0.91.0 (2026-12-02)
- Advanced instructions can be set from TA again, for the tactics chat's False 9 test (transfers v104 writes the club's own Game Plan slot; it refuses before the first Master League day after a load).
- TA's own save points: when the game saves, TA copies its files for that career to technical_area\snaps\<career>\<game date>. Load an older save and, the first time the career is seen in that session, TA puts back the copy that matches it (the newer files are kept aside). An older save loaded later in the same session gets a note to restart.
- Ballon d'Or race: ten rows in sight, the rest of the thirty a scroll away; the note explains the league weights.
- Manager of the month: points in the month, goal difference (0.15 a goal) and up to 2 for a side in the lower half of the table; the letter lists a shortlist of three.
- Player card: "Value to wage" is now "Value for money", in years of wages, on a red to green scale with a one-line verdict.
- After a promotion: a card on the Under 21s page with his picture, position, rating, nation and age, and buttons to his card and the first team. His old under-21 card points to the new one.
- Finances: income and expenses listed largest first with a bar each; the lines at nothing folded into one.
- All-star letter keyed on the offer's date (a second trophy in a later season gets its own letter).

## 0.90.0 (2026-12-02)
- All-star match (friendlies module v0.5): Settings, under Pre-season, "After a trophy, an all-star match" and whether the all-stars are picked by overall or by match ratings. The week a trophy is seen, TA asks the module for an invitation; the offer becomes one letter with their eleven and bench, answered from the letter (Accept the match / Decline), and the board's reply follows.
- Under 21s: a promoted player leaves the list as soon as the regen module has made him, not when the signing is confirmed. A restart in between lost the wait and let the same player be promoted twice (Luca Sartori, 2 Dec). If the registration fails, a letter says he is a free agent in the game's database.
- Pre-season letter: the tour's name from the module (`comp_name`, friendlies v0.5.1).

## 0.89.1 (2026-12-02)
- Ballon d'Or race: points weighted by the league (the big five whole, the next European leagues and the best of the Americas 0.82, others 0.7, second divisions 0.62) and lifted up to 6% for a side in its league's top five. It was led by Lechia Gdansk, Blau-Weiss Linz and Carlisle United.

## 0.89.0 (2026-12-02)
- Finances: the season's accounts are rebuilt once from 1 July, at the fitted scale: every day's television share, commercial income, wages, staff and running costs, and every match's gate, fees, prize money and win bonus. A career first seen mid-season had income from the matches but costs from one day, and Hull's November was booked before the income was fitted (41.8M against 2.5M). Sales, fees, grants and scouting stay as they happened.
- Finances: a long sim is paid for in full (up to a year, each month in its own month; it stopped at 60 days) and every match is booked in its own month.
- Advanced instructions: setting them from TA is off again. After TA wrote them the game's Game Plan showed every slot Off: the place written is not the one the screen reads. Back once the tactics chat finds it.
- Pre-season letter: the tour's name from the invitation ("Pre-season friendly Cup"), not its number; no second list of opponents; what the games are for.
- Pecking order: the line between two players reads by their bond: mates with, close to, looks up to, learns from, sits with, wary of, has no time for, clashes with, takes his lead from, and so on.
- Text in cards wraps at the card's edge instead of running out of sight.
- Inbox: the letter takes two thirds of the width.
- Reputation: a run of five wins (or defeats) moves it once a week, eight or more by a whole point; each trophy once (3, Europa League 4, Champions League 6).
- A big name buys time: the ultimatum comes after 14 bad days at reputation 75, 20 at 85 and 25 at 90 (10 below).

## 0.88.0 (2026-12-02)
- Friendlies module (v0.4): Settings has "Join a summer pre-season tour" (the module keeps the setting), shown only when the module runs. When the module enters the club for a tour, its invitation arrives once in the inbox from the board, with the opponents.

## 0.87.0 (2026-12-02)
- Tactics, advanced instructions: a slot can be set from Technical Area (pick the pill, then the instruction). Slots 1 and 2 take the attacking ones (Hug the touchline, False 9, False full-backs, Attacking full-backs, Wing rotation, Tiki-taka, Centring targets), slots 3 and 4 the defending ones (Swarm the box, Deep defensive line, Gegenpress), or none; never the same one twice in a preset. Written through the transfer module's set_tactics (v75+), as the tactics chat mapped it. The ones that name a player stay in the game's Game Plan. Not yet proven in the game: that the Game Plan screen shows it, that it survives a save and reload, and that matches use it.

## 0.86.2 (2026-12-02)
- The app froze after a promotion from the under 21s. A finished promotion called a function that is local to the under-21s block, so every state push stopped at that line: nothing after it reached the screen again (player cards stayed on "Looking him up...", the squad list never showed the new man, the daily round of letters, press, accounts and awards stopped) until the game was restarted.
- Sim to date never opened the app again or pressed on by itself since 0.63: its watcher was local to the fast-forward block and read as nil from the frame code.
- Six more reads of locals out of their scope, all nil until now: the record signing on the Career page, the board's break-even objective, the club's name in "Our next home match", saving an ML Home setting from Settings, the head physio's line, `ctx.technical_area.alloc()` for other modules, and the boot room's budget skip.
- `next()` is gone (Sider gives modules none): the crowded-position letter and appearance bonuses used it.
- A new test reads the module's bytecode and fails on any global that is read but never set.
- With the game's minifaces chosen, a player without one gets a silhouette everywhere: the tactics pitch, the bench, squad portraits, the awards pitches (it was his number or the club crest).
- Player card header: the name sat lower than the club and the "3 / 22" line. Promotion note wraps.
- Tactics, set pieces and the armband: the four labels on one line.
- Hover cards and the press room's hovers are slimmer.

## 0.86.1 (2026-12-02)
- Seen in the game (2 Dec): the Dock panel draws, the controller cursor works, the game ignores the pad while the panel has it and takes it back after B.
- Dock: the next match puts "today" or "in 3 days" on the date's line (the matchday line was cut at the bottom); the fourth part shows the board and supporters only (the number tiles pushed it past the bottom).
- Settings, Home theme: "Game colours change after a restart."

## 0.86.0 (2026-12-01)
- The home panel can be used. The right stick pressed in puts a cursor in the panel (the game gets an idle controller meanwhile): stick or d-pad moves between the header, the next match, the league table and each to-do line; A opens that item in the app; B gives the controller back to the game; the right stick again opens the Office.
- A mouse click on any of those items opens it too.

## 0.85.0 (2026-12-01)
- Home panel: Dock (next match, to do, the table around us, the numbers and the board) and Lobby (to do and the club on the left, the whole league table in the middle, next match, results and fixtures on the right) join Column and the card (ML Home 0.5.0).
- A mini league table for the home panel (place, crest, club, played, goal difference, points, our row lit, the zone bar): in Column (nine rows around us), Dock and Lobby, where the game's own standings are hidden.
- Column: next match, the table, then to do.

## 0.84.3 (2026-12-01)
- Home panel (seen working in the game, Column and Native card): on the panel the next match shows its matchday line as text instead of buttons, to-do lines wrap instead of being cut, and the card shows only the next match and as many to-do lines as fit, with a count of the rest.

## 0.84.2 (2026-12-01)
- Fixed a crash on the home screen in 0.84.0 and 0.84.1. The new home panel code called `pcall`, which Sider does not give modules. The error fell on every fifteenth frame, the same frames on which the app attaches to the screen, so the app never started drawing; a request to open it then read a drawing context that did not exist and the game closed.
- `pcall` is gone from the module (four places: the home panel, U21 promotion since 0.79, the sim-to-date deadline list since 0.80). The test rig now runs without `pcall`, `xpcall` and `require`, as Sider does.
- The DLL refuses to open before it can draw instead of crashing.

## 0.84.1 (2026-12-01)
- Settings, Game home screen: "Native (card)" joins the layouts (ML Home 0.4.0): the game's home screen with a space at the bottom right that Technical Area's card panel fills.

## 0.84.0 (2026-12-01)
- The home panel: with the ML Home module's Column or card layout, a piece of Technical Area (next match, to do, the numbers) is drawn on the game's home screen while the app is closed. It takes no input; the right stick pressed in opens the app.
- `ctx.fl27.ta.honours(season)` for the budget module: Champions League, Europa League, Conference League (true or false) and the number of domestic cups won in the season that began in July of that year. Finals played after the league has ended are added to the season's record until the season turns.
- `request_open` opens on the first look that finds the home screen live (no fixed wait).
- Trophy pictures for 77 competitions ship with the app, from the sortitoutsi Trophies Megapack (see CREDITS.md).

## 0.83.0 (2026-12-01)
- Fixed: competition logos were loaded by competition id, but the game's emblem files have their own numbers, so the Premier League (id 17) wore the Copa del Rey's emblem (emblem 17). 49 competitions are now mapped to their own emblem; one that is not mapped has no logo.
- Board meeting: what the terms move is now between 20% off the transfer budget and 12% on top (was 15% off to 25% on).
- Office: one layout. Briefing, Grid and Timeline are gone, and the setting with them.
- Trophies (pictures on the PC, not in this repository): 77 competitions have their real trophy, named by competition id.

## 0.82.1 (2026-12-01)
- Sponsor offers are at the game's scale too. They are worked out from the squad's quality, not from revenue, so 0.82.0 had left them at real-life size (the 0.82.0 note saying they followed was wrong). Deals already signed keep their figures.

## 0.82.0 (2026-12-01)
- The accounts are at the game's scale. Income was in real-life euros while the game's wages are several times smaller, so every club showed a huge profit. On the first day a club's wage bill is seen, all income (gate, television, commercial, prize and merit money) is fitted once so that the wage bill is 52% of a normal year, and kept in finscale_<career>.txt. Sponsor offers, the club's value and the percentage costs follow, since they are worked out from revenue. Nothing is paid from profit into the transfer budget.

## 0.81.0 (2026-12-01)
- Career, Awards: the Ballon d'Or race (the thirty best in every league, on the season so far) and our squad ranking, both redone on the first of each month with the move since last month; a letter each month.
- Coaches: seven on the market each month, of any quality (one star 30%, two 34%, three 23%, four 10%, five 3%), no longer one star above ours to order. Four and five-star coaches choose their clubs: the lower our standing in the league, the likelier a refusal that money does not change.
- Coach cards say what each one does in a full sentence.
- Settings: a row of choices that is wider than its column runs on to a second row instead of being cut off; the game-screen buttons wrap too.
- Player card: Undo sits beside the number, so the Assign / Swap button has the whole width.
- Finances, club budget plan: the four department cards are as tall as their content (they scrolled by a few pixels).
- tools/sim/sim10.py: ten seasons with nobody at the desk, for finding faults.
- Reputation: the weekly movement from the league table slows near the top and the bottom (the ten-season run reached 99 after two good seasons and 1 after three bad ones).

## 0.80.1 (2026-12-01)
- Club: the pecking order is a ladder under the pitch (leaders, senior players, everyone else, a line from each man up to the one he listens to, red to green by the bond); the flat row in the right column is gone. The dressing room keeps the ring web.
- Under 21 player card: a "Promote to the first team" button (the old "arrives in a later build" line is gone), with the reason when it cannot be done.
- Player card header: the name sits on the same line as Back and the notes beside it.

## 0.80.0 (2026-12-01)
- Fixed: "To the match" on a match day only closed the app (so the game's home screen showed). It now presses the game's own match button, as "To next match" in the date menu does.
- The game's own screens from the app (Settings: Game Plan, Schedule, Save, General Settings): the home screen's item is pressed for us and the app returns when the home screen is back.
- For other modules: `ctx.fl27.ta.request_open(page, who)` (opened from our own frame once the home screen is up), `ctx.fl27.ta.home()`, `ctx.fl27.ta.press(word, back)`, `ctx.fl27.ta.version`.
- Sim to date: the transfer windows' last days are sent to ML_FastForward (`deadlines=`), which its deadline-day menu handling reads.
- Our word: promises that come to nothing (a boast before a defeat, a broken press-room promise, objectives missed, a target we talked up and are three places short of) add up; the board and the stands are moved less by the next promise (half at six, a third at worst). Kept promises and results pay it back.
- Press: a Sharp answer lands when the moment calls for it (angry stands after a defeat, doubters after a win, a derby, a reporter who has been against us): no cost with the board, more from the stands, and the figures on the answer show it.
- Competition colours for many more leagues and for the cups, the European and the international competitions; the matchday header carries them.
- Player card: "Goalkeeper | Shot Stopper" on one line; the feet, smoother, small under his number in the picture (the Foot row is gone). Players without a face: three plain silhouettes (avatars\noface_*.png) in rotation.
- Sponsors: every tab shows twenty at a time (All deals again every 20 seconds, the others every minute); Shuffle sits on the sentence's line.
- Takeover: 1.5% a season, 4% when the board is unhappy.

## 0.79.0 (2026-12-01)
- League tables mark each place by the league's own rules (Champions League, its qualifying, Europa League, Conference League, promotion, play-offs, relegation; the European league phases too), with a key under the World table and a tooltip on the bar. Checked against CalcioM 1.0's sourced rules file. Places that hang on cup winners are shown in their usual form.
- Squad web: every line runs red to green by how the two feel (warmer inside a group).
- Career, Past seasons: when a season turns, the squad's figures are filed (apps, starts, minutes, goals, assists, rating, yellows, clean sheets) and can be read season by season.
- Head physio: a card on Staff, Coaching (quality 1 to 5); he changes how often rehab setbacks happen and how tight his return estimate is; injury letters carry his range.
- Over budget: the board allows it and reacts: a letter, board confidence down every month it lasts, and from the third month the difference comes out of the transfer budget. A letter when we are back inside.
- Under 21s: Promote to the first team (regen module 1.37: `regens.promote`, confirmed by `transfers.sign_result`).
- Takeover: 2.5% a season, 6% when the board is unhappy. Ten pundits.

## 0.78.0 (2026-12-01)
- Faces: a pool is every picture named for its role (board.png, board_07.png, am_104.png), so gaps and your own files work (a gap used to cut the pool short: every board member got the same face). avatars\tags.txt says who is in each picture, so a woman's name gets a woman's face; one staff member in eight is a woman. Assignments start again in faces3_<career>.txt.
- Board members: a hover card (picture, name, role, country); long names shorten to "A. Varley".
- League tables wear their competition's colours: a band with the logo and name, tinted rows, a bar for what each place is worth, the points column lit.
- Manager of the month: W/D/L blocks and a scored against conceded bar (from the next award on).
- Dressing room: the squad web (everyone, who they listen to, groups).
- Player card: the feet as two soles, the weak one filled by its rating. Player hover card slimmer and raised; club hover text larger.
- Sponsors: 125 companies; tiles in varied colours (the new 25 are light logos on their own dark colour); the market shows twenty at a time and reshuffles.
- Money: the board now and then takes 4 to 8 percent of the transfer budget (repairs, loans, or a free facility stage); a takeover one season in a hundred (money, a bigger wage budget, a new board). Running costs raised to the scale of the income (staff 10 percent, stadium and running 9 percent of revenue).
- The wordmark and logo keep the brand teal in every theme. Media room chip left of Saved. Small pills match the big ones. Sticker album: pastel yellow, black, red. Weekly / Yearly wage wording. Settings goes to three columns sooner. A player without a miniface in a deal shows crest and number.

## 0.77.0 (2026-12-01)
- Office: the job is a chip in the strip (left of Saved), the media room a chip at its end (lit when the press wait); the Your job card only shows when there is something to act on. Three numbers in one row (position, best XI, average age); the money moved to the Club page. The league table there drops the goal columns so club names fit. The matchday ring follows the pill.
- Club: six tiles (position, best XI, average age, transfer budget, wages left, wage bill), board objective tiles no longer scroll inside themselves, the pecking order under the objectives (also in the Dressing room).
- One rule for a page's tabs: LT / RT or the right stick left / right (Media, Career, Staff, Finances, Squad, Inbox, Transfers).
- Media: faces without the initials circle, larger, each in a slim ring of his own colour; the reporter asking is biggest and in front.
- Career, The job: a reputation ladder (1 to 99, seven rungs), The board and the stands (the four board members with faces, approval, where we were asked to finish), Our time here. Reputation words moved up (Promising from 46) and other managers now reach the 90s at top clubs.
- Sponsors: 100 companies with logos in varied styles (512x256), a page with four headline figures, deal cards of equal height with what an empty deal is worth, the market wall by kind of deal, how it works.
- Finances, income and expenses: month by month bars and the ratios that matter. Settings: three columns on a wide screen.
- Transfers: Talks and Our contracts are fixed cards of equal height that scroll inside; free agent rows a fifth taller. World, transfer news: Collapse all dates / Expand all.
- Staff names: 20 countries, 832 names each (16,640 in all), scrambled so neighbours do not repeat; coaches no longer share a scout's name. Board members named per career.
- Themes: Sticker album (the yellow one) is back, Periwinkle and plum is out. Units read cm / kg and ft'in" / lbs. The club hover card is a size smaller. The controller outline follows pills.

## 0.76.0 (2026-11-30)
- Sponsors: a page of its own (Club, Sponsors; also in the sidebar). Four deals, each with its own company: shirt, sleeve, training ground, travel. 50 invented companies (sponsors\sponsors.txt) with logos (sponsors\sNN.png, tools\make_logos.py). Talks only while a transfer window is open (summer: the start of the season; January: the middle); offers lapse when it shuts. Our partners show on the Club page and, small, at the foot of the Office. A shirt deal from 0.74/0.75 carries over.
- Themes: six pastel blues (Powder and coral, Powder and navy, Slate and sky, Periwinkle and plum, Mist and gold, Ink and peach), Paper light, Club colours (from our kit, kept readable). Dropped: Ocean, Royal gold, Claret and sky, Matchday programme, Light, Midnight navy, Pitch green; a saved one moves to the nearest kept theme. Graphite has its white accent back. ta.ini key theme3.
- Hover cards are the same small size wherever they open (they took the size of the text under them); club and face cards smaller.
- Buttons: every action is a pill (act, act_small, primary_button); text links only go somewhere.
- Wording: Add the instruction, Open talks, Use his asking terms, Send the scout, Move the money, Scouting report, Click to open the club.

## 0.75.0 (2026-11-30)
- Office layouts to try in game: Settings, Office layout: Standard, A Briefing (next match and jobs on the left, the club on the right), B Grid (six equal tiles), C Timeline (the weeks ahead on the left, what to do now on the right). Kept in ta.ini (office_layout).
- The Office's pieces (club numbers, board, contracts, table) are now their own functions, so every layout draws the same panels.
- Game home screen settings: one key at a time goes to ML Home (it takes a partial table and returns the full saved one), and the returned table is shown straight away.

## 0.74.0

- **Twelve themes**, trimmed from nineteen: Slate teal, Broadcast dark, Matchday programme, Light, Chalkboard, Midnight navy, Pitch green, Claret and sky, Royal gold, Graphite (now with an amber accent), Ocean, Gold dossier; Classic stays hidden behind the Konami code. A theme chosen before keeps its place; a dropped one falls back to Slate teal. All pass a contrast check.
- **Copy a save into another slot**: each slot in the save window has "Copy to...", and "Also copy every save into" keeps a second slot following the game's saves. What the target slot held is copied to Documents\FL27-backups\saves first. Only into slots that exist; never a slot onto itself.
- **Sponsor talks** (Club page, SPONSORS): each summer, or when the shirt deal runs out, three sponsors make offers. Sliders for value a year, years (1 to 5) and a trophy bonus; they answer the next day (yes, a counter, or no; two refusals and they walk). A signed deal pays into the transfer budget a year at a time, the first at signing.
- **Game home screen** settings (for the ML Home module, shown only when it runs): layout, open TA on reaching home, command wheel, home theme, game screens TA does not cover yet. Stored by that module.

## 0.73.1

- `ctx.fl27.ta.open(page)` also takes "media" (the media room) and "training" (the training ground), as the ML Home chat asked.

## 0.73.0

- **Confetti only for the big wins**: a derby, a side five or more places above us, or a semi-final or final.
- **Hover cards** (pointer mode): a proper card, rounded, in the theme's panel colour with an accent strip. Clubs: a large crest, the name, place and points, and four tiles (played, W-D-L, scored, conceded). Faces: the portrait large, the name, and the role in its colour.
- **Club records under you** on the Club page: matches and record, biggest win, heaviest defeat, most goals in a match, longest unbeaten and winning runs, best scorer in a season, record signing and sale. Our scorers are noted with each match from this version on.
- **For the ML Home module**: `ctx.fl27.ta.open(page)` ("office", "inbox", "club", "squad", "finances", "staff", "transfers", "world", "career", "settings") and `ctx.fl27.ta.is_open()`.

## 0.72.0

- **Inbox: Detailed or Simple** (Settings). Simple shows only what needs the manager: the board, deals, contracts, talks, injuries, scouts, the assistant. News, results, previews, training notes, the under 21s, the papers and fun letters are kept, out of sight.
- **Around the club**: a light letter every nine to fourteen days with names from our squad (24 stories: the canteen, the quiz, the mascot's agent, a pigeon in the centre circle...), new calendar days (Halloween, Valentine's, fireworks night, midsummer), and milestones of 50, 100, 200, 300 and 500 matches in charge.
- **Confetti** over the Office the first time it opens after a win.
- **Pointer mode hovers**: a club's name shows its crest and where it stands in our league; a staff or press face shows large with the name.

## 0.71.0

- **One letter for several players** (after CalcioM 0.9): injuries, returns, training steps and new positions on the same day join one unread letter, "Fit again: Smith, Jones and Kaya", each man's part under his name. A first-team regular out three weeks or more keeps his own letter.
- **Academy report** once a month from the under 21s coach: who leads the way (rating, appearances, goals, average), who is close to the first team in his position, who needs minutes.
- **The club's memory**: every match of ours is kept per career (`memory_<career>.txt`). The Matchday page shows the record against the opponent while you have been here: won, drawn, lost, goals, the last meeting and the biggest win.
- **Labels**: shorter names on settings, buttons and panels; the explanations moved into hover tips.

## 0.70.0

- **The studio, in full.** Under the pundits: the goals for both sides, a rating bar for every one of our players who played (from the match records, best first, minutes on hover), and where the result leaves us (league place, form, next match).
- **The rumour desk shows the man in the story**: position and age, rating, value, contract, his season (appearances, goals, assists) and average rating, as chips under the story.
- **Players speak, with context**: each interview shows where he stands today: his mood as a bar, what is on his mind, appearances and starts.

## 0.69.0

- **Faces by role.** Each person's face comes from his role's own set, `avatars\<role>_NN.png`: assistant managers (am), coaches, medical (the fitness coach), scouts, press, pundits, board, agents, each on its own background tint. New lifelike portraits, 512 pixels. The old a01 to a50 stand in while a role has none. Still one face per person per career.
- The growth file is written once a month, when the month's round of clubs is done, not every game day.

## 0.68.0

- **In-depth press questions.** Ten new kinds, each built on real figures and each with all six answers: the top scorer (goals, appearances, minutes a goal), a forward's drought, a youngster's starts, a crowded fortnight of fixtures, home against away, the race with the club just above us, a run of clean sheets, a player the papers know is unhappy (with his starts and how many compete for his place), a recent signing (days here, fee, starts) and the board's confidence. One or two join every press call. Answers about a player move his mood.
- **The papers carry articles.** Every piece now has a standfirst under the headline and a full article on a press: the question the paper asked, the answer, what the paper makes of it, and where the club stands (league place, form, next match). The local paper writes a match report the morning after each of our matches: score, scorers on both sides, our best player by the match records, and where it leaves us.

## 0.67.0

- **Every person has a face of his own.** Staff, candidates, reporters and pundits are given the next free portrait, remembered per career (`avatars\faces_<career>.txt`); a face repeats only when every picture is taken. The portraits folder grows to 200 (a051 to a200, new: men and women from their late twenties to their sixties).
- **Growth lines for every player.** Once a month Technical Area notes the rating of every player at every club in the game's leagues (40 clubs a game day; only the months it changes are kept, in `growth_<career>.txt`). The card shows the line for our players, anyone a scout has reported on, and the shortlist; for the rest it shows a locked panel until somebody watches him.

## 0.66.0

- **Crowded positions unsettle players.** More men of a level in one position than the team plays there: those behind the first choices and within four points of them feel blocked, harder when a man ahead is of their age band (21 and under, 22 to 29, 30 and over), when the game gives them a senior role, when they lean lone wolf, and for ambitious types; team players and loyal men take it better. Their mood drifts down with "Worried about his place", and it can reach the papers and his asking to see you. The assistant writes when a signing crowds a position, naming who will feel it.
- **Six answers at the press conference**: Honest and Playful join Measured, Bold, Sharp and Warm, for all 20 kinds of question, three cards across. Honest wins trust and cools the room; Playful cools it most, but a reporter may ask for the serious answer.
- **Advanced instructions as pills** on the Game Plan: four slots, attacking gold, defending blue, empty slots outlined, what each does on hover. Read only: they are set in the game's Game Plan.

## 0.65.0

- **Release clauses are talks now.** "Pay his clause" (on the card, and on the deal page while talking to his club) asks once more, then serves notice. The club cannot refuse, but takes one to three days to tell him and may put a new contract in front of him to keep him, which raises what his agent asks. Then personal terms. The money leaves only when he signs.
- **The contract sheet.** When a player says yes (a signing, a free agent or a renewal), nothing is signed yet: the deal page shows the contract as it will be signed (fee and how it is paid, agent's fee, wage, years, signing-on fee, release clause, role, bonuses), what it costs on signing and over its length, and both budgets after. "Sign him" finishes it; "Walk away" ends it. TO DO counts a contract waiting for your signature.
- **Faces for the press.** Reporters in the press room, the studio pundits, the press pack list and newspaper bylines use the portraits. The same name always gets the same face.
- **Growth lines for players we watch.** Players at other clubs our scouts have reported on (the newest 80) and everyone on the shortlist get their rating noted once a month, so their card's Season tab draws a growth line from the month we started watching.
- The SCENARIOS (TESTING) panel is gone from Settings, with the "sack me" test button. The ML event recorder is no longer loaded (sider.ini); Technical Area hooks the dismissal routine directly without it.

## 0.64.0

- **Season tab on the game's match records** (transfer module v100). Starts, minutes, substitute appearances, times substituted, yellow cards, clean sheets and the five single ratings of the last five matches now come from the game. A dot under a bar marks a match you played. Shots, passing, duels, fouls, red cards and distance are still estimated: the game does not record them.
- Simulated matches record every starter for 90 minutes and no cards or substitutes, so those figures are only complete for matches you played. The tab says how many that is.
- A single match rating is converted with "played by you" from the match record instead of the old "over 6.5" guess. "Form" lists use the last five single ratings.

## 0.63.0

- **Match ratings on the real-life scale** (transfer module v99). Every rating Technical Area shows now goes through that module's `real_rating`: season averages come already converted match by match, single figures are converted here. A league's best sits around 7.3 to 7.5 over a season, an ordinary regular around 6.7. Before this, Technical Area added a point to the game's figure and stretched it, which is where averages like 7.60 came from.
- Season tab: starts use the game's own count of league starts; only the cup share is still estimated.
- Faces for the assistant manager and his candidates.
- The Staff and Training pages say plainly when the transfer module did not load, instead of "load our career".

## 0.62.2

- **Shirt numbers:** the small "Give him the number" button is now a proper one. A free number reads "Assign 9"; a number another of our players wears reads "Swap with <name>", and the two exchange numbers in one go. "Undo" puts the box back.
- **Season tab, the headline tiles follow the position:** keepers show clean sheets and goals conceded, centre backs tackles won and interceptions, full backs and the deeper midfielders assists and tackles won; everyone else keeps goals and assists.
- Scout and assistant candidates show the wage range they expect, like the coaches.
- Staff avatars: a new set of 50 flat icon figures (`technical_area\avatars`, `tools\make_avatars.py`), plainly not lifelike.

## 0.62.1

From the first run of 0.58 to 0.62 in the game (save 8, Liverpool).

- Fixed: a run "straight to the date" started on a match day still opened the pre-match menu. The transfer module lists today's unplayed match under "last"; it now counts as ours to skip.
- "Report a problem" and "Send an idea" are on the Settings page (they were at the foot of the Office).
- Settings: height and weight in cm and kg, or ft, in and lb.
- Training: the week strip is lower, so the squad table gets the room. "His own work" is now "Individual focus". LT and RT on a player's card walk the Training list and the Dressing room list too.
- Coaches: wage on the right of each card; a coach can be released (twelve weeks' pay, a one-star caretaker takes the post). Candidates show the wage range they expect instead of one number.
- The first set of generated staff portraits is no longer shown: several came out looking like real, well-known people. Staff have the drawn faces again until a clearly stylised set is made (folder `avatars`).
- The scouts' "Approach him" button is a full button, its text centred.

## 0.62.0

- **A top scout works the shortlist by himself.** With a scout of four stars or more on the staff, once a week he files a report on up to three shortlisted players we have no report on, without being sent. A five-star judge gives exact numbers. One letter lists what he saw.
- **Season review** (Squad, fifth view; needs the transfer module v97). After 1 July: every player's rating before and after, the change, how much he played, the quality of his training and his steps, and a bar that splits the change into age and potential, playing time, form, luck, training, and ceiling or cap, with the numbers on hover. Five tiles sum the season up. Sortable.
- **Learning a position:** in the Training table, "His own work" now also offers a position to learn beside the focus. Progress shows in the same box; at 100% the transfer module adds the position (grade B) and a letter says so.
- Heavy legs are written into the game's fitness bar on the morning of a match only, as the transfer chat advised until the write is proven over a day change.

## 0.61.0

Training now reaches the game. Needs the transfer module v95 (steps) and v96 (fitness); without them it behaves as before.

- **Steps are paid into abilities at once.** When a player earns a step, Technical Area calls the transfer module's `training_step`: +1 on the weakest two or three abilities of his focus. The letter says what it did ("Overall 72 to 73"), or that he is at his ceiling.
- **Matches are measured, not guessed.** What a match took out of a player is read from the game's own fitness bar: a full match about 8 to 10 points, ten minutes one or two. An appearance no longer counts as ninety minutes.
- **Heavy legs are carried into the game** (experimental until the transfer chat's test of `set_fitness` has passed): a player above 40 tiredness starts with his fitness bar lowered, down to 70 at the worst.
- **"Shape drilled" now does something:** a well drilled side finds form more easily at the week's end, a neglected one less (up to 4 points of chance either way per player per week).
- **Growth on the player's card** (Season tab, our players): his overall month by month since we first had him, season changes marked, the change since the start, and his season on the training ground: focus, steps, progress to the next one, and the quality of his season (the number the season-end step uses).

## 0.60.0

- **Coach stars by a new table:** what a coach's sessions give is 0.5, 0.8, 1.1, 1.25, 1.5 times for one to five stars. Each star on the fitness coach takes 5% off training injuries (was 7%).
- **Weeks at the top of the dial tell.** Each player now carries the load of the last month or so; above an ordinary regular's level it multiplies his injury risk (a month flat out about doubles it), whatever today's legs say.
- **Portraits** for staff: coaches and candidates on Staff, Coaching, and the scouts, from a pool of 50 drawn faces of invented people (`technical_area\portraits`, made by `tools\make_portraits.py`). The same name always gets the same face.
- For the growth step: `train_out_<career>.txt` now carries, per player, the steps earned this season, mean sharpness, mean tiredness, days lost to training injuries, tiredness and sharpness today and the load of the last month; on 1 July last season's file is kept as `train_out_<career>_<season>.txt` and the counters start again.

## 0.59.1

- Training balance after the first simulations (`tools/growth-sim/sim.py`): tired legs learn less (full gain up to 55 tiredness, falling to 30% at 85), and overwork injures more (the risk now rises with the power 2.2 of the tiredness over 55; base 0.04% per unit of load). Hard training every week with ordinary coaches now costs a regular about three weeks a season.

## 0.59.0

- **Coaches are staff now.** Staff has a third view, Coaching: our five coaches by name with their stars and wage, and ten men available each month (two per post). An offer is a weekly wage; he answers by letter in one to five days: yes, a counter (once), or no. Signing on costs half a year of his pay from the transfer budget, and good ones are dear: about 6,000 a week for one star, 35,000 for three, 180,000 for five. The old "bring in a better one" button is gone.
- **Training page reworked** with the room that freed: six tiles (squad, fresh, tired, at risk, out, short of sharpness) that filter the table on a click, a strip of the coaches' stars that leads to Staff, and the table across the full width.
- Fixed: the days of the week strip read "Sat 0" (the date was built the wrong way round from our own day count).
- Fixed: everyone started with the same condition and sharpness. A player first seen is now placed by how much he has played, with some spread.
- Fixed: with the tabs along the top, the Squad page did not show which view (First team, Under 21s, Dressing room, Training) LT and RT had moved to. The views now sit under the title band.
- Fixed: a run to a date started on a day we play opened the pre-match menu. "Straight to date" now skips our match first (its screens answered) and carries on; the other choices say that the match is ours to play first.

## 0.58.0

The training ground, and what other players need.

- **Squad, Training** (fourth view). The week: seven days from today, each with a session (rest, recovery, physical, technical, shape and tactics, attacking, defending, set pieces, match preparation); the assistant plans them around the matches, a click changes a day (a dot marks our own choices). Intensity light, normal or hard.
- **Every player:** condition (tiredness), sharpness, an injury-risk light, his own work (one of nine focuses), progress on it, and his workload (normal, light, extra, rested). With the box ticked the assistant eases tired men off and gives everyone a focus.
- **What it does in the game:** at the end of each week sharp, rested men gain form and worn-out men lose it; overwork can injure a man in training. Matches played count as load (read from appearances). Abilities are not touched: the steps earned on a focus go to `train_out_<career>.txt` for the transfer module's growth to read.
- **Coaches:** fitness, attacking, defending, technical, goalkeeping, one to five stars (starting level by the club's strength). A better one costs a fee from the transfer budget. Fitness speeds recovery and lowers injuries; the others decide what their sessions give.
- A weekly letter from the fitness coach when there is something to say: who is sharp, who is leggy, who is tired, who was hurt, who has progressed.
- **Settings, Diagnostics:** "Report a problem" gathers the version and the last log lines into the clipboard and `report.txt` and opens the Problem form on GitHub; "Send an idea" opens the Idea form.
- **Installer** rewritten for other people's PCs: finds the game (Windows' own record of it, every drive, or a folder picker), asks for administrator rights only when the folder needs them, checks the game build, Sider and the transfers module version before touching anything, keeps `sider.ini` byte for byte and puts our line right after the transfers module, verifies the copies and puts the old files back if anything fails. `install.bat -Check` looks only; `install.bat -Remove` takes it out again (`-Purge` with the career data).
- Calendar: the red strike on dates left over from a former club is gone.

## 0.57.1

- A run to a date from the calendar now starts by itself: after the confirmation, Technical Area presses the game's "To Next Match" and closes; the fast forward module does the rest and the app opens again at the end. No trip to the game's menu.
- For players: `INSTALL.md` (install, check, update, remove) and two issue forms on GitHub (Problem, Idea).

## 0.57.0

- "Skip the match" now also answers the game's own screens that follow (result, news, report: five known screens, each left with the game's "carry on"), and Technical Area opens again when the home screen is back. A screen it does not know is left for the manager; the known ones after it are answered again.
- Proven in the game on 30 Nov (0.56.1, save 5): "To next match" and "Skip the match" both went through; the event recorder logged them as ordinary button presses.
- How: those screens share the home screen's every-frame routine (entry 70 of each table), so each gets one stub of the same kind.

## 0.56.1

- The date menu (hover on the date, top right) now always comes up in front. It was drawn behind the app's own window after the first click anywhere, so it looked as if nothing happened.
- "To next match" and "Skip the match" are also on the Calendar page itself, beside the sim line. Greyed out, they say why on hover.
- A new desk: when the manager changes club and an inbox file already exists under the new club's name (another save of the same career), it is put aside as `.old` and the inbox starts with the welcome letter only.
- Another save of the same career loaded at an earlier date: messages and reputation entries dated after today are kept but not shown.

## 0.56.0

The game's own buttons, pressed from Technical Area. No controller presses are replayed and none of the game's code is changed.

- The date menu has two new buttons under the four jumps: "To next match" and "Skip the match" (it asks twice). Each is the game's own home screen button, pressed for it; the app closes and the game carries on as if the button had been pressed there. They work while the game is on its Master League home screen and are greyed out anywhere else.
- How: every home screen button is one call of the game's screen-exit routine with a word ("match", "skipmatch"). The home screen's table of 91 routines is pointed at stubs in a cave that note the live screen object and count calls; the one the game calls every frame carries out an order. The first time, the buttons wake up after the home screen has been shown for about two seconds (the every-frame routine is found by watching, then kept in `press_slot.txt`). What was seen is written to `press_survey.txt`.
- It refuses to hook when the executable is not the measured one, when the table differs, or when the home screen's routines are called from more than one thread.
- Calendar: after a change of club in mid-season, the dates left over from the old club (the transfer module's `calendar_stale`, v94) are struck through in red, with a note on hover.
- Not yet: the screens that follow a skipped match are still answered in the game. The idea of calling the routine directly and the flow-file route come from reading CalcioM 0.8.0 (see `claude/fl27-ta-calciom-review.md`).

## 0.55.1

- A move of our own making now brings the new club's own books: its transfer budget is set by the strength of its first eleven (about 4M at 70, 14M at 76, 33M at 80, 93M at 85) and its wage ceiling a tenth above what its squad is paid. What the old club had to spend stays with it. The welcome message says what was set.
- Letters stored by 0.52 to 0.54 get their letterhead and signature back the first time the inbox is opened: crest, club, ground and the signer's office are separate again.
- Still open: the calendar keeps the old club's cup dates after a move of ours and lacks the new club's. That list is the transfer module's to rebuild; the appointment letter still says so.

## 0.55.0

Jobs of our own. The transfer module (v93) can move the manager to another club at a day change, the way the game itself does; Technical Area now makes the offers and asks for the move.

- An approach can be accepted: Career, The job, "Take the job" (asks twice). The new club's chairman writes to confirm, and at the next day change you manage them: their squad, fixtures and wage budget. This club's board, moods and books stay with it; your record and reputation go with you. "Call the move off" works until the day changes, at a cost.
- The job market: "Who is looking" is always on Career, with Apply beside each club. One application at a time. They answer by letter in three to six days: the chance is your reputation against the size of the club. Half the time our own chairman hears of it.
- Leaving in mid-season costs reputation; so does backing out of an agreed move.
- Known limits, said in the appointment letter: the transfer budget figure carries over, and the calendar keeps the old club's cup dates and does not add the new club's yet.
- "Resign and talk to them" is gone: taking a job no longer needs a resignation and the game's own offers.
- Letters: the letterhead and signature lost their parts when a letter went through the inbox (the inbox strips the "|" they were joined with), so the crest was missing and the club name ran into its ground. They are joined differently now. Letters already in the inbox keep the fault.

## 0.54.1

- After the real dismissal, the transfer module (v88) reported Villa and Hull by turns for a while. Each time it said Villa, Technical Area took "between clubs" for a mistake and armed the dismissal again. It did no harm, but it must not happen: a dismissal the manager's record shows as carried out is never armed a second time.
- The free agents' badge is in `crests\9999999.png` (made with the picture generator, `tools\make_badge.py`).

## 0.54.0

The first real dismissal went through on 29 November: sacked at Aston Villa, the game moved to 12 December and Hull City offered.

- Between clubs, the Club, Squad, Finances, Staff and Transfers pages are shut: greyed in the bar, skipped by LB / RB, and a note says why. They open again at the new club.
- Inbox: the answers and links sit in the middle of the page; tone and message share one line when the page is wide enough; less room is held back under the message, so the text gets it.
- Free agents: abilities are part known, part a range (a lighter band on the bar and "74-82"); the same abilities are always the known ones for the same player. Their picture carries the free agents' own badge when `crests\9999999.png` exists.

## 0.53.3

- The player card that shook (seen on free agents): the picture on the left rail was sized from the rail's width, which is narrower when the rail shows a scrollbar. For a player whose rail only just fits, the scrollbar made the picture smaller, so everything fitted and the scrollbar went, so the picture grew, and so on every frame. The picture is now sized the same either way.
- Free agents: "???" for the overall, and no "Overall from" filter on a rating that cannot be seen.

## 0.53.2

- "Sack me" jumped straight to "Between clubs" without the game doing anything, and the hook was never armed. Cause: since 0.50.3 Technical Area believed the transfer module's `between_jobs`, and that reads true after a save is loaded until a game day passes. The same field made the manager's record (reputation, the league's managers) stay empty. Now only the hook's own counter counts, the club comes from `human_team_id` alone, and a "between clubs" on file that never happened goes back to pending and arms.
- Saving window: each slot shows the club and the game's date it holds, for every save the game writes while Technical Area is running (the game's own files cannot be read, so older saves say so).
- Player talks: the message has more room, and the player card pill sits midway between the checkbox and Say it.

## ml-event-recorder 1.3

- Each record also holds the screen object itself (not only its class), and names up to 39 characters. The log has a new column for it. This is what is needed to tell whether the home screen object stays the same between presses.

## 0.53.1, ml-event-recorder 1.2

- Both refused to start in a GigaPack game ("not the game build this was measured on"). They located the game by a piece of code that reads the budget from the career block, and Mod Studio's caps rewrite that instruction when the game loads (patch 377 of 7,981), so it was never found. They now use a short routine nothing rewrites, the one the fast forward module has always used. The dismissal hook had the same fault and would have shown the same refusal.

## 0.53.0

- The dismissal hook and the ML event recorder (tools/ml-event-recorder 1.1) work together. Both need the same routine; the recorder, loaded at game start, now has a "next" field, and Technical Area puts its stub there instead of patching the routine. Checked in the emulator with both chained: the press is recorded, and an armed "match" still comes out as "skipmatch".
- The dismissal hook only follows a jump it finds on its sites when the target can be its own (right offset in a page) before reading behind it.

## tools/ml-event-recorder 1.0 (2026-11-29)

- A research module of its own, in `tools/ml-event-recorder`: records the name of every screen exit the game makes (the routine the menu buttons go through), with a marker key, a log and a summary. Read only. Its 123 bytes of machine code are assembled from `hook.asm` and checked in an emulator; the whole loop is tested without the game. See its README.

## 0.52.0

- Career has a third view, The job: job security as a large shield on a red, amber and green scale with a marker; the ultimatum count; your reputation on a dial with what moved it; every manager in our league ranked by reputation; the clubs you have managed.
- Reputation (1 to 99) for you and for the other managers. Yours starts from the size of your first club, moves each week with our place against the board's target, +2 for an ultimatum survived, -12 for a sacking, and by how a resignation is handled. It follows you between clubs and raises or lowers how often clubs approach. Theirs comes from the club they hold and where it stands.
- Resigning moved to Career: a letter with the reason you give (five) and the terms you leave on (waive, contract, every penny), each showing what it will cost before you sign. It asks twice. Reason and terms go on your record.
- Letters: replies from clubs are letters now, with their crest and ground as a letterhead, the date, To, Re, a salutation, their words, a close and a signed name and office; our staff's notes follow under a rule. Done for "not for sale" and "their price"; the other replies follow.
- Agent fees follow the real pattern: the share falls as the fee grows (8% under 10M, 6% under 40M, 4% above), +2% for a player of 23 or under, +2% for 80 or better.
- Transfer news: select a heading to sort (date, player, from, to, fee); by date the days fold, A on a date closes or opens it. The World search box already filters it.
- Free agents: no overall on his card either; "Last recorded value" and "Last recorded wage" there too.
- Office: The media room and Your job and reputation are always one press away.

## 0.51.0

From the first evening of testing 0.50.

- Transfer news: every move was shown backwards (the file is player, day, buyer, seller) and some three times over. Fixed, and repeats are dropped.
- Squad, extended table: form, mood, personality, value, playing style and league starts can be sorted.
- Back: the tab bar no longer wipes the way back. B returns to the page before, from anywhere, one step at a time.
- Squad page with top tabs: the First team / Under 21s / Dressing room switch was pushed up behind the tab bar. It shows again.
- Board objective tiles no longer slide their text when the cursor lands on them.
- Staff: the monthly list can no longer offer a namesake of our own assistant.
- Budgets card: "Wages a week" when the setting says per week.
- The pecking order, the opposition report and intake day use the players' real pictures.
- The road so far: our crest, not initials.
- Press room: the marks for what an answer does are gone from the answers. They show for a few seconds after you have answered.
- Scenarios: a press that is held back now says so in the middle of the screen.
- Player talks: Say it sits far right in pastel green on the checkbox row, the player card pill between them, the hint faint beside OUR ANSWER.
- Asking prices: a premium for youth (72+ overall: +80% at 19 or under, +55% at 21 or under; +20% at 23 or under), on the card and in the talks.
- "Not for sale" replies are a full letter: their words, why they can say it, what would change it, our options.
- Assistant's requests are titled "Name: Requesting pay increase" and the like; the answer "Pay increase: agreed". Their messages link to the staff page, not the calendar.
- Free agents: no overall until he is ours; "Last recorded value" and "Last recorded wage".
- Triangles for "go there" in the TO DO list and the scenario bar. The clause "+" is drawn and centred. Set pieces and the armband line up. "11 v. 11". The stick pointer stays ten seconds.
- Kits: Fulham white and black, Manchester United red and black.

## 0.50.3

- The club and the time between clubs are read from the transfer module's new fields (`human_team_id`, `between_jobs`, v86) rather than worked out from the career key. "Between clubs" is now also recognised when the transfer module reports no club, not only from the hook's own counter.

## 0.50.2

- Fix, found before any test: with Mod Studio's caps (the GigaPack world) the game's career block is enlarged and every offset into it is rewritten in the game's code as it loads. The game's dismissal routine is rewritten with the rest, but the two guard offsets inside the hook were still the stock ones, so in that world the dismissal would not have fired and each match press would have been simulated instead. The guards now take their offsets from the game's own code as it runs (stock and caps alike), and arming is refused if they cannot be read.
- The research snapshots read the manager record where the running game keeps it.

## 0.50.1

- Research only, nothing changes on screen: when a dismissal is armed, carried out, and when the new club is reached, the game's manager record is saved to `technical_area\sackdump_1_before.bin`, `_2_gone.bin`, `_3_newclub.bin` (read only, 119 KB each). Comparing them shows where the game keeps the club and its job offers, the first step to offers inside Technical Area.

## 0.50.0

Dismissal is real, and a manager can change clubs.

- A dismissal is now carried out by the game itself. When the board sacks you, Technical Area arms Master League's own dismissal routine: the next time you go to a match from the home screen, the game takes you out of the club, moves on to the next transfer window, plays the matches in between and brings its offers from other clubs. Nothing is written to the save. The hook is Touchline's (see CREDITS.md); every routine is compared byte for byte first, and nothing is installed until a dismissal is due.
- "The chairman talks them round" is gone, except when the game could not be hooked (the reason is shown).
- Resign: a button under Your job (asks twice), and "Resign and talk to them" on an approach from another club. Both use the same routine.
- Who is looking: while you are out, Your job lists clubs near the foot of their league. The formal offers are the game's own.
- A new club is recognised (after a sacking, a resignation, or the game's own job changes): a welcome message, a fresh board, dressing room and books, and the list of clubs you have managed follows you (`mgr_<career>.txt`, crests under Your job).
- A dismissal armed for one career can never fire in another: loading a different career or club disarms it.
- Testing panel: "The board sacks me" (real, asks twice).

## 0.49.0 (2026-11-29)
Six additions that give the numbers consequences. Office: three new panels (Your job, Our word, The pecking order).
- Promises are tracked. Said in the press room with a bold answer: "he is going nowhere" (broken if he is sold within six months), "we will be busy" (kept by any signing before the window shuts), "he will sign" (kept by a new contract within two months). Made in contract talks: the role a player signed for (star, important, rotation) is judged after sixty days on the share of our matches he has played. Each shows on the Office as a ring with the days left; kept and broken promises move the supporters, the board and the player, and each is announced.
- The pecking order. Three leaders and five senior players, worked out from standing, age, appearances and character; groups of three or more from the same country. An unhappy leader drags the room down day by day, his own group twice as fast; a happy one lifts it. Selling a leader costs the whole squad; selling one of a group costs the others in it.
- The opposition. "Their report" on the next match: their place and goals for and against a game, the two elevens weighed against each other, the one to watch and their three best, where they are strong, where they can be hurt, and what the staff would do.
- Your job. A shield that follows the board's confidence. Under a quarter for ten days brings an ultimatum: seven points from five league matches. Met, the board backs you and its confidence recovers; missed, you are dismissed. Technical Area cannot end a career, so the choice is a new career or having the chairman talk them round, once, at a price. When things go well another club may approach: turn it down in public, take it to the chairman (he pays to keep you if he rates you), or ask for time.
- The gate. Season tickets are fixed each summer by how the supporters felt; the rest of the ground fills by their mood, a derby, the competition and the ticket price. Home matchday income now follows the crowd (from 70% to 118% of what it was). The last twelve home crowds are in the supporters' breakdown, over the season-ticket line.
- Intake day. When the season turns, the academy's new group arrives with the director's word on each boy and a bar from what he is to what he might be; the best three are in the message, all of them in a popup from the Office.

## 0.48.0 (2026-11-29)
- Messages, one by one: 73 of them rewritten. Each of the short ones (a line or two until now) has sections under headings: what happened, the words that were said, what it means for us, and what to do next. Covered: every reply in transfer talks (accepted, raised, rejected, walked away, ended, not for sale, loans refused or countered, bidding wars), sold, signed, new contract, a legend leaving, the transfer list; the scouts (assignment, a word from the road, appointed, released, declined, countered, the board's answer on another scout); the assistant (talks, bonuses, courses, resignations, requests left unanswered, the board's three warnings about delegating); promises kept and broken; players in the papers; payments made, received and missed; requests to the board; team of the week, manager of the month, the Ballon d'Or; under 21 results; the welcome message.
- Several carry a short scene that stays the same each time the message is opened (a goodbye round the building, a first morning at training, an agent's last word).
- Cup targets are judged. The deepest round we played is read from our own results (two knockout ties won, a quarter-final, a semi-final, a final; penalties count), shown as progress beside the Cups objective on the Club page, and marked met or missed in the season review against what was signed with the board.
- Tests: a busy month of messages is run to catch any text that fails to format.

## 0.47.0 (2026-11-29)
- Career: The road so far. A line through every season, higher for a better finish, with the board's target as a notch on the same scale, a cup above a season that brought one, a crest where the club changes, and the season being played as an open ring at today's place. Hover a season for the detail.
- The awards night. When a season ends and the prizes are in, a stage with one card after another: the golden boot, the manager of the year, the team of the season with our men ringed in gold, the Ballon d'Or from third to first, and our own season against what the board asked. A or a click moves on, B ends it. Shown once a season, and again from Career, Awards.
- Office TO DO now lists stories on the rumour desk and players' interviews waiting for an answer, and opens the right room.

## 0.46.0 (2026-11-29)
- Scene pictures by mood: good news (a signing done, a win, fit again, an award, a deal agreed) draws from the bright pictures (_4, _5, later _8, _9); bad news (an injury, a defeat, a warning from the board, homesick) from the moody ones (base, _2, _3, later _6, _7); the rest from all of them. A message keeps its picture. A match report knows whether we won.
- Every kind of message now has a room, all 18 in use: a player asking for a word and a transfer request sit with player_alone, a setback with medical, the morning papers and interviews with newspaper, team talks and training reports with training_ground, a scout's messages with scouting_trip, the welcome with stadium_day, Christmas and a birth with family.
- Pictures in more places: behind the matchday header, behind the welcome for a new signing, the board meeting (the room follows the board's confidence), the press room (it follows the room's temperature), the studio, the papers and the rumour desk.
- Five more rooms are read when their pictures exist, and fall back until then: tv_studio, dressing_room, trophy_room, arrivals, supporters.
- Sales in instalments: our price for a player can ask for all now, half now or a third now, the rest in two yearly payments into the transfer budget. A club that can pay later goes higher (about 6% and 10%). Payments owed to us show in green under Payments to come, and each arrival is announced.
- Messages read better: headings carry a bar and a rule, spoken lines are set in beside an accent bar, and "Label: text" lines have the label in bold.
- Match reports gain "From the commentary box": a line for each scorer and one at the whistle.
- Contract talks: the player answers in character when he accepts, counters or walks.
- The approval breakdown opens with four rings: results, squad and market, money, what we say. Hover one for the season, the last 30 days and its biggest cause.
- Fix: what we said in public about a deal was forgotten when the game was restarted.

## 0.45.0 (2026-11-28)
- The board meeting is now a meeting. A popup with six points on the table: the league place, the cups, Europe, minutes for the young players, the accounts, and how we play. Each starts at the board's proposal (a notch on the control) and can be moved with a stepper or a choice.
- Every move shows its price before anything is signed: the transfer budget with the amount gained or given back, the board's patience and the supporters as meters with the change marked, and beside each point its own share (a coin with the percentage, the boardroom, the stands).
- The chairman's pen: a bar for how much we are asking the board to give up and a line for how far he will go. His confidence in us moves the line, and so does every promise we add: ask for a lower finish and pay for it with minutes for the young or a promise on the accounts. He signs only when the bar is inside the line.
- What is signed is real: the budget changes at once, the league target moves the board week by week, the Club page lists the signed objectives (Europe and the accounts included), and the season review marks each one met or missed, which moves the board's confidence.
- The way in: the board's message in the Inbox ("Go into the meeting"), the TO DO list on the Office, and "What we signed" on later board messages. The old four one-press answers are gone.
- Popups: the right stick now scrolls the popup in front and never the page behind it; the approval breakdown is never taller than the screen and scrolls inside itself.
- Fix: the season review judged the league place against the board's first target, not the one agreed in the meeting.

## 0.44.0 (2026-11-28)
- Media, rebuilt as five rooms.
- The press room is staged: the wall and the top table, six reporters in their seats, each with a name, an outlet, a beat and a memory of how we treat them. The one asking is on his feet with his hand up; the question is his speech bubble. Four answers to each question (Measured, Bold, Sharp, Warm), written for what was asked, as cards with small marks for what each would do: the boardroom, the stands, the room, that reporter. A sharp or a bold answer can bring a follow-up (stand by it, row back, or call the next question). A thermometer shows the room; a hot room presses harder and prints harder.
- Four or five questions a call: the last result, the next match or the derby, what the reporters can see for themselves, a transfer question (our own talks if they have leaked, the window, a contract running down), and from the phone-in or the finance desk when the room is full.
- What we say reaches beyond the room: a promise before a match is remembered, backing a player out of form lifts him, confirming we want a player makes him cheaper to sign and his club dearer.
- The morning after, The papers: each outlet's headline as a front page, kind or hard, and how the stands and the boardroom read them. The effect on both arrives with the papers.
- The studio after every match of ours: three pundits (the old centre-half, the former playmaker, the numbers man), a mark out of ten as a ring, the talking point, their man of the match. The last six matches.
- The rumour desk: our own talks leaking, bigger clubs circling one of ours (the unsettled, the listed, the man in form), names from our shortlist in print. Five dots for how well sourced. Deny it, no comment, or go on the record: each has a cost.
- Players speak: every week or two one of ours gives an interview, the unhappy ones first. Back him in public, have a quiet word, or rebuke him. Once a week the press office can put a player up for an interview.
- A press call now comes the day before every match, after a heavy result or a derby, and weekly when there is no match. Fix: the weekly call had never once happened (its date test could not be true).
- The assistant, when the press is delegated to him, takes the new press call.

## 0.43.0 (2026-11-28)
- Fix: a signing with an agent's fee, a yearly payment falling due and the assistant's season bonus all stopped the module with an error (the finance book was called before it existed). Found by the new tests; it would have hit on the first completed signing.
- Fix: the Free agents switch on Transfers did nothing after talks had been asked for and never opened (the page kept waiting for them). It now lets go after three seconds, and the switch always answers.
- Every press is kept, in order: two requests in the same moment used to leave only the second.
- A note at the bottom of the screen answers a press that changed nothing, with the reason: no record of the player, the ink still wet, no answer yet to the last offer, the scout away, every scouting post filled, the board already asked, no release clause, and so on.
- The transfer window shut: the pill says when it opens (hover: the days to go and what can still be done), a padlock beside Make an offer, a strip on the deal. Talks, offers and personal terms work as before; a move agreed while it is shut now waits ("Agreed, waiting for the window", a padlock in the list) and goes through by itself on the first day of the window, instead of pointing at the game's own screens. Free agents and new contracts: any day, and the Free agents list says so.
- Scenarios: a held press now offers "End the scenario and do it" on the bar; a scenario ends when Technical Area is closed, so it can no longer be left on by accident and swallow real presses.
- For development: tests/harness.py runs the Lua under LuaJIT 2.1 with a made-up game (python3 tests/harness.py).

## 0.42.2 (2026-11-28)
- Scenarios: the made-up messages now use the Inbox's own line breaks and headings; a louder note when a press is held back, saying to press End to do it for real.

## 0.42.1 (2026-11-28)
- Office: SINCE YOU WERE LAST HERE, the messages that arrived while Technical Area was closed, a dot by kind and a link each, until "Got it".
- A toast at the bottom right when a message arrives while Technical Area is open; a press opens it.
- Hover any of our players' names anywhere: his face, position, overall, form, and an injury if he has one.
- A thin band under the date for the time of year (frost, spring green, summer gold, autumn rust) with a dot for where the month stands.

## 0.42.0 (2026-11-28)
- Scenarios (Settings, for testing): 23 screens that take game time to come up, each one press away on made-up data over the real data: matchday, press conference, the board's objectives and the chairman's reply, an offer for one of ours, our offer, personal terms, a release clause, a renewal, an agent, a signing on his way, the welcome scene, the last week of the window, deadline day, the assistant's pay talks, the approval breakdown, match facts with real shots, the save window, champions, payments to come, transfer news, the dated messages, an injury. A bar at the top names it and steps through them; answers, offers and tactics changes are held back and never reach the game.
- Office: a strip under the club's name (the next match with its crest and the days to go, beating on the day; our place; the last five; arrivals; when the game last saved, which opens the save window); TO DO at the top of the left column (offers and talks to answer, the assistant, the board, the press, contracts ending within six months, the injured, the unread); THE SQUAD TODAY, a dot a man by form with crosses for the injured and planes for arrivals; the week ahead at the top of COMING UP with match crests and the deadline marked.
- Matchday: the way in is now on the NEXT MATCH panel, with the days to go, beating on the day itself. The matchday data no longer stays empty for the day when the fixture list was not ready yet.
- The BELIEVE sign sits beside the transfer window line instead of on it.

## 0.41.1 (2026-11-28)
- Fix: 0.41.0 did not load in the game (LuaJIT allows a function 60 outside variables; push_state went to 61). The league rounds are now called through a global. Every build is now compiled and tested under LuaJIT 2.1, the same Lua the game runs.
- New signings are marked injured in the game until they arrive (the transfer module's set_unavailable), never shorter than an injury they already have; refused during a match, it is tried again the next day.
- Easter eggs: the Konami code (up, up, down, down, left, right, left, right, B, A, on the keyboard or the D-pad) turns on Classic, the old blue and yellow menus, and adds it to the themes; a taped-up BELIEVE sign in our colours on the Office wall; search "Castolo" for his scouting report; messages on April Fools (and the morning after), Christmas and New Year; and now and then an under-21s intake brings a lad with the manager's surname.

## 0.41.0 (2026-11-28)
- Match facts: goals, yellow cards, second yellows and reds as flags on poles from their minute, home above and away below; a flag that would touch the one before goes up a level, nothing else moves; names shorten before they stack past three levels.
- World: real results and fixtures per league from the transfer module (v85): the last matchday with scorers under each side (A on a result: the match facts), the next matchday, and form in every table taken from the real results.
- New signings are in the squad at once but have to arrive: medical, paperwork (clearance or a work permit from abroad), travel; the same day for a local move, up to two weeks from far away. A plane beside his name in the squad, ON HIS WAY steps on his card, a red ring on the matchday eleven with a line naming who is not here yet, a message when he arrives, and a welcome scene the first time TA opens after it.
- Matchday: Back to the Office; their shape with the lines closer together (midfield nearer the attack, defence higher), our styles as two-sided switches in two columns, their place, record and goals as three tiles, the best elevens with crests; a player without a picture shows his shirt number.
- Approval breakdown: the switch across the top, the ring with one word for the mood, chips green or red by what they mean, nothing overlapping.
- Back from the Media page (and Matchday) goes to the page before.
- The date at the top right: hover it (or D-pad down on it) for 24 hours, the next match, a week or a month, with the next month on a line, our matches as crests on it and the match each jump would stop for. A click still opens the calendar.
- Release clause: a small gold-edged pill.
- An offer being set up keeps its figures when you leave the page and come back, until it is sent or answered.
- The assistant's pay rise is now talks: wage, years (the ones he wants marked), bonuses for the title, each cup, the board's target and a European place, a warmth bar against what he hopes for, three rounds of patience; bonuses paid at the end of the league.
- Wages follow the per week or per year setting everywhere: squad, card, deal page, staff, finances, transfers header.
- Saving: hold the left stick three seconds (or Settings) for the save window: when the game last saved and to which slot, every slot's age, a warning when days pass without the game saving, Move on a day (the game saves as days pass), and copies kept in Documents\FL27-backups\saves (by hand, and automatically whenever the game saves; the last twelve). TA never writes the save itself.
- Manager photos use club().coach_id for the CPU clubs; our own manager by managers\<name>.png.

## 0.40.0 (2026-11-28)
- Board and supporters approval open a breakdown (Office, dressing room, press, the boardroom mood bar): what moved it this season as bars either side of zero with the last 30 days as a tick, where things stand as chips, and the latest changes with their dates. Every change is now recorded with its cause.
- Building is paid over five to seven years (seven with a happy board, five with a doubtful one), or all at once by a switch in the boardroom. Payments to come: a row per debt with a block for each year left, the next one glowing as it nears, overdue in red; an unpaid instalment upsets the board after a month. More time and patience costs the supporters' goodwill.
- Agent fees (by age and quality) are paid when a player signs and booked as Agent fees. A fee paid in parts goes into the payments to come.
- Release clauses: Pay his release clause on the player card (greyed when the budget cannot reach it); the club cannot refuse, talks go straight to personal terms.
- Swap deals: a player of ours as part exchange in the club stage, valued by the other club, with what they still want in money.
- Deadline: the window pill shows the days left in the last week, turns amber, and beats on deadline day; deadline news in the inbox.
- World: Transfer news, the CPU clubs' moves newest first with crests, an arrow (dashed for loans) and the fee as a bar; filters for transfers or loans and our league; search applies. Form (last five, the latest ringed, scores on hover) in every league table. The last round of each league, worked out from the table.
- Match facts: one row of goal labels per side again, spread so none touch, each joined to its ball on the line by an elbow; names shorten, then fold into a hover, when a side scores many. With the Advanced Stats Server installed, the real shots and xG of the match: a shot map on one pitch and an xG race, the real rows marked.
- Manager photos: modules\technical_area\managers\<name>.png, or the game's coach_<id>.png when the id is known (from the game, or a fifth field in managers.txt).

## 0.39.0 (2026-11-28)
- The Game Plan no longer see-saws: the card has a fixed height from the page, and the rule is written beside panel_begin. Styles are full-width switches; faces scale with the pitch.
- Matchday, rebuilt: a hero in both clubs' colours with crests, shirts and a countdown ring; Go to the match runs the calendar to the match and stops before kick-off; our eleven with faces and styles, preset switch and a link to the game plan; their shape in their shirts; the keys (their best men, how they play, what the assistant would change, our form, the last result).
- New shirt drawing everywhere: one piece with angled sleeves, a V-neck collar band, cuffs and a hem in the trim colour, patterns inside, light and shade.
- The boardroom: ten requests (adds a club shop, a pre-season tour in June and July, ticket prices up or down, more time and patience). Stadium five stages at 10M to 50M, training five, youth facilities seven, shop five; paid from the transfer budget when approved, booked as building works, dearer to run; a stadium closes part of the ground for four months.
- Department costs 30% dearer. The budget plan sits first in Budgets and the plan. The transfer and wage budgets card is two tanks with an arrow, before and after, and a preview of where each stands.
- Player card: every move (offer, inquire, loan, shortlist, new contract, transfer list) on the Contract tab only. Our transfer list: a listed player draws far more offers, a price tag in our contracts, and he is not happy about it.
- Contract talks: Fringe role; Youngster only for players under 23; the signing-on fee no longer sits on the years row.
- A save loaded from before the last date TA saw: messages, talks and history, board answers and months from after today are removed.
- The transfer window as a pill, red or green. Manager details aligned under his name. Match facts scorers stack instead of overlapping. Months in the finance graph. Pages fade in; bars and rings grow in.
- Fixes: duplicate ids in the under 21 results; the ImGui id warning box is off for players.

## 0.38.0 (2026-11-28)
- Matchday page (Office): the next fixture with both crests, the shirts each side will wear (the away side changes when the colours clash), a countdown ring, their place and goals, both elevens, our last five; their shape in their shirts; their three best men; how they play as chips; links to the game plan, team talk, press and their club; the last result.
- The boardroom (Finances, fourth view): ask for transfer money, a bigger wage budget, a stadium expansion, a better training ground or better youth facilities, once a season each. The board answers in a few days; the mood, the accounts and what is already built decide. Stadium stages raise the gate, training stages cut setbacks, youth stages go to the regen module (alloc.txt, ctx.technical_area.alloc().youth_facilities).
- The academy panel on the Under 21s page: the academy budget, the youth facilities and what the next intake gains.
- kits_unmatched.txt lists every club met without a kit, with its team id, for kits_alias.txt. 17 more aliases.

## 0.37.0 (2026-11-27)
- Tactics is one card, The Game Plan: how we play on the left (styles, levels, instructions, set pieces, captain), a big pitch in the middle with our eleven at the chosen preset and phase, the bench and the rest on the right. Players mode picks and swaps men; Positions mode moves the spots (right stick, drag or arrows). Y switches mode, X the phase.
- Faces on the pitch stay clear: the place tag above the head, the armband beside it, the name and overall below as one plate.
- Finances in three views (Income and expenses, Budgets and the plan, Players and wages; LT/RT), so nothing needs a long scroll. The budget plan shows the revenue as one upright bar and a card per department with a curve of what the money buys. The season graph names the months.
- Explanations fold into a small i mark; hold the right stick (or F2) to open them all beside what they explain. Settings switch to show them as text again.
- Shirts take real kit colours and patterns from kits.txt (2026/27 home kits; a derived away kit where none is known), with kits_alias.txt for names the game spells differently.
- The club budget plan is published for other modules: ctx.technical_area.alloc() and modules\technical_area\alloc.txt.
- Offer a new contract moved to the Contract tab of the player card. The arrow no longer appears after the pointer fades. One slider at a time takes the right stick. Team of the week names our players.

## 0.36.0 (2026-11-27)
- Club budget plan (Finances): one bar shows where a year's revenue goes (wages, staff, academy, marketing, medical, facilities, and what is left for transfers). Sliders set each department from 0 to 10% of revenue; marketing lifts sponsor income and the supporters, medical makes setbacks rarer and early returns likelier, facilities lift the gate. The board confirms the plan by message.
- Real managers: managers.txt (name, year of birth, nationality, styles) shows age, country and style chips under the manager on club pages.
- Contracts: "The ink is still wet": no new talks within a year of signing unless he is unhappy or has improved a lot (Ask anyway costs patience and mood). Lifetime deals only for loyal players. Legends can still be bid for, say they want to stay, and selling one hurts.
- Performance clauses as chips: appearances, goals, assists, clean sheets, 15+ goals, 10+ assists, title, cup, loyalty, yearly rise.
- Bidding wars on players we are selling; a player kept from a bigger club can become unsettled and ask to leave. Inquire on any player card for a valuation.
- On loan panel; match facts show the scorers by the goal minutes.
- Settings: upper-case field labels. Inbox choices as pills. "Spending" is now "Expenses". The week digest says "level with" on ties; ratings use the game's scale.
- Fixes: the right stick, LT/RT and Y work again on every page (windows were read as inactive); sliders no longer steal the right stick under a hidden pointer; the free agent list no longer jumps; Transfers headers no longer overlap.

## 0.35.0 (2026-11-27)
- Free agent search on the Transfers page (position group, age, overall, name), with Talk on each row (transfer module v83 free_agents).
- Offers for our players: in a window, other clubs bid (about two a month), and clubs ask to borrow young players who are not playing. Accept, ask for more, or turn it down; a player turned away from a bigger club is upset. Loans in: Ask for a loan on any player card (fee and share of his wages). Sales and loans finish through the transfer module once it offers sell_from_user, loan_from_user and loan_to_user.
- Signing-on fees and appearance bonuses are paid out of Finances (fees, bonuses).
- Agents of key players with 18 months or less left ask for talks (Open contract talks from the message). Contract messages open renewal talks. Players signed for life are club legends: a gold laurel on the card, moods that recover, and no offers for them.
- News page: the stories as picture cards (Inbox, News page button).
- Scouted players from countries outside the game are made by the regen module (v1.33 create_player) and signed, with the nearest country the game knows.

## 0.34.0 (2026-11-27)
- Contracts from 1 to 10 years, or for life (to the end of his 35th year): each year past four is harder to sell, a lifetime deal pleases older players and puts off young ones, and a signed lifetime deal lifts his mood and the supporters'.
- Appearance bonuses, capped by club size; the best players expect one, more so at a big club.
- Release clauses weigh in: a low one (up to 1.5x value) pleases him, none or a huge one puts off an ambitious player. A face beside the clause shows how he takes it.
- Renewals show his view: mood, what he earns and asks, appearances and starts. Talks show what the whole contract costs. "Put his figures in" copies a counter-offer.
- New setting: how amounts are entered (slider, minus and plus, typed like 2.5m or 250k, or quick choices around what they want).
- Smaller slider knobs; labels no longer run into the controls; clipped names in the talk and contract lists.
- Shirts on the pitches take the club's colours (read from the crest), with a proper shirt shape; the World star is a real five-pointed star.
- The right stick keeps scrolling after the pointer fades.
- trophies\_list.txt lists this career's competitions and whether each has a trophy picture.

## 0.33.0 (2026-11-27)
- Transfers page rebuilt as talks: make an offer from any player card, or offer one of ours a new contract. The selling club answers in days (accept, counter or reject; three refusals and they end talks), then his agent (wage, years, signing-on fee, release clause, role promise). Free agents sign through the transfer module's sign_to_user; buying from clubs and renewals finish in the game's own screens until the transfer module offers buy_to_user and set_contract.
- Staff offers (scouts and assistant managers) are thought over for days or weeks before an answer.
- Shirt numbers on our players' cards, when the transfer module offers set_squad_number.
- Line-up: a player who joined during the day shows his overall and age at once; the squad is rechecked during the day; no empty "age" in tooltips; the position sits top left on every player; the armband has a C; the pitch is smaller.
- The right stick scrolls the nearest box that can scroll, everywhere (it no longer moves tactics players unless the cursor is on one).
- World: leagues and cups A to Z, with ours first, then followed countries and starred ones (star before each name).
- Elsewhere stories run to two paragraphs and only sometimes tie back to the club. Scene pictures can come in a bank: name.png, name_2.png ... name_9.png.
- Real trophy pictures from modules\technical_area\trophies\<id>.png replace the drawn cup on the shelf.

## 0.32.0 (2026-11-27)
- The team is picked on a pitch: the eleven stand where they play (face or overall, form as the ring, an amber tab when out of position, armband, injury cross), the bench and the reserves as cards. A then A swaps; drag and drop works with the pointer. Fixed: the line-up is read in the game's own order (the eleven no longer showed three keepers).
- Match facts for every result: our matches and cup ties between other clubs. Possession, expected goals, shots, passes, cards and the goals on a timeline, made up to fit the score.
- The board meeting is a conversation: argue the target down, raise it, or ask for money, and answer the chairman's reply.
- Scouts can go to countries without a league in the game. The players they find exist only in the report until approached (the regen module will create them once it can).
- Messages say much more: player events (who, form, next match, the staff's view), the transfer window (budget, wage room, thin areas, contracts; at the close, who came and went and what it cost), contracts running down, news from the city.
- Pictures above messages from modules\technical_area\scenes (prompts in the project).
- Team of the season and team of the week take the shape their best players suit (4-3-3, 4-4-2, 4-2-3-1, 3-5-2, diamond, 3-4-3).
- Scouts earn 15K to 60K a week; trips cost 250K to 1.5M.
- Cups we are in are highlighted instead of labelled. The pointer is smaller, flat, with a softer glow and no arrow.

## 0.31.0 (2026-11-27)
- Sim to date works whether Technical Area is open or not (the request used to wait until the app was opened again). The confirmation reads "Sim to 16 March, 2027" with the choices side by side.
- Tactics has its own page (the Tactics chip on the club banner): pick the starting eleven, the bench and who stays out. Club now comes before Squad.
- Finances: this month, this season or the last calendar year; amounts rounded to the thousand; a 5% administration fee on money moved between the transfer and wage budgets.
- Scouting: approaching new scouts sits under the reports; any position is the cheapest brief, a narrower age range costs more, our own country is priced at home rates. Final reports describe each player in full.
- Team of the season shows "so far" through the season.
- Inbox quotes hold only the person's own words; the board meeting scrolls; text that ran off the edge wraps.
- New setting: the left stick moves a red pointer, A clicks under it.
- The right stick no longer nudges whole pages sideways. League positions read as words, not "X of 20". Scouts' nationality matches their names.

## 0.30.0 (2026-11-26)
- Money reads as K, M and B (315K, 1.06B), in messages and objectives too.
- Finances: every headline figure leads somewhere; ring charts of income and spending; the season's running result with a projection to the summer; moving money between the transfer and wage budgets (with a confirmation); a financial fair play card (three-season result against UEFA's 60M, squad cost against 70%); the board's money from the budget module; the wage structure against market values.
- The board sometimes asks for a profit (always after a loss).
- Assistant manager: wages 20K-90K; abilities as coloured chips with a legend; "Adherence"; approached with an offer (wage and years) that he weighs against the club's standing, with counters and refusals; courses that improve him (and the odd slip); requests of his own (time off, a course, a raise, a fitness coach) answered from the Inbox; a relationship that, if it falls too low for long, ends with his resignation; handing him most of the job for months worries the board, who in the end talk to him about the manager's job; he puts the players we name into the team before each match through set_lineup (transfer module v79).
- Instructions for matches: several players, matches chosen with the right stick, every control reachable by controller.
- Scouts: approached with offers too; clubs in the top third may have four, the board can fund two more on request; trip costs now follow the country's prices, the position and age range of the brief, and the length (up to 1.5M).
- Inbox: words from people in a raised quote box; the assistant's requests answered with buttons; clear the read messages.
- Calendar: Y opens a confirmation with Straight to date, Stop at next match, or Cancel (and simulate or go to a match on match days); Technical Area opens again on the calendar when the days have run.
- Career: an Awards view (team of the week on a small pitch, manager of the month, Ballon d'Or podium, golden boot, managers of the year, team of the season and of the year); trophies drawn with the competition's own logo.
- Minifaces on every player card; without one, the crest and his number. League logos on World.
- Tactics: join the attack and captain across the full width; the club banner links to Finances; the date at the top opens the calendar; clearer youth setting.

## 0.29.0 (2026-11-26)
- New tabs: Finances (the game's budgets, wage bill and values; modelled income and spending by category, month by month, wages to revenue, most valuable players, seasons before) and Staff (assistant manager and scouting).
- Assistant manager: six abilities, adherence to orders, a monthly list of candidates; can take press conferences, player talks, squad meetings and the scouts; small weekly boosts; match instructions ("play him in the next three") with reminders and reports.
- Scouting: drawn stars, two abilities (current, potential) and a home region per scout, wages 10-25K a week, six candidates a month, a hello in the scout's own words; briefs by country, position, focus (first team, prospects, bargains), 4/8/12 weeks and age; trips run through six stages with a first word home, and cost travel plus a daily rate.
- Calendar: always one screen at the normal text size with compact match cards, every day selectable, header aligned; sim to a day, simulate a match or go to it through ML_FastForward.
- World: the right stick scrolls sideways anywhere, a full-screen view (View button), the league's clubs behind its table.
- Settings redesigned in cards; the Boot Room at the top in gold (BOOTROOM typed, or LT+RT+LB+RB held for three seconds), PlayStation button names, minifaces as player pictures.
- Tactics: join the attack and captain in a tidy card with a legend; the captain picker recognises transfer module v78.
- Injury setbacks and early returns, keepers' clean sheets from our results, the chairman's season review, a Career page with the trophy cabinet, a celebration on the Hub.
- Player talk: the line explaining each message is gone; a promise of minutes can go straight to the assistant's instructions.
- README restored (0.26.0 had emptied it).

## 0.28.0 (2026-11-26)
- Player talks: the preview comes first, "Message" replaces "Answer", clearer buttons (Promise more minutes / our backing, Explain my thinking, Demand more effort, Hear him out), one natural sentence for every tone and message, and real effects: a talk that lands lifts his form, one that goes badly drops it and brings him closer to going public.
- Message text no longer leaves an empty gap above the answers.
- Board meeting messages show the board room.
- Calendar always fits one screen (text shrinks in six-week months).
- Scouting: named scouts with a 1 to 5 star rating, sent to a country; how many the club may employ depends on its size (1 to 3), with a chance of the board funding one more; monthly candidates to hire, release a scout; age chosen on a slider moved with the right stick; better scouts are quicker, find more and judge ratings truly.
- World: leagues and cup competitions as collapsible lists, knockout stages as a bracket (or a list), a wider centre column.
- Tactics pitch: an arrow on whoever joins the attack, a yellow captain's armband, and a captain picker (needs transfer module v78).
- Hidden zone: LT+RT+LB+RB held for a second, or B-O-O-T typed; new switches (next-day scout reports, injuries healed overnight) and budget buttons through the budget module.

## 0.27.0 (2026-11-26)
- Scouting page: send up to three scouts to a league (position, age), reports after one to two weeks, a shortlist (also from any player card).
- Board meeting answers: agree, argue for a lower target (costs patience, ambition and budget), or raise the bar.
- Squad portrait cards (drawn faces or crest), title band in the top tabs layout, tactics pitch markers (circles, shirts, squares).
- Join the attack by position as well as by player; choices follow the player or the position when the eleven changes.
- Player talks: the five tones of the team talk, with a preview of what is said.
- Media: an answer's cost is shown after it is given. Inbox: Y marks a section read or unread.
- Controller: the cursor stays on the page after a page change; no sideways jump in wide tables.
- A hidden settings area.

## 0.26.0 (2026-11-26)
- Tactics: choose the three players who join the attack (needs the transfers module v77).
- Media: press calls only before derbies and cup ties, after heavy results, and about weekly; deeper questions built on the season; the reporter answers back; every tone has a cost as well as a gain; a confident promise is remembered when the result comes in.
- Player talks: a fourth answer (ask what he needs), a warm or firm voice, fuller requests, and he remembers how we answered last time.
- Injury reports say what the absence means for the eleven and the bench; no percentages.
- Real-life rivalries: derbies are recognised in match reports and by the press.
- News from outside football now and then; an easter egg for one particular midfielder.
- Board objective tiles lead to their pages; match preview reads as paragraphs.

## 0.25.0 (2026-11-26)
- Player talks: an unhappy player asks to see the manager; answer with a promise, an explanation or a challenge. A promise of football is checked four weeks later.
- Media page: a press conference a day, three questions, three tones; it moves board and supporter confidence, which now follow different things (the table against the target; results).
- Match ratings are spread out the way real ratings are (the game bunches them near the middle).
- Hub: one-sentence news, a ticker of recent items only, the header on one line. Window 95% by 92.5%.
- Installer: `install.bat` / `install.ps1`.

## 0.24.0 (2026-11-26)
- Club page reordered: the club at a glance, money, the club's shape beside the board objectives (a tile per objective, coloured by where it stands), wages and contracts, then tactics.
- The board's league target reads as a place ("3rd in the league") and is compared with where we are.
- Key notes for injured players say what they are doing while out.
- The match preview's advice is headed "Proposed game plan".

## 0.23.0 (2026-11-26)
- News desk on the Hub: rotating stories with a ticker; right stick changes story.
- Board meeting a week or two into the season with objectives (league, cups, finances, youth, supporters, one wish), shown on the Club page with their state.
- Club page: wage meter, top earners, contracts ending.
- Inbox: clear "to do" with quick buttons; varied injury reports.
- Dressing room: finer moods, twelve more personalities, personal key notes.
- Player card: right stick left / right changes tab. Percentile colour bands.
- HDR screens (since 0.22.0), own direction rule for the controller (since 0.20.0), sidebar shell (since 0.19.0).

Earlier versions were not published.
