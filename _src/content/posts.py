# Short posts — game-of-the-week breakdowns, blog entries, guest pieces.
#
# Newest first. Every field is yours to write; nothing here is generated.
#
#   slug    url segment, lives at /posts/<slug>
#   kind    the eyebrow above the title, e.g. "Game of the Week", "Notebook"
#   title   the headline
#   sub     optional dek, one line under the headline
#   author  byline — set this for guest writers
#   date    whatever dateline you want: "Week 3", "Week 3 · 2026", "November 2026"
#   teams   optional ("slug", "slug") from teams.py — draws the matchup strip
#           and colors the post with both clubs. NFL only; leave it off for a
#           college game or anything else the 32 palettes don't cover.
#   body    list of paragraphs. Use &rsquo; for apostrophes, <em>..</em> for italics.
#
# Example of the shape (delete the quotes and fill it in):
#
# dict(
#     slug="week-1-lions-bears",
#     kind="Game of the Week",
#     title="...",
#     sub="...",
#     author="Adam Long",
#     date="Week 1",
#     teams=("lions", "bears"),
#     body=["First paragraph.", "Second paragraph."],
# ),

POSTS = [
    dict(
        slug="state-of-the-football-week-16",
        kind="State of the Football",
        title="State of the Football",
        sub="Week 16",
        author="Adam Long",
        date="Week 16",
        card_band=730,
        body=[
            {"img": [("glenn-week-16.jpg", "Aaron Glenn addressing the Jets in the locker room after beating New England", "50% 38%")]},

            "Season&rsquo;s greetings everyone! Apologies for last "
            "week&rsquo;s hiatus, we have been busy with family and friends "
            "here at 3rd &amp; Long. Let&rsquo;s jump into a very exciting "
            "week of action as we draw ever nearer to the postseason.",

            "Week 16 kicked off on Christmas Eve, a grudge match between "
            "the Texans and Eagles. Houston ended up getting the win late "
            "in the fourth quarter on a CJ Stroud pass to Texan newcomer WR "
            "Marvin Harrison Jr. MHJ has been a welcome addition to the "
            "receiving corps in Houston, joining WR Nico Collins and WR "
            "Tank Dell as Stroud&rsquo;s primary targets. All that being "
            "said, this game had zero real implications as both teams were "
            "eliminated from contention before opening kickoff.",

            "Christmas Day saw three fantastic matchups, starting off with "
            "the Chicago Bears beating their hated rival Green Bay Packers "
            "at home at Soldier Field. Bears QB Caleb Williams did enough "
            "to command his team to victory, leaning on a powerful run game "
            "and taking advantage of opportunities against Green "
            "Bay&rsquo;s beleaguered defense. Packers&rsquo; QB Jordan Love "
            "was admirable, throwing touchdown passes to WRs Matthew Golden "
            "and Sabion Williams, but ultimately was not able to do enough "
            "to propel the Green and Gold&rsquo;s offense to victory. "
            "Chicago improves to 12-3, one game back of the #1 seed in the "
            "NFC, and the Packers playoff chances have cratered at 8-7.",

            "Next up was a potential AFC Championship preview between two "
            "of the hottest teams in football, the Buffalo Bills and the "
            "Denver Broncos. Despite their seeming inability to lose "
            "one-score games (Denver had won 18 straight games of such a "
            "margin, the longest streak in league history), the Bills "
            "emerged victorious by a score of 24-20. Buffalo QB Josh Allen "
            "has stormed back into MVP talks after a shaky middle of his "
            "campaign, and has this team trending in the right direction. "
            "With this win, Buffalo establishes themselves as the best team "
            "in the conference and has a better chance to win the Super "
            "Bowl this year than at any other point in the Allen Era.",

            "Finally, Christmas concluded with another marquee matchup "
            "between NFC West rivals Seahawks and Rams. Essentially a "
            "win-and-in game, Seattle throttled the kneecapped Ram offense "
            "by way of their league-leading defense, and got enough "
            "mistake-free football from their QB Sam Darnold to emerge "
            "victorious. Seattle improves to 10-5 and once again looks like "
            "the team we saw dominate opponents en route to winning the "
            "championship in 2025. WR Jaxon Smith-Njigba needs 266 more "
            "yards to get to 2000 receiving yards on the year, an "
            "unfathomable mark that would likely earn JSN his "
            "second-straight Offensive Player of the Year trophy. For the "
            "Rams, the season will end prematurely, especially considering "
            "the lofty aspirations that they had in August. This has quite "
            "simply been one of the most disappointing campaigns by any NFL "
            "team all season.",

            "The Bengals met with the Colts on Saturday, a game that "
            "finally saw a return to form for their offense who put up 41 "
            "points against a Colts team that has solidified their status "
            "as a league bottom-dweller after looking frisky for a minute "
            "there. The Bengals defense had QB Anthony Richardson Sr. in "
            "hell, who threw four interceptions and gave his team no chance "
            "to beat a superior opponent. As disappointing as it is for "
            "Colts fans after his up and down career looked to be turning a "
            "corner as of late, Richardson is not the answer in Indy. "
            "Cincinnati gets a much-needed win that should in all "
            "likelihood punch their first ticket to the postseason since "
            "2022.",

            "Saturday night pitted the Commanders against the Vikings, "
            "which ended much closer than many of us expected. As a "
            "Commanders fan, our loss against the hapless Falcons last week "
            "put the nail in the coffin for our postseason aspirations, at "
            "least in my head. However, these Commanders may be the most "
            "confusing team of all time. Washington got a close win against "
            "Minnesota in Week 16, and have beaten the following teams this "
            "season: Seahawks (playoff team), Bengals (playoff team), "
            "Vikings (playoff team), and Giants (likely playoff team). "
            "Consider their losses: Falcons (four wins), Titans (three "
            "wins), Eagles (four wins), and Colts (four wins). Just a "
            "baffling season for Washington, who now actually have a "
            "fighting chance to reach the postseason if they can knock off "
            "the Jaguars next week.",

            "An AFC North clash followed, a chilly battle between the "
            "Browns and Ravens. Baltimore QB Jacoby Brissett earned his "
            "first win as a Raven as he led his team to an overtime "
            "victory, knocking off the Browns and putting Cleveland&rsquo;s "
            "playoff hopes in jeopardy. The Ravens were able to get their "
            "first win in seven attempts by way of their power run game, and "
            "despite being the Ravens, were able to successfully protect a "
            "double-digit fourth quarter lead. The Browns need to win out "
            "against the Colts and Bengals to have a shot at any February "
            "festivities.",

            "Down in Atlanta, the Falcons plummeted back to earth following "
            "their stunning victory over the Washington Commanders. They "
            "were beaten resoundingly by a frisky Tampa Bay team, who got a "
            "feel-good victory of 26-9. QB Baker Mayfield was extremely "
            "impressive early, completing his first 13 straight passing "
            "attempts, and the Bucs rode Mayfield&rsquo;s efficient "
            "performance as well as a strong start from RB Sean Tucker to "
            "victory. I&rsquo;m confounded by the Falcons decision to start "
            "QB Daniel Jones in this game after the performance of Andy "
            "Dalton last week. Obviously, both of these teams have been "
            "eliminated from playoff contention, but this is still the NFL, "
            "where players put their bodies on the line to fight for wins "
            "each and every week. Nobody is realistically trying to lose "
            "games (Dolphins notwithstanding), which makes the decision to "
            "switch to Jones so befuddling. Daniel Jones was abhorrent on "
            "Sunday, and the Falcons will enter the murky 2027 offseason "
            "waters in hell.",

            "Moving right along to Saints/Cardinals. You excited for this "
            "one? Me neither. The Saints did show signs of life in this "
            "game, beating the absolute piss out of Arizona by a score of "
            "41-16. Backup QB Spencer Rattler was surprisingly explosive, "
            "throwing for nearly 300 yards and three scores without an "
            "interception. Cardinals QB Carson Beck played as "
            "Rattler&rsquo;s inversion, throwing three picks and completing "
            "less than half of his passing attempts. These Cardinals look "
            "like they have less fight in them than any team in football "
            "right now, and must once again go back to the drawing board as "
            "it relates to the quarterback position. Welcome to Glendale, "
            "Darian Mensah!",

            "The Panthers and Steelers met in Pittsburgh, a game that was a "
            "lot more lopsided than the scoreboard may have indicated. "
            "Carolina won 16-6, but held Pittsburgh scoreless until the "
            "fourth quarter. The Panthers were propelled to victory by "
            "their All Pro RB Chuba Hubbard, who amassed yet another 100+ "
            "yard game, and WR Tet McMillan, who eclipsed the century mark "
            "as well. The bigger story for Carolina was their suffocating "
            "defense, who capitalized on the opportunity to play against a "
            "young quarterback making his first career start. Steelers QB "
            "Will (or Phil, depending on who you ask) Howard threw four "
            "interceptions and completed 38% of his passes. Not ideal. "
            "Pittsburgh finds themselves in real danger of missing out on "
            "the postseason after a stellar start to the year. Maybe "
            "Rodgers was right?",

            "In what was the funniest result of the week, the New York Jets "
            "defeated the New England Patriots 34-0. Yep, no typos in that "
            "sentence. After an injury to QB Geno Smith, Jets backup QB "
            "Cade Klubnik entered the game and dropped his nuts on the "
            "table for the ensuing three quarters. This was a &ldquo;burn "
            "the tape&rdquo; day for New England in every aspect of the "
            "phrase. NYJ HC Aaron Glenn thoroughly outcoached his "
            "counterpart Mike Vrabel in every phase of the game, and the "
            "Patriots had zero answers for a Jets team that actually looks "
            "kind of good lately? Glenn should remain coach of the Jets for "
            "the next decade purely based on his decision in this game to "
            "run a fake punt on 4th and 1 up 31 points on a division rival.",

            "The Chargers and Dolphins met in South Florida on Sunday, a "
            "matchup between two AFC powerhouses with real stakes on the "
            "table. The Chargers won the game but lost the war, improving "
            "to three wins while the Dolphins held onto their one. This "
            "result all but cemented Miami&rsquo;s position at the top of "
            "the draft order for next year, where they will have the "
            "opportunity to select Jeremiah Smith, but will likely select a "
            "quarterback instead. With the Chargers winning, their draft "
            "spot falls from second to third, which will result in them "
            "missing out on Smith who has essentially already been selected "
            "at the second spot. Congratulations to the Tennessee Titans "
            "for winning this game.",

            "Speaking of the Titans, they put up a fight against the "
            "Raiders but fell short, which is exactly what you want if you "
            "are a fan in Nashville. Not to rehash the above paragraph, but "
            "this loss should ensure that Mr. Smith Goes to Nashville in "
            "the offseason, which should catapult Cam Ward to superstardom. "
            "For Vegas, another solid showing from their first overall "
            "pick, QB Fernando Mendoza. He is just a fun player to watch "
            "and makes this Raiders team very easy to root for. Hopefully "
            "Vegas&rsquo; front office can put together some pieces on "
            "defense in the offseason to help turn the Raiders into "
            "contenders in the future.",

            "The most surprising result of the week in my opinion was the "
            "Chiefs&rsquo; double-digit win over the San Francisco 49ers. "
            "I&rsquo;ve spent the majority of the last month or so giving "
            "the 49ers a ton of credit for being the best team in football, "
            "and lambasting the Chiefs&rsquo; lack of any sort of ability "
            "to produce offensively. I don&rsquo;t really think this game "
            "means much in the grand scheme, as the 49ers are still "
            "probably the best team in football and the Chiefs will always "
            "be the Chiefs when they have #15 on the field. That being "
            "said, I will sentence San Francisco to the #2 spot in my power "
            "rankings based on this performance. If the 49ers win every "
            "game in the NFC playoffs by 50 points to get to the Super Bowl "
            "and have to face Kansas City, I will pick the Chiefs without "
            "hesitation. Mahomes owns Kyle Shanahan, there is simply no way "
            "around it.",

            "Sunday night pitted the Cowboys against the Jaguars, this game "
            "played out almost exactly as I expected. Dallas&rsquo; offense "
            "played well enough to earn them a win, but they were hamstrung "
            "by their hilariously bad defense and atrocious coaching staff. "
            "Nothing else to say about the Cowboys that I haven&rsquo;t "
            "already said, I&rsquo;ve used all the negative adjectives I "
            "know so far this season. For Jacksonville, 11 wins is 11 wins, "
            "even if it hasn&rsquo;t been pretty lately. This is still a "
            "very good team, and will have a real shot to make it to the "
            "Super Bowl if they can get past Buffalo in an otherwise weak "
            "AFC.",

            "Finally, the last game of our very busy week was a matchup "
            "between two NFC playoff teams, the Lions and Giants. Detroit "
            "jumped out to a 14-0 lead before halftime, on scoring plays "
            "from RB Jahmyr Gibbs and, oh, look at that. RB Jahmyr Gibbs. "
            "Gibbs now "
            "has 23 total touchdowns on the year and is the main reason "
            "that Detroit finds themselves with a 12-3 record and a very "
            "good chance to make it deep into the playoffs. The Giants "
            "stumbling here against a great opponent shouldn&rsquo;t really "
            "cost them, as they have essentially already punched their "
            "playoff ticket. They need a multitude of things to go wrong in "
            "weeks 17 and 18 for them to miss out on the knockout "
            "rounds&hellip; I for one have my fingers crossed.",

            "Thanks for tuning in for another edition of State of the "
            "Football, folks. See you next week!",
        ],
    ),
    dict(
        slug="rookie-radar-cade-klubnik",
        kind="Rookie Radar",
        title="Cade Klubnik, QB, New York Jets",
        author="Noah Labao",
        date="Week 16",
        team="jets",
        body=[
            {"img": [("klubnik-week-16.jpg", "Cade Klubnik rolling out to throw against the Patriots at MetLife Stadium", "40% 30%")]},

            "Geno Smith left in the first quarter with a knee injury. That "
            "put a fourth-round rookie in his third NFL appearance in "
            "charge of the offense against a division rival. For a moment, "
            "it looked like it might be a long afternoon at MetLife "
            "Stadium.",

            "It wasn&rsquo;t. Cade Klubnik completed 18 of 27 passes for "
            "260 yards and two touchdowns, both to Garrett Wilson. He "
            "didn&rsquo;t throw an interception, and he finished with a "
            "122.5 passer rating. The Jets led 17-0 at halftime, their "
            "biggest halftime lead over New England since 1999, and won "
            "34-0. New York outgained the Patriots 450 to 97, the biggest "
            "yardage gap by any team in a game this season.",

            "## College Bio: Clemson Tigers (2022 to 2025)",

            "Clemson signed Klubnik as a five-star recruit and he arrived "
            "young, still 17 according to the Jets&rsquo; front office. As "
            "a freshman backup he was named MVP of the 2022 ACC "
            "Championship Game, then took over as the full-time starter. He "
            "led the Tigers to the College Football Playoff in 2024 and "
            "finished his career 26-14 as a starter, the fifth Clemson "
            "quarterback to start 40 games. His final season didn&rsquo;t "
            "help his draft stock: 2,943 yards, 16 touchdowns and six "
            "interceptions as Clemson started 3-5 before winning its last "
            "four games. The Jets were still interested enough to trade up "
            "for him at No. 110.",

            "## High School Recruiting Profile: Westlake HS (Austin, TX)",

            "Westlake has a long quarterback history. Drew Brees went "
            "there. So did Nick Foles. Klubnik broke both of their school "
            "records, with 7,426 passing yards and 86 touchdown passes, and "
            "he led Westlake to three straight state championships from "
            "2019 to 2021. The Jets have pointed out that he went 30-0 as a "
            "starter in high school.",

            "He&rsquo;s listed at 6-foot-2 and 207 pounds.",

            "## Scheme Fit: Why He Works in New York",

            "The Jets don&rsquo;t need Klubnik to be a savior. They need a "
            "quarterback who can keep the offense on schedule while the "
            "defense, led by fellow rookie David Bailey, controls the game. "
            "That&rsquo;s what happened against New England. He made quick "
            "decisions, stayed away from bad throws, and kept getting the "
            "ball to Wilson, who had seven catches for 126 yards. With "
            "Smith&rsquo;s status unclear and the Jets having won four of "
            "five, the rookie may get more snaps soon.",

            "## Similarity Comp: Nick Foles",

            "Fittingly, the comparison is a Westlake graduate. Nick Foles "
            "built his career as the backup who was ready when called on, "
            "most memorably when he took over for an injured starter and "
            "led Philadelphia to a Super Bowl title. Klubnik&rsquo;s first "
            "meaningful action came the same way: an injury, a short warmup "
            "and a calm performance. He&rsquo;s a long way from a Super "
            "Bowl, but on Sunday he was the quarterback the Jets needed.",

            "## On The Radar",

            "Who else stood out among the rookies in Week 16:",

            ["Caleb Douglas, WR, Miami Dolphins &mdash; Week 16: 8 catches "
            "for 180 yards, including a 71-yard catch-and-run, in a 22-20 "
            "loss to the Chargers. That set Miami&rsquo;s single-game "
            "record for a rookie receiver. He was our Week 1 watchlist "
            "pick.",
             "David Bailey, EDGE, New York Jets &mdash; Week 16: played "
            "through a hamstring injury while chasing Jevon Kearse&rsquo;s "
            "rookie sack record of 14.5. He entered the game with 13, "
            "needing two to break it, and came up short.",
             "Gabe Jacas, LB, New England Patriots &mdash; Week 16: started "
            "the week with 5.5 sacks, 14 quarterback hits and an "
            "interception. He&rsquo;s the only rookie with at least five "
            "sacks and an interception, but he was on the losing end of the "
            "shutout."],
        ],
    ),
    dict(
        slug="rookie-radar-fernando-mendoza",
        kind="Rookie Radar",
        title="Fernando Mendoza, QB, Las Vegas Raiders",
        author="Noah Labao",
        date="Week 15",
        team="raiders",
        body=[
            {"img": [("mendoza-week-15.jpg", "Fernando Mendoza hurdling a diving Broncos defender in Las Vegas", "48% 30%")]},

            "What went right: 17 of 24 passing for 224 yards and two "
            "touchdowns. Four carries for 70 yards, including a 56-yard "
            "touchdown run, the third-longest rushing touchdown by a rookie "
            "quarterback in NFL history. In all, 294 yards and three "
            "touchdowns, and a fourth-quarter lead over Denver.",

            "What went wrong: one interception, and a 30-24 lead that "
            "didn&rsquo;t hold. The Broncos won 31-30.",

            "That split is what Fernando Mendoza&rsquo;s rookie year has "
            "looked like. The No. 1 overall pick took a beating early in "
            "the season and won his first game only in Week 12. In this "
            "rematch with Denver, though, he looked like the player the "
            "Raiders thought they were drafting. He was efficient as a "
            "passer, dangerous as a runner and calm enough to put his team "
            "ahead late. He was nominated for Pepsi Rookie of the Week. The "
            "award went to Sonny Styles for the second week in a row.",

            "## College Bio: California (2022 to 2024), Indiana (2025)",

            "Mendoza&rsquo;s college career is an example of how much a "
            "transfer can change things. He redshirted at Cal in 2022, "
            "played the next two seasons in Berkeley, and then transferred "
            "to Indiana. In Bloomington he became the best player in the "
            "country. He threw for 3,535 yards and 41 touchdowns in 2025, "
            "won Indiana&rsquo;s first Heisman Trophy, and led a 16-0 team "
            "to the national championship with a win over Miami in his "
            "hometown. Las Vegas took him first overall.",

            "## High School Recruiting Profile: Christopher Columbus HS "
            "(Miami, FL)",

            "Big schools didn&rsquo;t see a future Heisman winner. His "
            "original college commitment was to Yale, and only later did he "
            "sign with Cal. As a senior at Christopher Columbus he led the "
            "Explorers to an 11-3 record and the Class 8A state semifinals, "
            "and he finished his high school career with 2,222 passing "
            "yards and 29 touchdowns. That&rsquo;s solid production, not "
            "the kind that gets a quarterback mentioned as a future No. 1 "
            "pick.",

            "## Scheme Fit: Why He Works in Las Vegas",

            "The Raiders&rsquo; offense has had to protect a rookie "
            "quarterback who has been sacked far too often, including six "
            "times in his first win. The answer has been to keep him on "
            "schedule with quick, efficient throws, and Denver showed what "
            "happens when he adds his legs to that. The 56-yard run turned "
            "a broken play into points, and his completion rate stayed "
            "above 70 percent. A young secondary is helping too. Fellow "
            "rookies Jermod McCoy, Hezekiah Masses and Treydan Stukes have "
            "combined for eight interceptions, and McCoy had two of them "
            "against Denver.",

            "## Similarity Comp: Jameis Winston",

            "Jameis Winston is the last quarterback before Mendoza to "
            "collect the full set: a Heisman Trophy, a national "
            "championship and the No. 1 overall pick. He did it at Florida "
            "State in 2013, becoming the youngest Heisman winner ever, and "
            "Tampa Bay drafted him first in 2015. His rookie season showed "
            "both sides of his game. He set several Buccaneers rookie "
            "records and made the Pro Bowl, and he also took risks that "
            "sometimes cost him. Mendoza&rsquo;s season against Denver had "
            "the same mix: a 56-yard touchdown run, a fourth-quarter lead "
            "and one interception in a one-point loss. If he can keep the "
            "big plays and cut down on the costly ones, he&rsquo;ll have a "
            "better shot at a long run as a starter than Winston got.",

            "## On The Radar",

            "The other rookies who stood out in Week 15:",

            ["Sonny Styles, LB, Washington Commanders &mdash; Week 15: our "
            "Week 14 headliner won Rookie of the Week again with 20 "
            "tackles, two tackles for loss, and a fumble return of 57 yards "
            "for a touchdown in a 22-21 loss to Atlanta.",
             "Zachariah Branch, WR, Atlanta Falcons &mdash; Week 15: 3 "
            "catches for 81 yards and his first career touchdown in the "
            "same game, with Drake London out of the lineup.",
             "Arvell Reese, LB, New York Giants &mdash; Week 15: our Week 9 "
            "headliner earned another Rookie of the Week nomination."],
        ],
    ),
    dict(
        slug="rookie-radar-sonny-styles",
        kind="Rookie Radar",
        title="Sonny Styles, LB, Washington Commanders",
        author="Noah Labao",
        date="Week 14",
        team="commanders",
        body=[
            {"img": [("styles-week-14.jpg", "Sonny Styles running back an interception in a Washington home jersey", "62% 35%")]},

            "Sonny Styles grew up with an NFL linebacker at the dinner "
            "table. His father, Lorenzo Styles, played the position in the "
            "league, and in Week 14 the son gave Washington the kind of "
            "game his dad would have recognized. Eight tackles, a tackle "
            "for loss, two passes defensed and an interception he returned "
            "33 yards, the most interception return yardage by any player "
            "that week. The Commanders needed every bit of it to beat "
            "Houston 22-19 in overtime. The league named him NFC Defensive "
            "Player of the Week, and fans followed by voting him Pepsi "
            "Rookie of the Week.",

            "## College Bio: Ohio State Buckeyes (2022 to 2025)",

            "Styles came to Columbus as a safety and left as one of the "
            "best linebackers in the country. The move made sense once you "
            "saw him: a 6-foot-4 defensive back who kept getting bigger "
            "without losing his speed. He was part of the 2024 national "
            "championship team and finished his final season with 85 "
            "tackles. Scouts came away most impressed by how rarely he "
            "whiffed, just two missed tackles in 2025 by one count. "
            "Washington made him the No. 7 overall pick.",

            "## High School Recruiting Profile: Pickerington Central HS "
            "(Pickerington, OH)",

            "There was nothing under-the-radar about this one. When he "
            "committed to Ohio State, ESPN had him as the No. 9 prospect in "
            "the country, the top safety in his class and the No. 1 recruit "
            "in Ohio. He finished his prep career at Pickerington Central "
            "with 88 tackles and six interceptions. His older brother, "
            "Lorenzo Styles Jr., also played defensive back.",

            "## Scheme Fit: Why He Works in Washington",

            "A safety&rsquo;s instincts in a linebacker&rsquo;s body is "
            "exactly what a modern defense wants in the middle of the "
            "field, and Washington has leaned on it from Week 1. Through 13 "
            "games he had already piled up 110 tackles, six tackles for "
            "loss, two interceptions and eight passes defensed. Those "
            "numbers cover every job a linebacker has: stopping the run, "
            "getting into the backfield and covering tight ends and running "
            "backs. Washington&rsquo;s playoff hopes are slim, but its "
            "defense has a centerpiece for the next decade.",

            "## Similarity Comp: Fred Warner",

            "San Francisco&rsquo;s Fred Warner changed how teams think "
            "about the position. He played a hybrid safety-linebacker role "
            "in college and turned that range into a career as the "
            "league&rsquo;s model coverage linebacker. Styles took a "
            "similar path, starting at safety and growing into the second "
            "level, and he plays with the same comfort in space. Warner "
            "made the role look effortless. Styles is already making it "
            "look normal.",

            "## On The Radar",

            "Three other rookies who stood out in Week 14:",

            ["Ted Hurst III, WR, Tampa Bay Buccaneers &mdash; Week 14: "
            "career highs across the board with 6 catches for 75 yards and "
            "two touchdowns in a 33-32 win at Baltimore.",
             "Kaelon Black, RB, San Francisco 49ers &mdash; Week 14: 6 "
            "carries for 54 yards and a touchdown in a 27-12 win over the "
            "Rams. He was our Week 1 watchlist pick and is still producing "
            "in a reserve role.",
             "Carnell Tate, WR, Tennessee Titans &mdash; Week 14: another "
            "Pepsi Rookie of the Week nomination for our Week 4 "
            "headliner."],
        ],
    ),
    dict(
        slug="bake-or-shake-week-14",
        kind="Bake or Shake",
        title="Bake or Shake",
        author="Nate Kjormoe",
        date="Week 14",
        team="buccaneers",
        card_band=830,
        body=[
            {"img": [("mayfield-week-14.jpg", "Baker Mayfield celebrating with both arms raised in a red Buccaneers jersey", "48% 25%")]},

            "High tidy, Christ almighty, who the hell is he?",

            "He&rsquo;s goddamn, bing bam, Baker Fucking Mayfield!!!!",

            "For weeks I&rsquo;ve been praying, lighting that Baker Mayfield "
            "candle, and just hoping for a true-to-form dominant "
            "performance from Baker Mayfield. And folks, I got myself that "
            "game in Week 14.",

            "Fucking finally!",

            "The Baker Mayfield-led Buccaneers went into Baltimore this "
            "past Sunday and made a statement for the ages! Continuing the "
            "Ravens&rsquo; abysmal losing streak, stacking on loss number 8 "
            "this past week. And they did it on the mighty shoulders of Mr. "
            "Mayfield himself.",

            "This game wasn&rsquo;t a 0-completion BAKE, it wasn&rsquo;t a "
            "run-first win with Baker as the supporting cast BAKE. It was "
            "1000%, no questions asked, the truest and sweetest BAKE from "
            "the man himself I ever did see. And no one can take that away "
            "from me&hellip; I mean Baker.",

            "Baker&rsquo;s stat line for this game was nothing less than "
            "incredible. Baker completed 35/47 passes at a 74.5% completion "
            "percentage, for 306 total yards and 4 touchdown passes! "
            "That&rsquo;s a 119.6 passer rating, which ranked 7th for Week "
            "14 out of 30 starting QBs.",

            "But who&rsquo;s counting? ME! I&rsquo;m fucking counting!",

            "Now, the stats do really jump off the page when reading them. "
            "But they don&rsquo;t even compare to how Baker jumped off the "
            "screen watching him live. These are the types of games that "
            "made me fall in love with the gridiron hero. He was, shall I "
            "say&hellip; Electric!",

            "Although Baker did take 6 sacks in the game, he was pressured "
            "a total of 16 times, managing to avoid being sacked on 10 of "
            "those occasions. My boy was scrambling like Sunday morning "
            "eggs at your local Denny&rsquo;s. And the most impressive "
            "escape came in the second quarter with the Buccaneers trailing "
            "by 9. 2nd &amp; goal, big man Roquan Smith came barreling down "
            "on Baker and wrapped his grubby hands around Baker&rsquo;s "
            "leg, and took him awkwardly to the ground for another "
            "sack&hellip;",

            "HA HA HA, you fucking thought, Roquan!",

            "As Baker was being pulled to the ground, he made a play that "
            "if it wasn&rsquo;t coming from him, I wouldn&rsquo;t have "
            "believed really happened. Roquan Smith had ahold of "
            "Baker&rsquo;s lower leg around the 16-yard line. While falling "
            "backward, with his leg fully engulfed, Baker managed to "
            "deliver a piss missile to Ted Hurst.",

            "Well, it was more of a lob if I&rsquo;m being honest. But it "
            "didn&rsquo;t matter because Ted Hurst straight Mossed Kyle "
            "Hamilton, coming down with both feet inbounds for the "
            "touchdown! Bringing the score to 9-7 and keeping the Bucs in "
            "the game.",

            "Now, this play was impressive, damn impressive. But the most "
            "impressive play came with 7 seconds left on the clock, when "
            "Baker accomplished the impossible. For the first time in "
            "franchise history, Baker threw a game-winning touchdown with "
            "no time remaining in regulation.",

            "Baker did THAT! Not Tom Brady, greatest of all time. Not Brad "
            "Johnson, first Super Bowl-winning QB in franchise history. And "
            "certainly not Jameis Winston, most quotable QB to ever play "
            "the game. Nope, it was Baker Mayfield!",

            "The play itself is the perfect reflection of Baker&rsquo;s "
            "career. From the start, there was adversity, but Baker "
            "perseveres and overcomes, always. The pocket collapsed faster "
            "than a homecoming queen&rsquo;s self-esteem after getting "
            "stood up at the dance. Forcing Baker to roll to his left with "
            "not a lot of options. But have no fear, Baker is here. The man "
            "pointed, directing his TE Cade Otton to the corner. Baker "
            "hesitated, dialing in his last-minute calculations for optimal "
            "trajectory. And Baker fired, this time a true piss missile, so "
            "precise that only Cade Otton could catch it. And to "
            "Otton&rsquo;s credit, what a fucking catch!",

            "And just like that, the clock hit zeroes and Baker walked off "
            "with the game-winning drive and touchdown, once again stealing "
            "the hearts and minds of all true football fans. Keep in mind "
            "the Buccaneers faced a 9-point deficit on three separate "
            "occasions throughout this game, including in the fourth "
            "quarter.",

            "But when the lights shine brightest and the pressure is "
            "highest, Baker Mayfield, well, he just shines brighter.",

            "I called this in my Week 13 column, stating, &ldquo;I foresee "
            "a stronger, high-scoring BAKE this upcoming Sunday against the "
            "Ravens!&rdquo; And I was fucking spot on!",

            "So, I know ball, and you don&rsquo;t.",

            "Go touch grass, kick rocks, and read a book. Because Baker is "
            "FUCKING BACK!",

            "Week 14 official verdict&hellip;&hellip;. BAKEEEEEEEE",

            "<em>Ya Boi, Nathanael Kjormoe</em>",

            "<em>Ed. Note: What is going on with Bucky Irving? A crash-out "
            "of all crash-outs for sure! Some Brandon Aiyuk shit "
            "we&rsquo;re witnessing. And without Bucky, Baker will truly be "
            "tested. But I know he will rise above. Calling it now: the "
            "Bucs will make the playoffs despite this Bucky situation.</em>",
        ],
    ),
    dict(
        slug="state-of-the-football-week-14",
        kind="State of the Football",
        title="State of the Football",
        sub="Week 14",
        author="Adam Long",
        date="Week 14",
        card_band=730,
        body=[
            {"img": [("jsn-giants-week-14.jpg", "Jaxon Smith-Njigba fully extended for a catch in the rain against the Giants at Lumen Field", "60% 40%")]},

            "Well, what did I tell you? I said things were going to get "
            "pretty crazy this week, and boy was I right! You likely "
            "don&rsquo;t need any window dressing from me, you watched "
            "these games. Let&rsquo;s get right into the meat and potatoes "
            "of Week 14.",

            "We start things off in Foxborough, where the red-hot Minnesota "
            "Vikings came to town to face off against unlikely recent hero "
            "Tommy DeVito and the upstart Patriots. Full disclosure, I was "
            "actually at a Seattle Kraken game during this one (they got "
            "killed 6-2. Super cool to see Ovi in person on the farewell "
            "tour, though), so my notes will be brief. Luckily, my buddy "
            "Drew is a Pats fan (what a dickhead, right?) and he had the "
            "game going on his phone. Thanks, Mr. Shuckerow! The way I saw "
            "it, this was a defensive slugfest highlighted by field goals "
            "and one single touchdown. Definitely okay with missing this "
            "one. The Vikings were able to rely on their elite defense to "
            "carry them to a tenth win on the season, and the Patriots lost "
            "some ground in the wild card chase, dropping to 7-6.",

            "Moving right along to the Kevin Stefanski Bowl, Browns fans "
            "were able to exact revenge on their former head coach&rsquo;s "
            "new hot young thing, the Atlanta Falcons. I think I&rsquo;m "
            "ready to say that Shedeur Sanders is good. I know this Falcons "
            "defense is pretty porous, but Sanders has been very efficient "
            "and has played very well since being thrust into the starting "
            "lineup in week 12. He completed an eye-popping 30/33 pass "
            "attempts for 235 yards and a score. I was surprised to learn "
            "that this was the third-highest completion percentage (91%) in "
            "a game where the quarterback threw more than 30 passes in NFL "
            "history. Thanks for that nugget, NBC Sunday Night Football "
            "postgame show! That being said, the heart and soul of this "
            "Cleveland team is their run game, and RB Raheim Sanders (no "
            "relation) was able to rack up 100+ yards on the ground to go "
            "along with two scores. Cleveland is now 8-5 and would be the "
            "last team into the postseason if things wrapped up today.",

            "The Broncos and the Jets played in New Jersey, which could "
            "only be described as the most Broncos and Jets game possible. "
            "Denver QB Bo Nix, who has faced more than his fair share of "
            "naysayers this year and throughout his career, has 17 "
            "game-winning drives in his young career under center as a pro, "
            "the highest total of any quarterback since 1970 in his first "
            "three seasons. He tacked on another clutch moment today, when "
            "he led the Broncos to an improbable victory as time expired, "
            "highlighted by a long rainbow ball to WR Troy Franklin. Did "
            "you know Nix and Franklin were brothers? I&rsquo;m serious! "
            "The resemblance is uncanny. Anyway, the Broncos improve to "
            "10-3 and control their own destiny with a great chance to "
            "finish the year with 14 wins. The rest of this league should "
            "be very nervous playing against this Bronco team, as it "
            "appears they have finally absorbed all of Kansas City&rsquo;s "
            "voodoo magic.",

            "Speaking of the Chiefs, they got beat pretty convincingly by a "
            "Cincinnati Bengals team that has been underperforming as of "
            "late. This was a get-right game for the Bengals, who finally "
            "figured out how to run the ball with relative efficiency, and "
            "did not have to entirely rely on QB Joe Burrow to save them as "
            "they have for every other Bengal win this year. RB Chase Brown "
            "went for 80 yards and a score, and the Cincinnati defense was "
            "able to intercept QB Patrick Mahomes II twice to seal their "
            "ninth victory of the season, still very much alive and now in "
            "sole possession of the AFC North lead, at least for tonight. "
            "The Chiefs are still dangerous, but Mahomes needs to limit "
            "turnovers and make better decisions in the clutch, which is a "
            "sentence I never dreamed of writing.",

            "In sunny Chicago, the Bears fended off a very courageous "
            "showing by the lowly Miami Dolphins. After a very hot start, "
            "QB Caleb Williams and the offense fizzled a bit, held in check "
            "by a very young but surprisingly stout defensive unit. Enter "
            "WR Luther Burden III, who scored a long touchdown in the "
            "second half on what was one of the silliest plays of the "
            "season. This was one of those plays that really cements that "
            "the Bears are the Team of Destiny this season, just a complete "
            "fluke that only happened because of proper astral alignment "
            "and a nod from the Football Gods. The Bears got the win the "
            "ugly way in this game, but at the end of the day the number in "
            "the W column is the only stat that matters. Chicago now holds "
            "an eight-game winning streak, the longest such in the NFL. "
            "Conversely, Miami drops their seventh in a row.",

            "The Titans and Lions did battle in Michigan, where the lack of "
            "RB Jahmyr Gibbs did little to stymie Detroit&rsquo;s offense. "
            "QB Jared Goff and WR Jameson Williams still hung 31 points on "
            "the board without their Offensive Player of the Year "
            "frontrunner (more on that later&hellip;), and showed they "
            "don&rsquo;t need #0 to put up fireworks. For Tennessee, losses "
            "are good for your franchise&rsquo;s outlook, especially "
            "one-score losses to Super Bowl contenders where your "
            "quarterback continues to look like the franchise guy. QB Cam "
            "Ward continues his excellent streak, throwing for 250+ and two "
            "touchdowns with no turnovers. Admittedly, although this was a "
            "one-score game, a lot of these yards came when the game was "
            "out of reach for the Titans. Detroit is a juggernaut on "
            "offense, and Tennessee could be in a few years&rsquo; time.",

            "Do you like offense? I like offense. That&rsquo;s why a Week "
            "14 throwaway matchup like Panthers vs. Saints had me so "
            "tickled on Sunday morning. 87 total points in this one, which "
            "was the second highest scoring total of the season, just "
            "behind the week 1 matchup between Chicago and these same "
            "Panthers. Carolina flipped the script though, scoring 52 "
            "points in an offensive explosion from QB Bryce Young and RB "
            "Chuba Hubbard. Carolina is now two games ahead of their "
            "division with four games left to play, which in all likelihood "
            "has punched their playoff ticket as division champs for the "
            "second straight season. Saints backup QB Spencer Rattler was "
            "admirable in this one, even connecting with NOLA&rsquo;s first "
            "round selection WR Jordan Tyson for his first NFL touchdown "
            "reception. Carolina&rsquo;s offense has been rolling, and is a "
            "solid dark horse candidate to make it into the divisional "
            "round.",

            "The Texans and the Commanders met in the nation&rsquo;s "
            "capital, a matchup between two clubs in what was essentially "
            "an elimination game. Washington was able to pull out a "
            "season-saving win on the back of an impressive performance by "
            "their rushing attack (252 total yards on the ground) and a few "
            "key stops on defense. Commanders fans were not overjoyed with "
            "the performance of their golden boy, QB Jayden Daniels, but "
            "Daniels did enough when it mattered in extra innings to get a "
            "much needed victory. Game ball goes to rookie LB Sonny Styles, "
            "who was probably the best player on the field today for both "
            "sides. He has been tremendous for this Commanders team since "
            "the season began and will give Washington real stability on "
            "defense for the next decade plus. Don&rsquo;t look now, but "
            "the Commanders have a real shot to make it into the dance if "
            "their rivals at MetLife continue to stumble. For Houston, a "
            "disappointing end to a very disappointing year. The Texans "
            "have now lost seven games on lead changes in the last minute, "
            "the worst mark in a long time in this league. The real shame "
            "for Houston is that poor coaching and a regressive defense "
            "squandered what has undoubtedly been QB CJ Stroud&rsquo;s best "
            "season since 2023.",

            "I&rsquo;m not going to bore you with a full recap of "
            "Colts/Eagles. Actually, of course I am, because I will never "
            "ever pass on an opportunity to dunk on Philly. Indianapolis "
            "ground the Eagles into a fine powder, blowing the doors off of "
            "Lincoln Financial to the tune of 27-0. QB Anthony Richardson "
            "Sr. was incredible, accounting for 270+ total yards and three "
            "scores. One of the most heartwarming moments I have seen as an "
            "NFL fan this year was the pure emotion on display from "
            "Richardson postgame, a cathartic moment for a young man who "
            "has done everything right throughout his career and might "
            "finally be getting the most important thing when it comes to "
            "quarterbacking: a front office who believes in him. The season "
            "has been over for a long time for both of these teams, but one "
            "has to wonder if the Sirianni Era is done in the City of "
            "Brotherly Love.",

            "In what was undoubtedly the game of the week, Tampa Bay pulled "
            "off one of the most ridiculous end-of-game sequences of the "
            "season in their comeback victory over the Baltimore Ravens. It "
            "seems as though QB Baker Mayfield has finally fully recovered "
            "from injury. All Mayfield did today was carve up the Raven "
            "secondary, throwing for 306 yards, four touchdowns, and not "
            "accounting for a single turnover. As good as that statline is, "
            "the real meat of Mayfield&rsquo;s performance today (pause) "
            "was the leadership and playmaking ability he showed off in the "
            "clutch, throwing an absurd touchdown strike to Washington&rsquo;s "
            "own TE Cade Otton as time expired to put a cap on his stellar "
            "day. The Buccaneers do not have a realistic shot at the "
            "playoffs this season, but the recent resurgence of Mayfield "
            "following a rocky start to 2026 should have Tampa Bay fans "
            "excited for next year. Bucs fans, you got your guy.",

            "In the late window, the Los Angeles Chargers beat the "
            "everloving hell out of the Las Vegas Raiders. Wait, huh? The "
            "Chargers won convincingly? Yeah, I know, I was surprised as "
            "you were. LA scored on their first three possessions, a "
            "scathing rebuke of former playcaller Mike McDaniel after his "
            "sacking last week. QB Justin Herbert actually looked like "
            "Justin Herbert, which was a welcome change, although he was "
            "essentially throwing passes on air. The Raiders have one of "
            "the most pregnable defenses in the game today, and you bet "
            "your bottom dollar that the If Man finished inside (the end "
            "zone. Get your heads out of the gutter, you sick bastards). "
            "Fernando Mendoza is innocent of all wrongdoing because he is a "
            "very easy guy to root for and his offensive line is made out "
            "of EcoFriendly Recyclable Bath &amp; Tissue Paper&trade;. "
            "Also his best receiver is a 4&rsquo;9&rdquo; running back. "
            "Anyway, the Chargers get a win in Week 14 and successfully "
            "avoid the #1 overall pick in the draft. Probably.",

            "It was raining today in the Pacific Northwest, and when I woke "
            "up and looked out my window my second thought was &ldquo;Wow, "
            "probably a heavy dose of Charbonnet and Wilson for the Hawks "
            "today.&rdquo; My first thought was &ldquo;I really need to "
            "take a piss.&rdquo; Seeing as I and the Seahawks&rsquo; "
            "coaching staff are generally on the same wavelength, at least "
            "telepathically speaking, they did indeed read my mind. The "
            "Seahawks pissed all over the New York Giants in Seattle this "
            "afternoon, a 38-10 beatdown that once again reminded us that "
            "this is a really good football team when firing on all "
            "cylinders. WR Jaxon Smith-Njigba went bananas, scoring three "
            "touchdowns and accounting for 171 yards on seven receptions. "
            "JSN scored his 14th touchdown of the season in the third "
            "quarter (an 89-yard &ldquo;I&rsquo;m better than everyone on "
            "your team&rdquo; kind of play), which ties him for the "
            "franchise record held by PNW legend Doug Baldwin. Sorry Gibbs, "
            "Smith-Njigba is the Offensive Player of the Year and if he "
            "keeps this pace up should be the MVP. The bigger "
            "revelation from today though for Seattle&rsquo;s offense was "
            "the efficiency of their quarterback Sam Darnold. Darnold, who "
            "has been dreadfully inconsistent this season, finally put a "
            "real beauty on tape against a pretty stingy Giant defense. He "
            "threw five touchdown passes against four incompletions. "
            "That&rsquo;s all you need to know! Seattle improves to 8-5 and "
            "keeps their playoff hopes very much alive. For New York, I "
            "hate you I hate you I hate you I hate you and I&rsquo;m glad "
            "you lost and you should feel bad!",

            "The last matchup of the late slate featured the "
            "league-leading San Francisco 49ers against their division "
            "rival Los Angeles Rams. Much better weather down the coast "
            "than in our previous matchup, and QB Brock Purdy and the Niner "
            "offense took full advantage. The 49ers solidified their status "
            "as the Super Bowl favorite, improving to 12-1 and all but "
            "locking up their division, one of the toughest gauntlets in "
            "the sport. Purdy was very efficient today, and barring a "
            "Chernobyl-level offensive explosion from Joe Burrow through "
            "the remaining four games of the season, will probably end up "
            "winning the 2026 NFL MVP award. The defense was stifling, "
            "intercepting Ram QB Matthew "
            "Stafford twice, and shutting down the one-two punch of Corum "
            "&amp; Williams. LB Fred Warner has emerged as the favorite to "
            "win Defensive Player of the Year, although I will still "
            "maintain that he is a headhunting scumbag and should be "
            "removed from the league entirely. Maybe even sent to Alcatraz. "
            "I will never forgive him for almost killing my glorious king "
            "Chig Okonkwo in Week 7.",

            "Sunday Night Football rolled around at 5:15pm, as it always "
            "does, and oh boy. What a finisher to an already-season best "
            "week of ball. This one had everything you could want in an SNF "
            "matchup, two high-flying offenses, Mike and Cris in the booth "
            "saying random bullshit (Happy Birthday, Mike! You&rsquo;re a "
            "real piece of shit!), and an instant classic finish. Add in "
            "that it was a December game at Lambeau, and you&rsquo;ve got "
            "all the ingredients to an all-timer. Green Bay jumped out to a "
            "commanding 23-6 lead, but as all Packer fans know, no lead is "
            "safe when your head coach is Matt LaFleur. And (c&rsquo;mon, "
            "say it with me!) NOBODY CIRCLES THE WAGONS LIKE THE "
            "BUFFALLOOOOO BILLLLS!!!!!! QB Josh Allen finally remembered "
            "that he was Josh Allen after struggling recently, and put "
            "together a performance befitting a player of his caliber. "
            "Allen accounted for 300+ total yards and five touchdowns "
            "(including the game winner), catapulting Buffalo to an 11-2 "
            "record, good for best in the conference. The Bills are back, "
            "baby! As long as they don&rsquo;t have to play Nix or Mahomes "
            "in the playoffs, they should be fine.",

            "Finally, the Jacksonville Jaguars played a gracious host to "
            "the Pittsburgh Steelers on Monday Night Football. Not too "
            "gracious though, as they beat the living hell out of the "
            "Steelers, a three-score game that was never really close after "
            "the first quarter. A Florida downpour dampened the ability of "
            "Steeler QB Mason Rudolph, who was largely ineffective in the "
            "rain. His counterpart in Jags&rsquo; QB Trevor Lawrence was no "
            "better, failing to eclipse 200 passing yards and throwing an "
            "interception. Lawrence is more innocent than Rudolph, as the "
            "Jaguars running game did enough to keep things out of reach "
            "for Pittsburgh. After a sleepy few weeks, Jacksonville "
            "reasserts themselves as playoff contenders, even considering "
            "how badly this team has been hamstrung by injuries. Pittsburgh "
            "is frisky but will probably miss out on postseason festivities.",

            "Alrighty, that&rsquo;s all from me this week, folks. See you "
            "next week!",
        ],
    ),
    dict(
        slug="bake-or-shake-week-13",
        kind="Bake or Shake",
        title="Bake or Shake",
        sub="He Has Risen!",
        author="Nate Kjormoe",
        date="Week 13",
        team="buccaneers",
        card_band=830,
        body=[
            {"img": [("mayfield-week-13.jpg", "Baker Mayfield stretching the ball over a pile of Chargers defenders on fourth and goal", "48% 6%")]},

            "REJOICE, MY FRIENDS! THE LORD HAS ANSWERED OUR PRAYERS!",

            "After weeks of pain, suffering, and questioning my choice to "
            "start a sports column, we finally have ourselves a legitimate "
            "fucking BAKE!",

            "Now, before you get too excited, yes, I&rsquo;m aware it was "
            "against the Chargers. And yes, I&rsquo;m aware the Chargers "
            "are an abomination of a football team. But after the season "
            "we&rsquo;ve endured, I&rsquo;ll take what I can fucking get.",

            "Last week I predicted a get-right game for our boy, and unlike "
            "my prediction against Chicago, this one actually came to "
            "fruition.",

            "Baker finished the game going 19/27 for 234 passing yards, a "
            "70.4% completion rate, 1 passing touchdown, 1 interception, 20 "
            "rushing yards, and a rushing touchdown. Nothing particularly "
            "groundbreaking, but a good, efficient performance from our "
            "boy.",

            "And honestly, with the season Baker&rsquo;s had, this is kind "
            "of groundbreaking&hellip;",

            "Now, do you remember last week when I spent a good portion of "
            "my column shitting on Tampa&rsquo;s offensive line? Well, my "
            "friends, Baker was sacked a whopping ZERO times this week. "
            "Apparently, the boys up front read my column and took it "
            "personally. You&rsquo;re welcome, Baker. But isn&rsquo;t it "
            "just baffling how, when the offensive line actually blocks, "
            "Baker is able to get it done? Weird how that shit works, "
            "ain&rsquo;t it?",

            "But what really solidified this week&rsquo;s BAKE for me was "
            "Baker&rsquo;s performance in the 4th quarter.",

            "With Tampa holding onto a 13-9 lead, Baker orchestrated a "
            "beautiful touchdown drive, one that only the great Baker "
            "Mayfield could. Three third-down conversions through the air "
            "to Egbuka, followed by a 16-yard scramble on 3rd and 10. And "
            "how does our glorious leader cap off this drive?",

            "By launching his 215-pound body over a pile of grown-ass men "
            "on 4th and goal for a touchdown.",

            "THAT&rsquo;S MY FUCKING QUARTERBACK.",

            "These are the moments that made me fall in love with Baker "
            "Mayfield. The willingness to put his body on the line, the "
            "competitive nature, and the ability to make plays when his "
            "team needs him most. Mind you, this is a man who has been "
            "battling injuries for the better part of the season.",

            "But does that stop this man from putting his beautiful body on "
            "the line? Not a tidily widily gosh darn chance. (My mom said I "
            "swear too much in my column. That line&rsquo;s for you, Mom.)",

            "Now, was this an MVP-caliber performance? No. But Baker "
            "accounted for both of Tampa&rsquo;s touchdowns, played "
            "efficient football, and put the game away when given the "
            "opportunity.",

            "For once, I don&rsquo;t need to reference a football game from "
            "1945. I don&rsquo;t need to write an essay about offensive "
            "coordinator turnover. And I certainly don&rsquo;t need to "
            "explain why completing zero passes is actually a good thing.",

            "I can just sit here, crack a beer, and appreciate a good "
            "performance from my favorite quarterback.",

            "God, I&rsquo;ve missed this feeling.",

            "And sometimes a great player going through a slump needs to "
            "play an inferior team to get dat mind right. Unfortunately, "
            "Perkins School for the Blind had a scheduling conflict, so the "
            "NFL gave Baker the next best thing&hellip; the Los Angeles "
            "fucking Chargers.",

            "I foresee a stronger, high-scoring BAKE this upcoming Sunday "
            "against the Ravens!",

            "But without further ado, my dear readers, for week 13, we "
            "FINALLY have ourselves a well-deserved BAKE.",

            "<em>Ya boi, Nathanael Kjormoe</em>",

            "<em>Ed. Note: The Church of Baker Mayfield will be resuming "
            "its regularly scheduled services this Sunday. Thank you all "
            "for your patience during these trying times.</em>",
        ],
    ),
    dict(
        slug="state-of-the-football-week-13",
        kind="State of the Football",
        title="State of the Football",
        sub="Week 13",
        author="Adam Long",
        date="Week 13",
        body=[
            {"img": [("devito-patriots-tunnel.jpg", "Tommy DeVito running onto the field through the pyrotechnics in Foxborough", "70% 50%")]},

            "Welcome one and welcome all to another edition of State of the "
            "Football! Lots to discuss this week so without further ado, "
            "let&rsquo;s jump right in.",

            "Thursday night saw a marquee matchup between the Rams and "
            "Chiefs at SoFi. Not a ton of fireworks to be had in this one, "
            "as both of these defenses are really starting to hit their "
            "stride late in the year and have both of these teams in prime "
            "position to make a postseason run. Kansas City&rsquo;s offense "
            "was able to do just a little bit more than LA&rsquo;s, as "
            "their skill position availability was the real deciding "
            "factor. The Rams have completely switched from a "
            "one-dimensional passing attack to a one-dimensional rushing "
            "attack, and although they have been getting solid production "
            "from the RB tandem of Blake Corum and Kyren Williams, this "
            "offense does not have the explosive factor as previous years "
            "without Adams and Nacua. The Chiefs are in contention for the "
            "#1 seed in the AFC with a 9-3 record, buoyed by their "
            "stringent defense and a return to form from QB Patrick Mahomes "
            "II.",

            "The story of most of this week was weather. A fierce rainstorm "
            "swept through the eastern half of the nation on Sunday, "
            "drenching most of the morning and afternoon games. Cincinnati "
            "QB Joe Burrow was a victim of the weather this week, as he and "
            "the Bengals took another hit by getting blown out by their "
            "division rival Cleveland Browns. The Browns lost their "
            "starting quarterback last week, and I immediately declared "
            "them dead in the water. Then QB Shedeur Sanders came in and "
            "played the best football of his young career, feeding his "
            "playmakers and putting the Browns in a strong position to make "
            "a real push for the AFC North crown. With the best roster in "
            "the division, the Browns can absolutely make it to the "
            "postseason if Sanders continues to stack solid performances. "
            "The loss of reigning DROTY LB Carson Schwesinger for the "
            "season hurts, but this defense is still nails. The Bengals, "
            "who were my #1 team a few weeks ago, have regressed "
            "significantly, and their inability to run the football in any "
            "meaningful capacity really hurts their postseason chances.",

            "The Lions got an important win over the Falcons on Sunday, as "
            "all wins are, but this is probably one that Detroit just wants "
            "to forget and move on from. The good: the defense is terrific, "
            "limiting superhuman Falcons&rsquo; RB Bijan Robinson to 1.2 "
            "YPC, 18 yards on 15 carries. They allowed 12 points to the "
            "Andy Dalton-led Atlanta offense, forcing the Red Rifle into "
            "throwing two interceptions. This win helps the Lions keep pace "
            "with Chicago and Minnesota in their division, and Detroit "
            "holds a 9-3 record. The bad: the offense sputtered. "
            "MVP-candidate RB Jahmyr Gibbs was held in check by this Falcon "
            "defense, despite scoring a touchdown, and ended up getting "
            "carted off the field late with a scary lower-body injury. "
            "Gibbs&rsquo; outlook is good though, and appears to be "
            "day-to-day as Detroit gears up for Tennessee. The ugly: OT "
            "Penei Sewell went down as well with a sprained MCL, he will "
            "miss the remainder of the regular season but has a chance to "
            "return for the postseason. Not much to be said about Atlanta "
            "here, as their season is over.",

            "In a very strong Game of the Week contender (lol), the "
            "Buccaneers secured their fourth win over the Chargers. I have "
            "written it what seems like 1,000,000 times this season, but "
            "Justin Herbert is completely broken. The fact that the "
            "preseason darling Chargers have now won just one game through "
            "13 weeks with their franchise QB on the field for 11 games is "
            "truly shocking. Herbert has been terrible, but the rest of the "
            "team has been horrific as well, and LA brass has already begun "
            "the tremors, parting ways with OC Mike McDaniel yesterday. HC "
            "Jim Harbaugh appears to be going the way of the dinosaurs as "
            "well as soon as the offseason hits. For Tampa, a win here "
            "surprisingly keeps them only two games back of their division "
            "lead at a 4-8 record. The real positive for the Bucs, aside "
            "from those incredible creamsicle uniforms, was a solid outing "
            "from QB Baker Mayfield, who has had a very disappointing "
            "season to say the least. Mayfield was very solid in this one, "
            "his performance epitomized by a perfectly placed dot to RB "
            "Bucky Irving in the corner of the end zone.",

            "Green Bay got a double-digit win over the New Orleans Saints "
            "despite surrendering 246 rushing yards to NOLA&rsquo;s one-two "
            "punch of Travis Etienne Jr. and Audric Estime, who both "
            "eclipsed the century mark. With the Saints trotting out backup "
            "QB Spencer Rattler, this should&rsquo;ve been a field day for "
            "the Green Bay defense, but they looked completely lost against "
            "the run. Couple this with their still-unaddressed anemia in "
            "their own run game, and things are not looking favorable in an "
            "outdoor postseason game if they do end up making it to the "
            "dance. QB Jordan Love and the Packer passing attack was as "
            "advertised, though, and WR Matthew Golden and WR Christian "
            "Watson both went over 100 yards and each scored a touchdown. A "
            "win is a win, so I can&rsquo;t be too hard on Green Bay here, "
            "but with their inadequacies it is hard to picture them truly "
            "contending. The Saints are dead in the water and HC Kellen "
            "Moore will likely be replaced in the offseason.",

            "In what was my most anticipated game this week, the Jaguars "
            "traveled to rainy Chicago to take on the Bears. Despite taking "
            "an early lead of 9-0, a combination of the weather and the "
            "injury bug limiting their depth killed the Jags in this one, "
            "surrendering 27 unanswered points to Chicago and losing by 18 "
            "points. Bears&rsquo; QB Caleb Williams was off the mark early "
            "before settling down and throwing three touchdown passes in a "
            "rout, including two 40+ yard touchdowns to WR Rome Odunze. The "
            "continued emergence of Odunze as Williams&rsquo; go-to guy is "
            "very encouraging for Bears&rsquo; fans, as the former "
            "first-round wideout had been relatively underwhelming until "
            "this season. This current iteration of the Monsters of the "
            "Midway terrorized Jacksonville QB Trevor Lawrence, who was "
            "absolutely dreadful in this game, completing less than 50% of "
            "his passes and throwing three interceptions. The hype on the "
            "Bears has never been higher, winners of seven straight and in "
            "sole possession of first place in the vaunted NFC North. The "
            "hype on the Jaguars has subsided, but this is still a good "
            "team that can make noise in the playoffs if they can get some "
            "guys back from injury.",

            "I now find myself in the unfortunate predicament of having to "
            "talk about my own Washington Commanders losing to the "
            "previously one-win Tennessee Titans. I don&rsquo;t have a lot "
            "to say. This team isn&rsquo;t good, and despite winning four "
            "of their last five games before Sunday, the holes in the "
            "roster are glaring and this team would&rsquo;ve almost "
            "certainly been routed in the first round if they did end up "
            "sneaking into the playoffs. QB Jayden Daniels went down AGAIN "
            "in the first quarter, and looks like he will end up missing "
            "more time this season with a sprained ankle. I can&rsquo;t "
            "keep talking about this or I&rsquo;ll punch a hole through my "
            "computer, so let&rsquo;s flip to the Titans. I have been "
            "officially vindicated in my support for QB Cam Ward. <a "
            "href=\"/posts/cam-ward-experience\">Don&rsquo;t believe "
            "me?</a> Through the last six weeks, Ward has been playing at a "
            "legit MVP level. Fourth overall pick WR Carnell Tate looked "
            "like prime Jerry Rice, scoring from 83 yards out on the first "
            "play of the game and adding 104 more yards on five more "
            "catches. It is terrifying for the rest of the league to think "
            "of the possibility of Ward throwing to Tate and Jeremiah "
            "Smith. Luckily for us, Tennessee is playing too well to grab "
            "the #1 pick, but the future is glaringly bright in Nashville.",

            "In a matchup of two playoff-bound NFC teams, the "
            "league-leading 49ers kept the upstart Giants at bay, grinding "
            "out a 10 point victory by way of QB Brock Purdy&rsquo;s four "
            "touchdown passes. I have flip-flopped around a great deal this "
            "year, but I think I am ready to cast my ballot for Purdy as "
            "the league&rsquo;s Most Valuable Player. He has been "
            "essentially perfect this year, and HC Kyle Shanahan has "
            "finally found his guy. I predicted Purdy would struggle "
            "against this NYG pass rush, but he was ridiculously efficient "
            "in this game despite taking three sacks. The 49ers now pace "
            "the entire league at 11-1, and are firmly in control of the "
            "NFC West, ahead by four games with five left to play. I think "
            "if there was any year for Shanahan&rsquo;s club to get over "
            "the hump, this is the year. The Giants could afford this loss, "
            "especially considering how the rest of their division fared, "
            "and are now comfortably in the driver&rsquo;s seat for their "
            "first division crown in 15 years.",

            "Speaking of NFC East teams, the Cardinals finally won a game "
            "at home against the Eagles. Arizona QB Kedon Slovis might be "
            "the guy, as he completed nearly 75% of his passes for 300+ "
            "yards and three touchdowns. Despite getting success on the "
            "ground from RB Saquon Barkley for what feels like the first "
            "time this season, the Eagles were unable to put enough "
            "together offensively to make up for their putrid defense. It "
            "is so strange how a defense that was so unstoppable just two "
            "short years ago has transformed into one of the league&rsquo;s "
            "worst. QB Joe Milton III is a competent backup, and should be "
            "a nice complement to Jalen Hurts for years to come if the "
            "Super Bowl MVP quarterback decides to return to Philly. His "
            "offense is averaging 38.5 points in two starts, eye-popping "
            "numbers for a player who a lot of us have high expectations "
            "for based on his intangibles. This was an exciting game, but "
            "had no real playoff implications for two teams firmly outside "
            "of the hunt.",

            "Denver welcomed Miami to Mile High, where Sean Payton and Co. "
            "were eager to put a whooping on the Dolphins, the memory of "
            "their 70-20 loss still fresh in their minds from 2023. The "
            "Broncos were also playing with extra fire due to the tragic "
            "passing of defensive line coach Jamar Cain, who by all "
            "accounts was a tremendous football educator and a wonderful "
            "human being. All of us at 3rd &amp; Long are wishing nothing "
            "but the best to everyone whose lives he touched during his "
            "time on this mortal coil. The game was a blowout in every "
            "metric, QB Bo Nix put together one of the best games of his "
            "career as Denver rolled to a 31 point victory that was never "
            "close. For Dolphins fans, this is a welcome loss. This team "
            "could not be ethically tanking any better, and have shown the "
            "fire that you want from a young team week in and week out for "
            "basically the whole season. This game was not that, but a "
            "better chance to draft either Smith or Drew Mestemaker is a "
            "win for the Fins. Denver improves to 9-3 after getting "
            "embarrassed by the Steelers last week, and really needed a "
            "get-back game like this as they look to defend the AFC&rsquo;s "
            "#1 seed.",

            "In Minnesota, the trade for QB Kirk Cousins is finally looking "
            "the way Vikings fans were praying it would. WR Justin "
            "Jefferson had 200+ yards and a touchdown in this beatdown over "
            "the Panthers, and finally looks again like the future Hall of "
            "Famer we all know he is after a few years in quarterback "
            "purgatory. The Vikings got one of their first wins of the "
            "season due to the strength of their offense, which makes this "
            "team even scarier heading into January. If Minnesota can get a "
            "little more consistent running the football, there is no "
            "reason Cousins and this defense can not bring a Lombardi to "
            "the Twin Cities. The Panthers continue to be one of the most "
            "oscillatory teams in football, blowing out Tampa Bay last week "
            "and getting embarrassed this week. I will declare QB Bryce "
            "Young innocent in this one, as he is still growing, and it "
            "would be unfair to crucify him due to a poor performance "
            "against the league&rsquo;s second-best defense. "
            "Carolina&rsquo;s patchwork secondary could not stop Jefferson "
            "and the Vikings, but Carolina will still end up making the "
            "playoffs due to the weakness of their division.",

            "In what was certainly the upset of the week, QB Tommy DeVito "
            "resuscitated the New England Patriots in a statement win over "
            "the rival Buffalo Bills. The Bills are now 10-2, with both of "
            "their losses on the season coming against New England. "
            "Something is broken in Buffalo, as QB Josh Allen looks "
            "pedestrian at best and the defense and run game needs to carry "
            "this team to wins. Not something I ever expected to write. The "
            "more exciting part of this game&rsquo;s outcome though is that "
            "the Patriots are still a very competitive team and will likely "
            "make the playoffs after being written off by everyone "
            "following the injury to QB Drake Maye. Tommy Cutlets has been "
            "balling out, leading this team to two straight wins in "
            "Maye&rsquo;s stead. RB Rhamondre Stevenson has 200+ yards and "
            "four touchdowns in the last two games, and Vrabel has this "
            "team gelling at the right time. I&rsquo;m not necessarily "
            "predicting a return to the Super Bowl for the Patriots, but I "
            "do think that will be a very tough out come January.",

            "Sunday night football saw the red-hot Houston Texans visiting "
            "the red-hot Pittsburgh Steelers, who have emerged as a much "
            "better team from the smoke and rubble that former QB Aaron "
            "Rodgers left in his departure. Both defenses were suffocating "
            "on Sunday night, as there were only 20 total points scored "
            "until Steelers K Chris Boswell hit the game winner as time "
            "expired. Fun fact for all you Steelers fans out there, Chris "
            "Boswell is now officially the leading scorer in franchise "
            "history, a truly historic mark for one of the NFL&rsquo;s most "
            "storied teams. Congrats, Chris! The Steelers were able to move "
            "the ball just enough to outlast QB CJ Stroud and the Texans, "
            "who finally got a stellar performance from their defense but "
            "were unable to capitalize on opportunities offensively. The "
            "Texans fall to 5-7, and with the Patriots regaining their "
            "footing, the chances for a playoff berth for DeMeco "
            "Ryans&rsquo; club seem slim. Pittsburgh improves to 8-4 and "
            "holds the lead in a very competitive AFC North, although "
            "Cleveland and Cincinnati are right on their heels.",

            "Finally, Monday night was a fun one, at least for the first "
            "half. The Cowboys came to town to take on the champs after an "
            "11-day break following their heartbreaker against Philly on "
            "Thanksgiving. Despite opening the game with a long touchdown "
            "from QB Dak Prescott to WR CeeDee Lamb, this one was all "
            "Seattle. The Seahawks finally got a clean game from QB Sam "
            "Darnold, and were able to move the ball efficiently and "
            "capitalize off of good field position to put the game out of "
            "reach early. Seattle rode a 30-10 halftime lead to a "
            "comfortable 36-10 win at home, improving to 7-5 and keeping "
            "pace with the Rams to keep their postseason hopes alive. It "
            "will come down to the last five weeks of the season for the "
            "Seahawks, as they face off twice with Los Angeles in games "
            "that will undoubtedly determine who gets a wild-card berth "
            "into the playoffs.",

            "Alrighty folks, we&rsquo;re starting to stack some pretty "
            "solid weeks of football here now as we make the final sprint "
            "towards Week 18. Hold onto your hats, things are about to get "
            "pretty crazy with seeding and division winners. See you here "
            "same time next week.",
        ],
    ),
    dict(
        slug="state-of-the-football-week-12",
        kind="State of the Football",
        title="State of the Football",
        sub="Week 12",
        author="Adam Long",
        date="Week 12",
        body=[
            {"img": [("fields-giants-flip.jpg", "Giants receiver Malachi Fields upside down in the air after a hit against Indianapolis", "50% 50%")]},

            "Okay, we&rsquo;re back! After a few weeks in a row of trying "
            "to put lipstick on a pig, I finally have a terrific week of "
            "NFL football to write about. This was one of the most insane "
            "few days of games that I can remember, with the holidays "
            "giving us football on Wednesday/Friday, wild storylines, and "
            "crazy finishes all over the place. I can&rsquo;t wait another "
            "minute. Let&rsquo;s jump right in!",

            "Let&rsquo;s start off in the City of Angels, where the Los "
            "Angeles Rams dismantled the Green Bay Packers 26-13 on "
            "Thanksgiving Eve. A pretty paltry start to what would be a "
            "fireworks-laden weekend, as there wasn&rsquo;t much to say "
            "with either of these teams. Packer WR Christian Watson went "
            "down with a concussion, and GB&rsquo;s offense was largely "
            "unable to get anything going against a Rams pass rush that is "
            "finally trending up. For McVay&rsquo;s Rams, they have won "
            "five straight and are trending at exactly the right time. Week "
            "14 against the Niners will be their real litmus test.",

            "Thanksgiving began with an incredible matchup to kick off what "
            "was arguably the best single day of quality NFL football games "
            "in history. Due to the nature of how good these games were, "
            "I&rsquo;m going to eschew my weekly GOTW column purely because "
            "I cannot pick a winner. The Bears traveled to Michigan to take "
            "on the hated Lions in a battle of 8-2 squads and for control "
            "of the NFC North. Lions&rsquo; RB Jahmyr Gibbs is literally "
            "running away with the Offensive Player of the Week award, and "
            "should garner serious MVP consideration as he chases Chris "
            "Johnson&rsquo;s single-season scrimmage yards record. Somehow, "
            "Gibbs going for 250+ and 3 touchdowns (for the second time "
            "this season) is not the main story, as the Iceman QB Caleb "
            "Williams threw a death-defying scoring pass to WR Rome Odunze "
            "as time expired to give Chicago the win. Williams is quite "
            "simply required viewing for any football fan every single "
            "Sunday. You are not going to find a more entertaining team in "
            "football than Chicago.",

            "After our pulses calmed down, we all settled in for what was "
            "shaping up to be a pretty thorough trouncing of Philadelphia "
            "by Dallas. QB Dak Prescott and friends continued to make good "
            "on the GOTI promise, jumping out to a 31-10 lead and putting "
            "the car in cruise control. However, nobody on the Philadelphia "
            "sideline told former Cowboy QB Joe Milton III that the game "
            "was over. Milton is ridiculous, as any NFL follower knows "
            "since his pro day at the University of Tennessee, and probably "
            "has the strongest arm in the history of the league. However, "
            "Milton&rsquo;s dazzling athleticism hadn&rsquo;t translated to "
            "the field throughout his young career really until Thursday, "
            "when he arrived. Milton lit up Dallas for four touchdowns, led "
            "his team back from the brink of defeat, and got a last second "
            "win courtesy of Philly K Jake Elliott. An absolutely "
            "soul-crushing defeat for the Cowboys. As much as I want to, I "
            "won&rsquo;t pile on. There&rsquo;s enough bad vibes in "
            "JerryWorld. Also, thanks Eagles! Don&rsquo;t look now, but "
            "Washington is now second in the NFC East&hellip; but more on "
            "that later.",

            "After our bellies were full of turkey and stuffing and yams "
            "(slept on), we cozied up for the marquee matchup of the day "
            "between best friends Kansas City and Buffalo. Although this "
            "one ended fantastically, with Buffalo winning on a last second "
            "field goal to break a 10-10 tie, most of the game was actually "
            "a bit of a slog to get through with the poor weather "
            "conditions in western New York. Bills&rsquo; QB Josh Allen is "
            "no longer on my MVP list, although the Bills cannot stop "
            "winning. Allen is doing just enough to not lose, but the "
            "success of this team can be attributed to both the defense and "
            "the work of RB James Cook, who doesn&rsquo;t get the same "
            "level of hype as a Gibbs or a Bijan but is absolutely an All "
            "Pro level back. The Chiefs are innocent in this loss and are "
            "still one of the league&rsquo;s best teams. Bad weather "
            "against an opponent they have a ton of history with lately, "
            "this one could&rsquo;ve gone either way.",

            "Where do I even start with Steelers vs. Broncos. To set the "
            "table for this one, I implore everyone to watch the full "
            "interview of Aaron Rodgers talking about Pittsburgh HC Mike "
            "McCarthy from last week if you haven&rsquo;t yet. Just going "
            "to leave it at that. Now consider everything that Rodgers said "
            "about McCarthy, how damning every specific piece of that "
            "virulent testimony was. Now consider the fact that after "
            "Rodgers subsequent release from the team, that QB Mason "
            "Rudolph came in and led a spirited Steelers squad to a 27-5 "
            "drubbing of the AFC favorite Denver Broncos to improve to 7-4 "
            "on Friday. Didn&rsquo;t have that one on your bingo card, "
            "didja? I didn&rsquo;t. No idea what this actually means for "
            "either team moving forward, but holy shit is Bo Nix bad. He "
            "has reverted to Pumpkin Mode. Or actually I guess Turkey Mode? "
            "I don&rsquo;t know, we&rsquo;ll see if this is a trend.",

            "Alright, onto Sunday! Another hilarious storyline here, as "
            "Minnesota traveled to Atlanta. The Falcons lost badly and "
            "essentially paid Kirk Cousins $8,000,000 to kick their ass. "
            "Add in the fact that ol&rsquo; Kirko was thanking the Atlanta "
            "equipment staff for baked goods that they brought him in his "
            "postgame press conference just to rub a little more dirt in "
            "that wound. Further driving home Atlanta&rsquo;s "
            "embarrassment, their own QB, Michael Penix Jr., who they "
            "replaced Cousins with, is genuinely horrible, and that&rsquo;s "
            "enough to jump ship if you&rsquo;re a Falcons fan. Minnesota "
            "is good, Atlanta is bad, those are the outlooks.",

            "In our only overtime matchup of the week, the lowly Baltimore "
            "Ravens nearly knocked the wind out of Houston in a much "
            "closer-than-anticipated Sunday morning game. QB Jacoby "
            "Brissett has this offense inspired, no one more so than WR Zay "
            "Flowers, who looked like he was ready to fully ascend to "
            "superstardom at the beginning of the year but has cooled off "
            "considerably due to the Ravens&rsquo; quarterbacking carousel "
            "and injury. Flowers was great in this one, but the real story "
            "is Houston&rsquo;s offense. QB CJ Stroud is amazing. I&rsquo;m "
            "a broken record at this point, you hear it from me every damn "
            "week. Give him the MVP. I don&rsquo;t care that they&rsquo;re "
            "5-6, if you can&rsquo;t give the award to Brian Flores, give "
            "it to Stroud. It&rsquo;s the eye test, baby! Houston is 4-2 in "
            "their last six games and is looking to sneak into the "
            "postseason after a putrid start to 2026.",

            "Jaguars / Titans is next, I guess they can&rsquo;t all be "
            "winners, right? The Jaguars got it done without the services "
            "of WR1 Parker Washington or RB1 Bhayshul Tuten, scoring 37 "
            "points against a cheesecloth Tennessee defense. Former "
            "Washington Commander RB Chris Rodriguez Jr. scored three "
            "touchdowns in this one! That&rsquo;s frustrating for me, but "
            "very encouraging if you are a Jaguars fan. Rodriguez is a "
            "gamer, a super tough runner that I&rsquo;m very happy to see "
            "getting success down in Florida. The sky is the limit for this "
            "Jacksonville squad, if they can get back to full strength come "
            "playoff time I don&rsquo;t know if I would pick anyone to beat "
            "them outside of maybe San Francisco or Chicago. Or Buffalo. I "
            "guess this is why I do the power rankings, huh?",

            "Moving right along to an AFC East clash of the titans, where "
            "the Super Bowl favorite New York Jets took on the other Super "
            "Bowl favorite Miami Dolphins. Yeah, I know, not necessarily a "
            "game you had circled on your TV guide on Sunday. This one "
            "wasn&rsquo;t all bad though, as Geno Smith continued to show "
            "that he might be a better quarterback than Josh Allen, "
            "completing nearly 65% of his passes for 243 yards and a score. "
            "The addition of WR Adonai Mitchell, who scored that touchdown "
            "on a long Smith bomb, gives the Jets a very nice receiving "
            "corps. I know the Jets only have four wins, but I have seen a "
            "lot to be excited about for this team. Lord knows their "
            "fanbase needs it. Rookie edge rusher David Bailey notched two "
            "more sacks on Sunday, that&rsquo;s four in his last two games "
            "and his season total now sits at 11.5, tied for the best mark "
            "in football. An A+ first round selection for GM Darren Mougey.",

            "In rainy southwestern Ohio, the Bengals grinded out an ugly "
            "win over the Saints. The weather certainly played a "
            "contributing factor, but Cincinnati fans are likely getting a "
            "bit nervous after two straight subpar performances from their "
            "high-octane passing attack. Burrow has regressed slightly from "
            "his MVP pace as of late, but I think the Bengals are going to "
            "be just fine. This defense is nails and can bail the offense "
            "out in games when things aren&rsquo;t going their way, which "
            "is a sentence that I have never written before about this "
            "team. At the end of the day, a double-digit win is a "
            "double-digit win, and W&rsquo;s are difficult to come by "
            "against any team in this league. Unless you&rsquo;re playing "
            "the Chargers.",

            "Speaking of the Chargers, one of the least exciting possible "
            "matchups actually gave us some offensive fireworks when the "
            "Patriots flew across the country to play LA. New England "
            "backup QB Tommy DeVito was very efficient in his first start "
            "of the year filling in for Drake Maye, and led the Patriot "
            "offense to 35 points in a blowout win vs. a Chargers team that "
            "has no answers. RB Rhamondre Stevenson scored four times, and "
            "the New England defense stifled QB DJ Uiagalelei, who himself "
            "was serving in Justin Herbert&rsquo;s stead to much less "
            "effect than DeVito. I don&rsquo;t think the outcome "
            "would&rsquo;ve changed much in this one even if Herbert had "
            "suited up, as Los Angeles was outcoached in all three phases "
            "for the entire afternoon.",

            "Another stinker on paper that was very exciting in practice "
            "was Colts-Giants. Who knew that giving a shot to your unicorn "
            "quarterbacking project could actually work out in your benefit "
            "as a team with nothing to play for? Indy finally handed the "
            "offense over to QB Anthony Richardson Sr. and the results were "
            "immediate. Richardson is not an elite player, but he raises "
            "the ceiling of this offense considerably even if he also "
            "lowers their floor. The Colts were able to get RB Jonathan "
            "Taylor cooking in this one, but eventually lost in a shootout "
            "to the explosive New York offense. New York had four plays of "
            "40+ yards and welcomed WR Xavier Gipson to the fold, who had a "
            "49-yard rushing touchdown to go along with a 67-yard punt "
            "return house call to eventually give the Giants their seventh "
            "win of the season. New York&rsquo;s outlook is still good, but "
            "they are preparing to face an end-of-the-year gauntlet that "
            "will determine whether or not they can win this division for "
            "the first time since 2011.",

            "Down in the desert, the Arizona Cardinals played host to the "
            "Washington Commanders in a very strange affair. Arizona QB "
            "Josh Johnson, who was suiting up for his 16th NFL team, threw "
            "three first-half interceptions and looked determined to throw "
            "at least two more before eventually getting benched for young "
            "QB Kedon Slovis. Slovis provided a spark at the end of this "
            "game with a great touchdown pass to TE Trey McBride, but it "
            "was too little too late for the Cardinals. Six forced "
            "turnovers by Washington&rsquo;s defense and special teams was "
            "the key to victory in this one. The emergence of the "
            "Commanders defense recently is the story in the nation&rsquo;s "
            "capital, as DC Daronte Jones has turned one of the worst units "
            "in the league into a top-half group. The offense was largely "
            "unable to generate much off of these turnovers however, and "
            "will need to look much sharper down the stretch if they want "
            "to actually make any noise in January. Washington has the best "
            "turnover margin in football (+12) and takes on Tennessee next "
            "week to get over .500 after starting the year out 1-4-1.",

            "In what was one of my most anticipated games of the week, the "
            "Seahawks went down to the Bay Area for the first time since "
            "hoisting the Lombardi Trophy in that same stadium last "
            "February. The San Francisco 49ers had a bitter taste in their "
            "mouth from watching their most hated rival win a Super Bowl in "
            "their house, but came out flat in the first half and watched "
            "WR Jaxon Smith-Njigba and the Seahawks take a 17-3 lead into "
            "halftime. In the second half, though, the script flipped, and "
            "it was all 49ers the whole rest of the way, outscoring Seattle "
            "17-0 and winning a very tight division game by three points to "
            "get to 10-1 and cement their grip on the NFC West. Seattle is "
            "certainly a good team with a roster capable of repeating as "
            "league champions, but the 2026 iteration of QB Sam Darnold "
            "lowers the ceiling of this Seahawks squad to something like "
            "10-7 at best. Darnold has been dreadful this year, and I would "
            "be shocked if HC Mike Macdonald did not hand the keys to the "
            "car over to QB Drew Lock next week. San Francisco gets another "
            "signature win and further strengthens their case as the "
            "league&rsquo;s Super Bowl favorite.",

            "Sunday night saw the most likable quarterback in the league "
            "competing against the least likable quarterback in the league. "
            "Safe to say that the good guys ended up winning in this one, "
            "as Vegas and rookie QB Fernando Mendoza got their fifth win of "
            "a very up-and-down season. I&rsquo;m not going to celebrate "
            "Browns&rsquo; QB Deshaun Watson getting injured in the fourth "
            "quarter, but I would like to point out as a fan that the "
            "juxtaposition of NBC showing Mendoza praying on the sideline "
            "immediately followed up with Watson&rsquo;s gruesome leg "
            "injury really tickled me. I don&rsquo;t feel bad for Watson. "
            "This injury will end his season, and likely his career. Cry me "
            "a river. I haven&rsquo;t been shy about my feelings about "
            "Watson this year on the football field, but this is a truly "
            "despotic human who does not deserve to make hundreds of "
            "millions of dollars playing a game on Sundays. "
            "Cleveland&rsquo;s season is effectively over.",

            "Finally, we go down to sunny Florida, where a Sou&rsquo;Easter "
            "(I&rsquo;m trademarking that) drenched the field in Tampa on "
            "Monday night. Bryce Young and the Panthers did not get the "
            "memo that the weather was bad, scoring 38 points on their "
            "rivals by way of WR Jalen Coker&rsquo;s nearly 200 receiving "
            "yards (and a touchdown) and RB Chuba Hubbard&rsquo;s nearly "
            "200 rushing yards (and three touchdowns!). The Buccaneers are "
            "rudderless, as the regression of QB Baker Mayfield can no "
            "longer be hand-waved away as he returns from injury. He said "
            "as much in the post-game presser last night, although in much "
            "more colorful language. Carolina rolled their way to a "
            "three-game lead in the NFC South, and no one in their "
            "below-average division will be able to catch them with six "
            "games left to play.",

            "There you have it! I had a lot of fun writing this one, thanks "
            "for following along for yet another week of ball. I hope "
            "everyone had a very nice Thanksgiving and was able to spend "
            "some quality time with their loved ones over the last week or "
            "so. Here&rsquo;s hoping we get some more weeks like this as we "
            "head into the home stretch!",
        ],
    ),
    dict(
        slug="bake-or-shake-week-12",
        kind="Bake or Shake",
        title="Bake or Shake",
        author="Nate Kjormoe",
        date="Week 12",
        team="buccaneers",
        body=[
            {"img": [("nate-smoke-week-12.jpg", "Nate Kjormoe sitting in a creamsicle Mayfield number 6 jersey and a bucket hat, cigarette going", "50% 0%")]},

            "Well my friends, it&rsquo;s been a while since we last "
            "discussed the great Baker Mayfield. Firstly, my fearless "
            "leader and editor forgot to post my week fucking 9 Bake or "
            "Shake&hellip;. Thanks Adam. Don&rsquo;t fret however, "
            "it&rsquo;s on the site now if you&rsquo;d like to read. "
            "Secondly, Baker had a much-needed bye week for week 10. And "
            "last but not least, I just didn&rsquo;t do week 11, so I "
            "can&rsquo;t put all the blame on Adam. But here we are my dear "
            "readers, week 12 and oh boy, we got ourselves a hell of a "
            "BAKE!",

            "LMAO, you thought, I&rsquo;m not blind. Nope, we have "
            "ourselves another SHAKE for my boy Baker. Man, Ima be out of a "
            "job soon (thank fuck).",

            "When I started this column I knew weeks 1-3 were bad. But I "
            "had full confidence moving forward that Baker was going to "
            "return from his injury and light it up like he did in 2025, "
            "but even the three blind mice could see that has not been the "
            "case. And it has been hard to watch, even for a die-hard "
            "Bakerer like myself.",

            "Week 12 did bring some excitement I won&rsquo;t deny it. "
            "Honestly based on my week 8 standards, this one should be a "
            "BAKE. But I can&rsquo;t keep lying to myself, or you. This "
            "game against the Panthers just isn&rsquo;t going to cut it. "
            "Now Baker&rsquo;s stat line truly isn&rsquo;t bad. My man "
            "threw for 323 yards, going 31/46 at a 67.4% completion rate. "
            "The boy even threw an 8-yard touchdown to the young buck "
            "Egbuka! But Baker also had two interceptions, and they were "
            "interceptions in critical moments too, especially the first "
            "one&hellip; Baker was also sacked 6 times! This would sound "
            "like a lot, unless you&rsquo;re a Seahawks fan and watched Sam "
            "Darnold get sacked 9 times.",

            "At some point Baker needs to step up and lead this team, like "
            "he has so many times before. I know he can, he knows he can, "
            "me and him just need to prove to everyone else he can. So "
            "until Baker has a true BAKE, I&rsquo;m not getting cute. And "
            "I&rsquo;m not calling 0 completion games a Bake anymore just "
            "for kicks and gigs.",

            "Now while there were some impressive plays from Baker this "
            "game, that&rsquo;s not the focus of this column. We already "
            "decided it was a SHAKE, so I&rsquo;d like to dive into why "
            "this season has taken such a turn. Because there is a "
            "difference between Baker playing poorly, and the Buccaneers "
            "putting Baker in a position to fail.",

            "There are 4 main points we should examine today. I&rsquo;ll "
            "start with the first, offensive coordinator turnover. "
            "Throughout Baker&rsquo;s career he has had a new offensive "
            "coordinator almost every year. That is truly astounding "
            "inconsistency. Based on historical data from the NFL "
            "Occupational Mobility Report, Baker has experienced "
            "approximately 2.4 times the average rate of offensive "
            "coordinator turnover during his career. In 2023 Baker had Dave "
            "Canales, 2024 Liam Coen, 2025 Josh Grizzard, and in 2026 he "
            "has Zac Robinson. Every time Baker establishes some continuity "
            "in Tampa, he&rsquo;s forced to adjust to a new coordinator. "
            "And under Robinson the offense has regressed significantly. "
            "Under Grizzard Tampa averaged 205 net passing yards per game, "
            "but under Robinson it&rsquo;s down to 155 yards. That&rsquo;s "
            "roughly a 25% decline in passing production, with even head "
            "coach Todd Bowles acknowledging the passing game has gotten "
            "worse.",

            "Like Todd Bowles&rsquo; opinion even matters, man&rsquo;s "
            "going to be out of a job after this season.",

            "Following this trend of OC inconsistency, my second reason is "
            "offensive play-calling. There&rsquo;s some clear issues with "
            "Robinson this season. As highlighted in film analysis by James "
            "Yarcho of Locked On Bucs, there are things like plays coming "
            "in late, which limits Baker&rsquo;s ability to make pre-snap "
            "adjustments. Play designs that direct Baker&rsquo;s initial "
            "reads away from open receivers. Questionable schematic "
            "decisions that don&rsquo;t fit with Baker&rsquo;s strengths. "
            "And inconsistent pass protection.",

            "So really, Baker&rsquo;s just being locked in a basement and "
            "forced to eat the only thing available&hellip; SHIT.",

            "The third reason, which I touched on briefly, is Baker&rsquo;s "
            "offensive line play. Through 11 games Tampa has surrendered 37 "
            "sacks. Yes, 37! That&rsquo;s about 3.36 sacks per game, which "
            "ranks 29th out of 32 NFL teams for sacks allowed. What&rsquo;s "
            "truly frustrating is that the offensive line has been "
            "relatively healthy for the majority of the season, "
            "they&rsquo;re just garbage.",

            "Does Baker have something to contribute to the sack problem? "
            "No, certainly not, fuck you&hellip;",

            "Lastly, we have to look at Baker&rsquo;s injuries this season. "
            "In week 3 Baker suffered a brutal thumb injury to his throwing "
            "hand which caused him to miss 3 games. He then had a "
            "subsequent foot sprain. And after watching Baker in this week "
            "12 performance, I wouldn&rsquo;t be surprised if he&rsquo;s "
            "dealing with more than just a foot and hand. But a foot and "
            "hand are serious injuries. One affects throwing capabilities, "
            "and the other affects mobility. Both of which are "
            "Baker&rsquo;s calling cards.",

            "So Baker is truly facing some serious adversity this year. But "
            "he&rsquo;s fighting through as he always does, which is why I "
            "love this man. I didn&rsquo;t even dive into the defensive "
            "collapse or the poor WR play and availability. Both things "
            "I&rsquo;ve touched on before.",

            "So, has he had a great season? No, no he has not. Is he still "
            "the most fun QB to watch in the league? Yes, yes he is. If you "
            "enjoy pure chaos that is.",

            "Now in week 13 Baker has a great opportunity playing the "
            "Chargers. Possibly the worst team in the league. I foresee a "
            "great get-right game for our boy, and from that point, there "
            "is no limit.",

            "But for week 12, we have ourselves a disappointing SHAKE.",

            "<em>Ya boi, Nathanael Kjormoe</em>",

            "<em>If Baker can&rsquo;t do it against the Chargers, hold onto "
            "your butts, because we got a problem.</em>",
        ],
    ),
    dict(
        slug="state-of-the-football-week-11",
        kind="State of the Football",
        title="State of the Football",
        sub="Week 11",
        author="Adam Long",
        date="Week 11",
        body=[
            {"img": [("cook-bills-miami-run.jpg", "A Buffalo ball carrier breaks into the open against Miami, the rest of the field a blur around him", "40% 50%")]},

            "So, Week 11 has come and gone and no, the Los Angeles Chargers "
            "have not built any momentum after snagging their first W of "
            "the season last week. Conversely, the Bills and 49ers have not "
            "lost any momentum, becoming the first teams to get to the 9-1 "
            "mark on Sunday, both teams making good on their lofty "
            "preseason aspirations by dominating opponents week in and week "
            "out. Let&rsquo;s get into my recap of every single game from "
            "Week 11.",

            "First, an AFC South Texas-sized showdown on Thursday. Maybe "
            "showdown isn&rsquo;t the right word, this game between the "
            "Texans and the Colts was over as soon as it started. "
            "Houston&rsquo;s defense suffocated QB Daniel Jones so brutally "
            "that Indianapolis&rsquo; front office had no choice but to "
            "waive him the next day. Houston rolled over their division "
            "rival 26-3, one of the most complete victories for any team at "
            "any point this season. Both sides of the ball were firing on "
            "all cylinders in this one, and Houston now faces a steep, yet "
            "not impossible climb back into postseason relevancy.",

            "A windy, rainy day in Chicago saw the Bears grab their eighth "
            "win of the season against the lowly Saints in a game that was "
            "a lot less close than the final score would have it appear. QB "
            "Caleb Williams was efficient in the win, getting the ball out "
            "quickly against a New Orleans pass rush that has quietly "
            "blossomed into one of the most effective units in football. "
            "The bigger story in this one was Chicago&rsquo;s pass rush, "
            "which bagged QB Tyler Shough on six separate occasions. Big "
            "ups to newcomer DT Jeffery Simmons, who had three sacks of his "
            "own on Sunday morning. The Bears have now won five straight "
            "and are in a dogfight with Detroit for the division.",

            "Tampa Bay and Detroit met in the Motor City, where the "
            "Buccaneers&rsquo; vaunted defense was no match for the "
            "firepower of Jared Goff and Co. RB Jahmyr Gibbs continued his "
            "historic season, and he also broke the record for most "
            "touchdowns scored in a player&rsquo;s first four seasons (64, "
            "breaking Terrell Davis&rsquo; 61). Gibbs still has half the "
            "season left. The Buccaneers were largely unable to get "
            "anything going offensively against the surprisingly stout "
            "Aidan Hutchinson-less Lion defense. The Lions improve to 8-2, "
            "firmly in control of their own destiny in the NFC North.",

            "The Carolina Panthers and Baltimore Ravens competed in an "
            "instant classic on Sunday afternoon, a back and forth affair "
            "that saw Bryce Young and Carolina eventually emerge victorious "
            "by way of a 35-33 shootout victory. This was absolutely my "
            "game of the week pick until Monday night rolled around, and a "
            "huge shoutout to Young and the Keep Pounding Crew as Carolina "
            "improved to 5-5 and are now two games ahead in the dumpster "
            "fire that is the NFC South. With all NFC East teams winning "
            "this week, the crown for worst division in football now falls "
            "squarely on the NFC South. It&rsquo;s yours to lose, Panthers "
            "fans!",

            "The Dolphins and Bills played in an AFC East snoozefest early "
            "on Sunday, a game where Miami QB Kyle McCord was entirely "
            "ineffective versus a quickly improving Buffalo defense. "
            "Bills&rsquo; QB Josh Allen has the Bills cruising, as they are "
            "currently tied with San Francisco for the league&rsquo;s best "
            "record at 9-1. Allen&rsquo;s penchant for turning the ball "
            "over will likely hold him back from a second MVP award in "
            "2026, but the gelling of the Buffalo defense will put the "
            "Bills in their best position for a Super Bowl title in recent "
            "memory come January. I have little to say about the Miami "
            "Dolphins, aside from that there is no competent quarterback on "
            "the roster. Carr, Mensah, or Mestemaker, Fins fans?",

            "Dak Prescott and the Dallas Cowboys had a very fun Sunday "
            "afternoon, beating up on the hapless Tennessee Titans en route "
            "to putting up a 50 burger. 51-30 was the final in this one, "
            "but Dallas should not be celebrating too hard after a win like "
            "this. Tennessee has had one of the least explosive offenses in "
            "the league for the last two years, and the way they let the "
            "Titans score 30 points in this one was genuinely inexcusable. "
            "A long touchdown from rookie WR Carnell Tate and a ridiculous "
            "ad-lib touchdown pass from QB Cam Ward in the waning seconds "
            "will certainly show up on the highlight reel, but these two "
            "plays specifically are a microcosm of the Cowboy defense as a "
            "whole. Just not good enough for professional football. Dallas "
            "is still alive in the NFC East but has zero chance if they "
            "can&rsquo;t fix the defense.",

            "In another blowout victory, the Kansas City Chiefs gave it to "
            "the Arizona Cardinals 34-7. QB Patrick Mahomes II and TE "
            "Travis Kelce were partying in the end zone like it was 2023. "
            "This team is quietly 8-2, and has now outscored their last "
            "three opponents 104-32. Regardless of the quality of their "
            "opponents, the Chiefs are probably the hottest team in the "
            "league as of this moment in time and have a real shot of "
            "getting back to the top of the mountain, especially "
            "considering how well the defense is playing and the addition "
            "of WR Josh Downs. For Arizona, time to see what young pieces "
            "you have down the stretch. This team will not win another "
            "football game this year.",

            "The Battle of Pennsylvania took place at the Linc, a truly "
            "horrid affair that saw Philly snapping their seven-game losing "
            "skid. QB Joe Milton III got his first NFL win, and was "
            "serviceable against a Steeler defense that is great one week "
            "and terrible the next. Very difficult to get a read on this "
            "club as they are 6-4, but I think they are probably the worst "
            "team in the league with a winning record. The acquisition of "
            "WR DK Metcalf has finally exploded spectacularly for "
            "Pittsburgh, as he had the same number of unsportsmanlike "
            "conduct penalties (2) as he did yards (2), and was ejected "
            "before halftime. For Philly, nice job not going 2-15.",

            "The Jets and Chargers played a pretty great game despite both "
            "teams&rsquo; records, but ultimately it was Gang Green that "
            "came out on top in a very topsy turvy affair. Los Angeles QB "
            "Justin Herbert had his first not awful game of the season, "
            "accounting for three touchdowns and zero turnovers. He was "
            "thoroughly outdueled, however, by QB Geno Smith who led his "
            "Jets team to their third win of the season after getting "
            "knocked out of last week&rsquo;s contest. Smith has quietly "
            "been excellent this season, completing nearly 70% of his "
            "passes for 15 touchdowns and only three interceptions. "
            "Smith&rsquo;s under-the-radar success just shows how hard it "
            "is to build a winning team in this league, as his stats are "
            "significantly better than someone like Josh Allen, but the "
            "Bills&rsquo; and Jets&rsquo; records are nearly inverted.",

            "A very fun AFC West matchup in Mile High, where rookie QB "
            "Fernando Mendoza performed admirably in his second career "
            "start. Unfortunately for Mendoza, he has had his first two "
            "career starts against what are arguably the two best defenses "
            "in the league. Seattle had him underwater in Week 10, but he "
            "was able to make some strides against a very tough Denver "
            "defense, specifically targeting RB Ashton Jeanty in relief of "
            "All World TE Brock Bowers. Mendoza may not get many wins this "
            "year, but he has already shown that he is absolutely the guy "
            "in Vegas. For Denver, good teams win close games, and the "
            "Broncos pulled away at the end to win by two touchdowns. This "
            "very well may be the most complete team in the AFC, as long as "
            "the offense is scoring like they have been lately.",

            "In what was the most surprising result of the month, the New "
            "York Giants toppled the red-hot Jacksonville Jaguars, just "
            "like everybody predicted. I am finally willing to admit that "
            "the Giants&rsquo; 6-3-1 record is no longer a fluke, as the "
            "Jaguars looked genuinely unbeatable until Sunday. NYG QB JJ "
            "McCarthy has been extremely effective leading this "
            "high-powered offense, and the Giants&rsquo; investments in "
            "their pass rush over the last half decade through the draft "
            "are finally starting to pay significant dividends. Carter, "
            "Reese, Thibodeaux, Reader. Add back in Brian Burns once he "
            "returns from injury, and this is one of the most intimidating "
            "front sevens in football.",

            "Down in Mexico City, the San Francisco 49ers showed that they "
            "are not only the league&rsquo;s best team, but are also "
            "undoubtedly the best international team in football, beating "
            "the piss out of the Minnesota Vikings 35-10. This was the "
            "Vikings&rsquo; first time this season allowing more than 23 "
            "points, as 49er QB Brock Purdy was not intimidated in the "
            "slightest by the Purple People Eaters. He has been excellent "
            "this season and would likely be the MVP frontrunner if not for "
            "a man called Burrow. Regardless, a four-score victory over the "
            "best defense in football rockets San Francisco back to the top "
            "of my power rankings.",

            "For more information on the greatest game played in the 2026 "
            "regular season, <a "
            "href=\"/posts/daniels-deserves-your-apology\">click here</a>.",

            "What a week! I&rsquo;m on cloud nine after watching that "
            "Monday night game. I live and breathe for upsets in this "
            "league, and it never feels sweeter than when it&rsquo;s your "
            "own team winning a nail-biter against a real contender. "
            "Can&rsquo;t wait for next week!",
        ],
    ),
    dict(
        slug="daniels-deserves-your-apology",
        kind="Game of the Week",
        title="Jayden Daniels Deserves Your Apology",
        sub="But he sure as hell doesn&rsquo;t need it",
        author="Adam Long",
        date="Week 11",
        teams=("bengals", "commanders"),
        records=("7-2", "3-5-1"),
        venue="Northwest Stadium, Landover, Maryland",
        body=[
            {"img": [("daniels-bengals-throw.jpg", "Jayden Daniels releases a pass against Cincinnati under the lights in Landover", "50% 40%")]},

            "All I&rsquo;ve heard all year is that this kid just "
            "doesn&rsquo;t have it. I&rsquo;ve heard it all before, so let "
            "me take the words out of your mouth for you. He&rsquo;s too "
            "injury prone, he can&rsquo;t come up in the clutch, he "
            "can&rsquo;t lead this team to victory. Yeah, he was great as a "
            "rookie, but what&rsquo;s he done since then? 5-12 record last "
            "season in a year where he missed more than half the games due "
            "to a gruesome elbow injury? 2-4-1 record as a starter in 2026? "
            "Yeah, he&rsquo;s washed. Yeah, he isn&rsquo;t an NFL star. "
            "Yeah, he&rsquo;s a one-year wonder. HOW DO YOU LOOK NOW?!?!",

            "Jayden Daniels just put the entire NFL on notice. He has "
            "quietly been outstanding this season. He has committed three "
            "turnovers on the season to twelve touchdowns, and is "
            "completing 65% of his passes for a passer rating of just over "
            "96. But the wins have not been piling up for the Commanders, a "
            "season thought lost early due to coaching mishaps and a comedy "
            "of mental errors. Now sitting at 4-5-1 after Monday "
            "night&rsquo;s win against the vaunted Cincinnati Bengals, the "
            "Commanders have won three of their last four games and are now "
            "firmly in the hunt for the playoffs after starting the year "
            "out ice cold. Aside from the rapid ascension of first year "
            "defensive coordinator Daronte Jones into the second coming of "
            "Brian Flores, the recent success of this football team can be "
            "attributed in near entirety to the play of Jayden Daniels. "
            "I&rsquo;m not sure why this is coming as a surprise to any of "
            "you. Do you not watch this guy play? When he is on the field, "
            "he is truly among the elite quarterbacking talents in "
            "football.",

            "The Bengals are a good team. Joe Burrow is a great "
            "quarterback, and is likely in the fast lane for his first MVP "
            "award and a deep playoff run. Cincinnati came to the "
            "nation&rsquo;s capital not expecting a fight, and that "
            "complacency is exactly what squandered their five-game win "
            "streak on a rainy night outside DC. This Commanders defense "
            "was suffocating when it mattered, getting consistent pressure "
            "on Burrow and keeping a lid on the best WR duo in football "
            "(for the most part) of Ja&rsquo;Marr Chase and Tee Higgins. "
            "These two guys only combined for 86 total yards and a score, "
            "less than they are averaging individually. The Commanders did "
            "this without their best corner Amik Robertson, which further "
            "shows the encouraging signs that Jones is developing this "
            "defense into a real unit.",

            "The defense did almost enough to get this win outright, but a "
            "chance to seal the victory slipped through rookie LB Sonny "
            "Styles&rsquo; hands in the waning minute, as Burrow drove his "
            "team down the field and Bengals&rsquo; K Evan McPherson nailed "
            "what would&rsquo;ve been the game winner with :46 ticks "
            "remaining. Cincinnati fans breathed a sigh of relief, as "
            "surely the game was won. The Commanders had no timeouts, and "
            "especially considering all of the clock management snafus from "
            "October, would have no chance to get their own kicker into "
            "position to win.",

            "No one told Jayden Daniels that the Commanders lost on "
            "McPherson&rsquo;s field goal. So he casually trotted onto the "
            "field and hit rookie WR Antonio Williams for two massive "
            "gains, one for 22 and the next for 42. He sprinted down the "
            "field and spiked the ball to set up a 26-yard field goal try "
            "for rookie K Drew Stevens, which Stevens drilled to win the "
            "game as time expired. This is what Jayden Daniels does. He "
            "beats you when the lights are the brightest, and he is the "
            "savior that we Washington fans have waited for at least my "
            "entire lifetime. This game is a small sample of the magic that "
            "Daniels can provide to a team, a fanbase, an entire community. "
            "With Tennessee and Arizona next up, Daniels and the Commanders "
            "can absolutely replicate their Cinderella run of 2024. They "
            "just need to let #5 keep on doing his thing.",
        ],
    ),
    dict(
        slug="state-of-the-football-week-10",
        kind="State of the Football",
        title="State of the Football",
        sub="Week 10",
        author="Adam Long",
        date="Week 10",
        body=[
            {"img": [("bengals-steelers-snf.jpg", "Cincinnati defenders celebrate a stop against Pittsburgh under the lights", "50% 45%")]},

            "Here we are, we have arrived! The glorious midpoint(ish) of "
            "the 2026-27 NFL Football Season. How&rsquo;s your favorite "
            "team doing? Good? Bad? Ready for next year? I hear you. "
            "How&rsquo;s your fantasy football team doing? Terrible? Me "
            "too. Let&rsquo;s jump into an action (and injury) packed week "
            "of ball.",

            "A brutal Nor&rsquo;easter swept through the upper right of our "
            "country this past weekend, and it started Thursday night in "
            "New Jersey. Pounding rain met the visiting Washington "
            "Commanders as they traveled to play against their hated rival, "
            "the New York Giants. Slow going early in this one until "
            "fireworks in the second half by Washington QB Jayden Daniels "
            "propelled the beleaguered Commanders to a much-needed victory. "
            "Despite two would-be game sealing interceptions by New "
            "York&rsquo;s opportunistic defense (Daniels&rsquo; first "
            "interceptions thrown this season), Washington&rsquo;s defense "
            "stood tall and gave Daniels and Company room to drive down the "
            "field in the waning minutes, where #5 fired a strike over the "
            "middle to WR Stefon Diggs for a game winning house call. The "
            "Commies improved to 3-5-1 and the glimmer of postseason hope "
            "remains&hellip; for New York, they stay atop the NFC East "
            "albeit with a slimmer margin, and the season outlook is still "
            "positive. Jayden Daniels has still never lost to the New York "
            "Giants.",

            "To the biergartens of Munich we go! The Lions battled the "
            "Patriots in Germany Sunday, a one-sided affair where "
            "Lions&rsquo; RB Jahmyr Gibbs had his way with a New England "
            "defense that has been in a freefall as of late. Gibbs went for "
            "250+ yards from scrimmage along with three total touchdowns, "
            "and became the first runner to eclipse the 1000-yard rushing "
            "mark this season (He ends this week with 1000 yards on the "
            "nose). The real story from this game, unfortunately, was that "
            "the Axis Injury Menace was alive and well, victimizing "
            "Patriots QB Drake Maye (ankle, likely done for the year), and "
            "Lions DE Aidan Hutchinson (ACL, certainly done for the year). "
            "Both of these clubs suffered major setbacks this week, "
            "although if the Lions offense can remain as explosive as they "
            "have this season they may still have a fighting chance.",

            "Down in Louisiana, an NFC South matchup between the Saints and "
            "Panthers took place (whoopee!). Move over NFC East, this is "
            "the worst division in football. Carolina took sole possession "
            "of the top seed in the division by narrowly beating the "
            "Saints, improving to 4-5 after some last second heroics from "
            "their K Ryan Fitzgerald. The rest of the NFC South has roughly "
            "the same record, all at either 3-6 or 3-7. Tough sledding. "
            "This is Carolina&rsquo;s division to lose, although the team "
            "has regressed somewhat following a slew of injuries to their "
            "offensive line and secondary. QB Bryce Young was serviceable "
            "but has yet to return to the peaks we saw from him during the "
            "first month or so of the season. New Orleans is getting "
            "fantastic production from their pass rushing unit (EDGE Carl "
            "Granderson and DE Chase Young are both top 4 in the league in "
            "sacks), but lack any ability to run the football on offense.",

            "I don&rsquo;t have a ton to say on the Dolphins and Colts "
            "game. Can&rsquo;t imagine anyone faulting me for that. For "
            "Indianapolis, who got the win over Miami 24-22, that&rsquo;s "
            "nice. 2-15 would&rsquo;ve been rough. Especially considering "
            "you just lost all of your best players (not named Jonathan "
            "Taylor) and your WR1 is Laquon Treadwell. Miami is innocent in "
            "this loss specifically, as they had to roll with the young "
            "Syracuse product QB Kyle McCord, who was surprisingly "
            "competent during his first career start. Both of these teams "
            "will hold top 10 draft picks by season&rsquo;s end. Something "
            "that impresses me about the Dolphins is how feisty this team "
            "can be at times, especially considering that eight of their "
            "starting 22 players are rookies (!).",

            "The Browns and Texans met in I-Don&rsquo;t-Believeland, where "
            "QB Deshaun Watson had me screaming at my television set all "
            "morning. I fucking hate that guy. I refuse to give credit "
            "where credit is due, although Watson has led a game winning "
            "drive for the Browns six times already this season, accounting "
            "for each of Cleveland&rsquo;s six wins. Houston&rsquo;s "
            "offense looked unstoppable until the second half, when Coach "
            "of the Year candidate Todd Monken whipped his Browns team into "
            "shape and outplayed the Texans soundly to keep pace in a tough "
            "AFC North division. For Houston, it&rsquo;s a Murphy&rsquo;s "
            "Law situation in 2026. This team is just not very good at "
            "winning games, and although their roster remains one of the "
            "best in football, the best teams in football actually know how "
            "to win games. Even more difficult for Texans&rsquo; fans to "
            "stomach is the fact that QB CJ Stroud is playing the best "
            "football of his career and would likely garner at least one "
            "MVP vote if the season ended today.",

            "The savior has returned to Minnesota. I predicted big things "
            "from QB Kirk Cousins after the news that he had been traded "
            "back to the Vikings last week, and in one game back in the "
            "Purple and Gold, he has certainly delivered. Although his "
            "statline wasn&rsquo;t eye-popping, the impact that serviceable "
            "quarterbacking has made to this football team is. Minnesota "
            "went into Lambeau Field and put belt to the rival Packers, "
            "absolutely dismantling one of the hottest teams in the league "
            "to the tune of 30-10. A league-average offense, which Cousins "
            "will likely deliver and then some, turns Minnesota from a "
            "question mark into a legitimate juggernaut capable of bringing "
            "the Twin Cities their first-ever Lombardi Trophy.",

            "In a snoozer of an AFC South matchup, the Jaguars beat up on "
            "the lowly Titans by a final score of 40-23. HC Liam Coen has "
            "things rocking in Duval, with a record of 19-7 since taking "
            "over head coaching duties for the Jags. At 7-2, with the rest "
            "of the teams in their division holding either three or one "
            "win(s), Jacksonville has locked up the AFC South at the "
            "halfway mark. This team is really, really, really good. The "
            "defense is elite, and the additions they made at the deadline "
            "make that unit much better. The offense is explosive, and QB "
            "Trevor Lawrence is third in the league in touchdown passes and "
            "is also likely garnering some MVP consideration. Is it high "
            "time the Jaguars make their first Super Bowl appearance in "
            "franchise history? Time will tell, but I wouldn&rsquo;t be the "
            "one to bet against it.",

            "In another AFC stinker, the Bills beat up on the Jets on the "
            "road. QB Josh Allen was great in this one, and continues his "
            "absurd stretch on the ground. Allen currently has 11 rushing "
            "touchdowns this season, tied for the best number in football. "
            "Allen plays quarterback! Buffalo improves to 8-1 and like the "
            "Jaguars, has high hopes for their own first Super Bowl title. "
            "For the Jets, womp womp. This team is awful, especially "
            "considering the loss of QB Geno Smith who went down with an "
            "ankle injury. His status is to-be-determined, and rookie QB "
            "Cade Klubnik lowers the ceiling of this offense significantly. "
            "The Jets will finish the season as one of the league&rsquo;s "
            "worst teams.",

            "And yes, you guessed it, next up is another bad football game. "
            "Things have finally begun to make sense halfway through the "
            "year, and good teams are beating bad teams pretty "
            "consistently. The Chiefs are a good team, and beat up on the "
            "Falcons, who are a bad team. The arrival of WR Josh Downs "
            "gives QB Patrick Mahomes II a true gamebreaker, and breathes "
            "life into a team that has lost some steam down the stretch. "
            "The Falcons are no longer a mystery, as the play of QB Michael "
            "Penix Jr. has shown that he is decisively not the answer "
            "Atlanta&rsquo;s brass thought he was when they selected him in "
            "the top 10 in 2024. Should&rsquo;ve kept Kirko Chainz.",

            "In our last instance of a terrible team getting blown out by a "
            "good (?) team, the Rams went down to Glendale and beat the "
            "Cardinals by four touchdowns. Despite a mess of injuries to "
            "Los Angeles on both sides of the ball, it appears as McVay "
            "finally has this team gelling when it counts. After starting "
            "the year out with a paltry 2-4 record, the Rams have quietly "
            "won four straight to keep their postseason hopes alive in a "
            "very difficult division. Things went from bad to worse in "
            "Arizona, where rookie QB Carson Beck was very bad against the "
            "Rams&rsquo; defense. Which is to be expected, of course, but I "
            "think Cardinals fans were expecting more from the mercurial "
            "former Heisman Trophy candidate. It appears as though Arizona "
            "will be spending their high first round pick on a quarterback "
            "in April.",

            "A little further north in the Southwestern desert, the "
            "Seahawks beat the Raiders 21-13 on Sunday afternoon. Seattle "
            "QB Drew Lock made his fourth start and got his fourth win, a "
            "perfect record to go along with zero interceptions thrown in "
            "those games. It is time for a serious conversation, Seahawks "
            "fans. Lock simply gives your team the best chance to win right "
            "now, if for no other reason than he does not throw the ball to "
            "the other team (as Darnold has a penchant for doing), and he "
            "forces the ball to WR Jaxon Smith-Njigba. JSN is the best "
            "player in football, so this is a compliment. Seattle&rsquo;s "
            "defense had rookie QB Fernando Mendoza in hell during the "
            "second half, where the Raiders offense gained -17 yards.",

            "If you&rsquo;d like to read about what was Week 10&rsquo;s "
            "Game of the Week, a high-flying battle between two historic "
            "rivals, <a href=\"/posts/week-10-49ers-cowboys\">click "
            "here</a>.",

            "Finally, Sunday night put us to sleep with another one-sided "
            "affair between the Cincinnati Bengals and the Pittsburgh "
            "Steelers. Steelers QB Aaron Rodgers will have nightmares about "
            "this Bengals defense for the rest of the season, as he tied a "
            "career mark for longest streak without a completion (0/8) to "
            "start a game. The biggest story of the day was not the "
            "Cincinnati defense (who was incredible), but it was the "
            "offense. We can probably call the MVP race now. Bengals QB Joe "
            "Burrow has accounted for 4+ touchdowns in five straight games "
            "now, a mark that has not been reached since Peyton Manning did "
            "it in Indianapolis in 2004 (Manning rightfully won MVP that "
            "season). Burrow was essentially perfect in this game, and the "
            "gelling of the defense plus having their two star receivers "
            "healthy at the same time has vaulted Cincinnati to the top of "
            "my power rankings for the first time I can remember.",

            "Monday night had everybody fired up and ready to go with one "
            "of the least palatable primetime games of the season. The 0-8 "
            "Chargers took on the 4-5 Ravens (who had dropped four straight "
            "following a stellar start to the year), and actually pulled "
            "out a win! This game was cruel and unusual punishment for "
            "anyone who had the misfortune of watching it. Fireworks were "
            "few and far between in this matchup of two of the "
            "league&rsquo;s absolute worst teams, and me as a fan hated "
            "every second of it. QB Jacoby Brissett is not the answer in "
            "Baltimore, although he did throw for a season high 340 yards. "
            "Chargers QB Justin Herbert completed 12/18 passes for 129 "
            "yards, doing just enough to win. No gold medals from me for "
            "Mr. Herbert tonight, although I&rsquo;m glad the Chargers are "
            "able to escape their nightmare 2026 adventure with at least "
            "one W.",

            "Another week in the books, thanks for tagging along with me "
            "for this recap. I&rsquo;m feeling like the Washington "
            "Commanders can do anything. We can beat anybody! Who we got "
            "next week?? Aaaaand fuck. It&rsquo;s the Bengals.",
        ],
    ),
    dict(
        slug="week-10-49ers-cowboys",
        kind="Game of the Week",
        title="San Francisco 46, Dallas 40",
        author="Adam Long",
        date="Week 10",
        teams=("49ers", "cowboys"),
        records=("8-1", "4-6"),
        venue="AT&amp;T Stadium, Arlington, Texas",
        body=[
            {"img": [("mccaffrey-dallas-run.jpg", "Christian McCaffrey turns upfield with the ball at AT&amp;T Stadium", "45% 42%")]},

            "As an NFL football fan, what is your favorite part of watching "
            "games? Is it following along to see if your fantasy football "
            "team is going to win your first game of the season? Is it "
            "watching some of the best athletes on the planet defying "
            "physics in performing superhuman feats week in and week out? "
            "Is it touchdowns? Mine&rsquo;s touchdowns. I like offense. Sue "
            "me. I&rsquo;ve got a lot of respect for real hard-nosed "
            "defensive play (this is reflected in my power rankings every "
            "week if you don&rsquo;t believe me), and I do get a real kick "
            "out of watching guys like Flores or Spagnuolo put rookie "
            "quarterbacks into meat grinders. But me? I&rsquo;m a yards "
            "guy. A real Big XII football guy, through and through. "
            "Remember that game between Texas Tech Mahomes and Oklahoma "
            "Mayfield like ten years ago when both QBs combined for like "
            "50,000 yards in one game? That was awesome. One time the Cougs "
            "even lost to the UCLA Bruins after they scored 63 points. And "
            "that was less awesome, but still pretty fun to watch. But this "
            "is the NFL! Teams don&rsquo;t do stuff like that in this "
            "league. Total points scored changes from year to year but "
            "generally hovers between 44-46 per game. That is a far cry "
            "from the offensive explosions we see weekly in the NCAA.",

            "On Sunday afternoon, the Cowboys and 49ers did not get the "
            "memo. A 46-40 instant classic, and this one was one of the "
            "only games of the week that had me glued to my television set. "
            "I&rsquo;m not going to run through a traditional "
            "score-by-score recap on this one, because it would take too "
            "long, but I will give you some of the statlines that might "
            "make your eyes pop. 49ers QB Brock Purdy threw for 389 yards "
            "on 22 completions with three touchdown passes. Cowboys QB Dak "
            "Prescott, not to be outdone, threw for 343 yards on 30 "
            "completions with five touchdown passes of his own. Three "
            "different San Francisco players ran for 50+ yards, and WR "
            "Deebo Samuel had a house call from 70 yards out. In a fun "
            "flip-flop stat, RB Christian McCaffrey had a 74-yard receiving "
            "touchdown, as well as a 66 yard receiving touchdown! "
            "That&rsquo;s three (count em!) 65+ yard tuddies, enough for an "
            "entire week of Long Touchdown Enjoyers like myself.",

            "The Dallas offense, or the GOTI (Greatest Offense There Is), "
            "as they like to call themselves, had less explosiveness than "
            "San Francisco but were no less effective, finally living up to "
            "their self-aggrandizing moniker. WR George Pickens stole the "
            "show for the Cowboys. He matched McCaffrey with three "
            "touchdowns himself to go along with his 145 receiving yards. "
            "WR CeeDee Lamb, who has been one of the league&rsquo;s best "
            "players for the last half-decade, had seven catches for 72 "
            "yards and a gravity-defying score of his own. But enough of "
            "boring you with stats (unless you live for this shit, as I "
            "do), let&rsquo;s move on to the other side of the coin.",

            "Both of these defenses were pretty awful on Sunday. In "
            "Dallas&rsquo; case, their defense was historically so. The "
            "Cowboys&rsquo; defense allowed 586 yards, the most yards they "
            "had ever allowed at home in their entire franchise&rsquo;s "
            "tenure. Ha! This has been one of the worst units in football "
            "over the last few years, and Sunday was their shit-tinted "
            "magnum opus. Defensive coordinator Christian Parker needs to "
            "set sail, but far be it from Jerry to admit malpractice, so "
            "the Cowboys will likely keep Parker on staff until 2027. "
            "Dallas falls to 4-6, still alive in one of the league&rsquo;s "
            "worst divisions, but the walls are closing in.",

            "For San Francisco, you can&rsquo;t really be too worried about "
            "improving to 8-1. Especially considering that you nearly "
            "dropped a 50 burger without your best receiver. The defense "
            "was definitely a problem, specifically down the stretch "
            "(Dallas scored 21 points in the fourth quarter), and this is "
            "turning into a worrying trend. A few weeks ago, San Francisco "
            "had the Washington Commanders beaten and bloodied before "
            "halftime, but a second-half meltdown almost allowed Washington "
            "to pull off what would&rsquo;ve been one of the most shocking "
            "upsets of the season. Kyle Shanahan and Raheem Morris need to "
            "figure out how to close teams out more effectively but I would "
            "like to stress the fact that 8-1 is 8-1. The 49ers are the "
            "best team in the NFC, and it appears as though the road to the "
            "Super Bowl will run through Santa Clara, California. This is, "
            "of course, contingent upon intradivisional cannibalization "
            "within the NFC North, something we have all grown accustomed "
            "to at this point.",

            "86 points in a game is the most scored all season. Can we get "
            "to 100? Only time will tell!",
        ],
    ),
    dict(
        slug="on-the-hill-december-disarray",
        kind="On the Hill",
        title="On the Hill",
        sub="December Disarray",
        author="Henry Houghton",
        date="Week 10",
        body=[
            {"img": [("indiana-cfp-trophy.jpg", "Indiana players crowd around the College Football Playoff trophy amid falling confetti", "50% 42%")]},

            "Well folks, we&rsquo;ve made it. Think back to those long "
            "summer months, sweating through the heat and outlasting a "
            "seemingly endless sports drought. All you could dream of was a "
            "day when the air turned crisp, the leaves started falling, and "
            "your favorite team just beat their rival. Ladies (hopefully) "
            "and gentlemen (mainly), that day is here. Once again, what an "
            "action-packed weekend of college football. Utah dominated the "
            "second half in a top-10 win against BYU in the Holy War. Notre "
            "Dame held down their home turf and took down #1 Miami in a "
            "statement win. Georgia asserted their dominance against Ole "
            "Miss and proved why they&rsquo;re the top team in the land. "
            "Tennessee gave Kentucky a signature Rocky Top experience and "
            "proved once again why their defense should be taken very "
            "seriously. Texas marched into Missouri and took care of "
            "business, adding another impressive win to their resume. And "
            "saving the best for last, we watched the Alabama Crimson Tide "
            "travel to Baton Rouge as 6.5 point underdogs and put belt to "
            "Tiger ass.",

            "## College Football Playoff Rankings",

            "November 10, 2026",

            ["1. Georgia",
             "2. Utah",
             "3. Alabama",
             "4. UCLA",
             "5. Notre Dame",
             "6. Texas",
             "7. Miami",
             "8. Tennessee",
             "9. Indiana",
             "10. BYU",
             "11. Kentucky",
             "12. Texas Tech"],

            "On Tuesday night, the CFB Playoff held their weekly rankings "
            "show and stirred things up a bit more as we drift into the "
            "thick of the season. Like I said last week, don&rsquo;t take "
            "these rankings too seriously yet. We have three more weeks of "
            "madness before those rankings will have any real meaning. What "
            "I&rsquo;m really worried about is the announcement of the "
            "playoff being expanded from 12 to 24 teams and the elimination "
            "of conference championship games starting next year. Anything "
            "to put more money in ESPN&rsquo;s pocket. I feel like 12 teams "
            "in the playoff is already too many&hellip; now we&rsquo;re at "
            "24? I was more than happy with the 4-team playoff format. It "
            "rewarded the four best teams but also maintained the "
            "importance of regular season games. Will there be 4-loss teams "
            "in the new playoff format? You cannot seriously tell me there "
            "are 24 teams in the country who have an actual shot at winning "
            "the national championship. Maybe I&rsquo;ll be proven wrong "
            "with a Cinderella run and a new football version of March "
            "Madness. December Disarray, if you will?",

            "This week, we have Power 4 coaches taking the podium and "
            "questioning the point of even having conferences without a "
            "championship to play for. I completely understand where "
            "they&rsquo;re coming from. Maybe being independent like Notre "
            "Dame is the advantage after all? Having the autonomy to "
            "customize your schedule without conference scheduling "
            "restrictions sounds pretty ideal. Geographically, these "
            "conferences don&rsquo;t even make sense anymore. Stanford and "
            "Cal in the ATLANTIC Coast Conference? The Big Ten has teams "
            "spread from Oregon to Maryland. It makes no sense. "
            "Unfortunately, proximity is the least important factor for any "
            "of these major conferences. The locations of the schools "
            "don&rsquo;t actually matter. Programs benefit from conference "
            "membership in a lot of ways other than just being close to "
            "each other.",

            "For starters, the top ranked team of each Power 4 conference "
            "gets an automatic bid into the new playoff. Sure, that is a "
            "pretty nice incentive, but in highly-competitive conferences, "
            "the majority of teams obviously won&rsquo;t benefit from this. "
            "What is the point of scheduling a bunch of powerhouse "
            "in-conference programs if finishing anywhere but first place "
            "means nothing? You can still get a playoff bid at-large and "
            "recent rankings suggest that the committee is considering "
            "strength of schedule. So there is still at least a slight "
            "incentive to continue playing in conferences by simply being "
            "associated with other strong programs. Being provided an "
            "automatic pathway would be great, but I think acquiring one of "
            "the remaining 19 bids at large (1 automatic bid goes to the "
            "highest Group of Six Champion) is still very achievable in a "
            "strong conference.",

            "The next thing to consider (and hardest to escape) is the "
            "licensing and broadcasting deals that major conferences have "
            "with major networks. Not only would team viewership rights "
            "become a complete mess, but schools would also be forced to "
            "handle scheduling on their own now. Conference headquarters "
            "and staff provide a sneaky important aspect to everything that "
            "happens in college athletics. I think schools would much "
            "rather rely on their conference HQ to handle all of the "
            "logistics and busy work rather than doing it all on their own. "
            "It&rsquo;s hard to say at this point. Some schools and "
            "athletic directors may feel that leaving a conference and "
            "having the flexibility to schedule their own unique opponents "
            "would give their team a better chance to play in the "
            "postseason. Maybe the increase in work for universities is "
            "worth the trouble? However, the point remains regarding "
            "television rights and contracts; it is going to take some "
            "serious navigation for a Power 4 team to transition to "
            "Independent.",

            "Lastly, it is very important to consider that football is not "
            "the only college sport and conferences are pretty consistent "
            "across the board. As much as I&rsquo;d like football to "
            "dictate all of their decision making, I still really like "
            "basketball, baseball, soccer, etc. For many schools, their "
            "basketball teams generate way more wealth than their football "
            "teams. You can&rsquo;t just screw over the other sports teams "
            "because the college football landscape negatively impacted "
            "your football team. Regardless of the uncertainty, major "
            "conference realignment or even the dissolution of conferences "
            "is going to be quite the process. I don&rsquo;t think it can "
            "happen over one off season. With that being said, we just saw "
            "the legendary Pac-12 go to the grave in a hurry. So maybe it "
            "can happen overnight&hellip;",

            "We are truly entering uncharted territory; at least in my "
            "lifetime. I don&rsquo;t know what the future is going to hold, "
            "but I get the feeling that the drama is just getting started. "
            "The way coaches are talking about this new playoff and "
            "conference structure doesn&rsquo;t sound like they are too "
            "thrilled with the decision. With 24 teams in each postseason "
            "now, I can see some programs taking an unconventional approach "
            "in the coming years. I&rsquo;m not exactly sure what "
            "&ldquo;unconventional&rdquo; is going to look like, but "
            "I&rsquo;d bet my money on things continuing to change "
            "dramatically over the next five years.",

            "## Games to Watch: Week 10",

            ["(#2) Utah @ (#23) Arizona",
             "(#6) Texas @ (#21) LSU",
             "(#18) USC @ (#9) Indiana",
             "Missouri @ (#1) Georgia",
             "(#11) Wake Forest @ (#23) SMU",
             "Illinois @ (#4) UCLA"],
        ],
    ),
    dict(
        slug="trade-deadline-2026",
        kind="Column",
        title="2026 NFL Trade Deadline",
        author="Adam Long",
        date="Week 10",
        body=[
            {"img": [("simmons-arms-raised.jpg", "Jeffery Simmons raises both arms to the crowd, seen from behind in his Titans number 98 jersey", "50% 35%")]},

            "Well, it&rsquo;s everyone&rsquo;s favorite time of the year "
            "again! The midpoint of the NFL season, the trade deadline. "
            "Endless possibilities awaited us this week, as all 32 teams "
            "were subject to flipping completely upside down with the "
            "introduction of a new superstar, or a franchise cornerstone "
            "hitting the road. Well, not actually. And especially not this "
            "year. This was one of the sleepiest deadlines in recent "
            "memory, particularly when looking backwards on last "
            "season&rsquo;s fireworks. Instead of going through each team "
            "and determining who was a seller and who was a buyer, "
            "I&rsquo;ll give you my ten picks for the most impactful trades "
            "that happened either on Tuesday or in the week or so "
            "preceding. Without further ado, let&rsquo;s jump in.",

            "## 1. Kirk Cousins, QB. Raiders to Vikings",

            "Undoubtedly the most impactful move of this year&rsquo;s "
            "deadline, Tuesday saw Vegas shipping off their starting "
            "quarterback to his former home. This was an absolute home run "
            "for both teams. The Raiders only had to pay Cousins $650,000, "
            "and all they got in return was nine weeks of excellent "
            "quarterbacking, half a season of mentorship to their "
            "heir-apparent rookie QB Fernando Mendoza, and terrific offense "
            "week in and week out. Minnesota got a competent player to lead "
            "their offense, which has been nothing short of pathetic so far "
            "this season. No one is more excited about Cousins&rsquo; "
            "return to the Twin Cities than WR Justin Jefferson, who began "
            "his record-setting career with Kirko under center, and has "
            "regressed pretty significantly over the last stretch due to "
            "the Vikings&rsquo; QB carousel. Cousins has been excellent "
            "this season and considering how good this defense is, "
            "immediately turns Minnesota into a true Super Bowl contender.",

            "## 2. Jeffery Simmons, DT. Titans to Bears",

            "In what would&rsquo;ve been the biggest home run of the "
            "deadline if the Cousins move didn&rsquo;t go down, the Bears "
            "pushed all their chips to the middle of the table in the "
            "acquisition of all-world defensive stalwart Jeffery Simmons "
            "from Tennessee. This is a win-win in every aspect, Chicago "
            "gets one of the best players in football to improve their "
            "front seven and make a real run at a Super Bowl, and Tennessee "
            "gets more chances to hit in the draft. Simmons was traded for "
            "TWO (!) first-round selections, a price tag warranted by his "
            "elite play. He has already been excellent in two games with "
            "Chicago, and will assist the Bears deep into the playoffs this "
            "season and in years beyond.",

            "## 3. JJ McCarthy, QB. Vikings to Giants",

            "Huh? Nine? Number three on this list? Yep, I know, I&rsquo;m "
            "as surprised as you are. Nine (who shall furthermore be "
            "referred to as Eighteen), has been excellent since getting "
            "traded to the Big Apple a few weeks ago in relief of Jameis "
            "Winston. The Giants will need to have a serious conversation "
            "in the offseason if McCarthy can continue his excellent play "
            "through the season in New York. The Giants are on a collision "
            "course with the playoffs, and a lot of their hot start can be "
            "attributed to the success Eighteen has had through the air "
            "targeting WR Malik Nabers and TE Isaiah Likely. For Minnesota, "
            "no harm, no foul here. A draft pick is better than having "
            "McCarthy in your locker room specifically.",

            "## 4. Jessie Bates III, S. Falcons to Jaguars",

            "Although relatively quiet this season outside of one "
            "jaw-dropping interception a few weeks back, Bates remains one "
            "of the league&rsquo;s best defensive backs. The three-time All "
            "Pro safety makes the move to Jacksonville, who were big time "
            "buyers at the deadline and appear to be making a serious Super "
            "Bowl push themselves. The Jaguars have the fifth-best rushing "
            "defense in football, and bolstering their secondary with a "
            "veteran superstar like Bates will only help move this "
            "franchise towards their first Lombardi. Atlanta, one of the "
            "most confounding teams so far this season, get a decent grade "
            "on this one, as they sent Bates down I-95 for a second and a "
            "fifth round selection.",

            "## 5. Josh Downs, WR. Colts to Chiefs",

            "Sweet relief for Chiefs Kingdom. After the injury to WR Tyquan "
            "Thornton, it appeared as though Kansas City was set to throw "
            "away another year of Hall of Fame QB Pat Mahomes II&rsquo;s "
            "prime. Instead, Brett Veach took a swing on one of the "
            "league&rsquo;s more underrated wide receivers in the "
            "acquisition of Indianapolis speedster Josh Downs. Downs "
            "immediately establishes himself as a WR #1 for Mahomes, and "
            "will help keep this offense two-dimensional as they look to "
            "return to the top of the mountain. I don&rsquo;t love this "
            "trade for the Colts, as they shipped off one of their best "
            "young players amidst their exodus of aging stars.",

            "## 6. Quenton Nelson, OL. Colts to Seahawks",

            "Continuing with the Colts, Indy sent future Hall of Fame guard "
            "Quenton Nelson to the Pacific Northwest in exchange for a "
            "third and a fifth round pick. This one is a fleece any way you "
            "slice it. The Seahawks get one of the league&rsquo;s best "
            "offensive linemen for peanuts, and although Nelson is on the "
            "wrong side of 30, he will likely retain that designation for "
            "at least the next half decade. Nelson immediately steps in as "
            "a top-tier starter for an offense with enough firepower to "
            "make another run, but one that just needs to establish some "
            "semblance of consistency. Nelson is exactly that stabilizing "
            "force for Seattle, and will provide excellent mentorship to "
            "the Seahawks&rsquo; young-yet-talented offensive line.",

            "## 7. Joey Porter Jr., CB. Steelers to Cowboys",

            "The Cowboys took another swing on a premier defender ahead of "
            "this year&rsquo;s trade deadline, acquiring one of the "
            "league&rsquo;s most underrated cornerbacks in Joey Porter Jr. "
            "This is a fantastic trade for Jerry Jones (I&rsquo;ve never "
            "written that before), as Porter immediately steps in as a "
            "starter for one of the most beleaguered units in football. "
            "Back injury notwithstanding, JPJ will greatly help improve a "
            "sinking defense in the run fit and in the secondary. In four "
            "games with Dallas, Porter has allowed two receptions for ten "
            "yards on nine targets. Too bad they can&rsquo;t clone him to "
            "help out with the other half of the field, where CB DaRon "
            "Bland has been barbecue chicken this year.",

            "## 8. Jacoby Brissett, QB. Cardinals to Ravens",

            "The Ravens do not appear to be waving the white flag just yet. "
            "The acquisition of Brissett provides a stabilizing force to an "
            "offense in desperate need, an offense who has trotted out "
            "rookie QB Joe Fagnano for most of the last two games to "
            "disastrous results. Baltimore is in a free-fall, but Brissett "
            "is competent enough to get this team a handful of wins in a "
            "tough division. All he really needs to do is get the ball to "
            "WR Zay Flowers and the Ravens should have a pretty good shot "
            "to get things back on track. For Arizona, hindsight is 20/20. "
            "Immediately after finalizing the move that sent Jacoby to "
            "Maryland, QB Gardner Minshew II injured his elbow and was "
            "placed on season-ending IR. It is now the Carson Beck show in "
            "Glendale.",

            "## 9. DeForest Buckner, DT. Colts to 49ers",

            "Hey, it&rsquo;s the Colts again! Sensing a theme here? "
            "Indianapolis sent Buckner back to San Francisco in exchange "
            "for a fourth round pick. I&rsquo;m pretty happy with this one "
            "for both sides, as Indy sent an aging (but effective) run "
            "stopping tackle with top-end speed to a non-conference "
            "opponent for draft capital. The Niners get back one of their "
            "own, who will help steer this defense to championship "
            "contention. Buckner is still a very good player, and provides "
            "necessary depth for a team more impacted by injury over the "
            "last few seasons than any other.",

            "## 10. Jordan Davis, DT. Eagles to Jaguars",

            "Among other defensive linemen the Jaguars acquired before the "
            "deadline, Davis is certainly the headliner. Although "
            "experiencing a bit of a down year (along with the rest of the "
            "Philadelphia defense), Davis is one of the most fearsome "
            "run-stuffers among all defensive interiors. A behemoth of a "
            "human being, Davis stands at 6&rsquo;6&rdquo; and weighs in at "
            "just over 330 lbs. He will further raise the ceiling for one "
            "of the best defenses in football. For Philadelphia, I "
            "don&rsquo;t want to be too quick to pan Howie Roseman for "
            "trading away a great young player, as I know that Howie is "
            "probably the best GM in the business. I was expecting more of "
            "a fire sale though, as Philadelphia is in desperate need of "
            "new faces at most positions in order to help the dumpster fire "
            "that is 2026.",

            "So there you go! Again, not a ton of fireworks this year, but "
            "some very impactful deals nonetheless. Who do we think will "
            "make the biggest impact down the line for his new team? My "
            "vote is Cousins, but I could see any of these 10 players "
            "making a huge difference as the season winds down.",
        ],
    ),
    dict(
        slug="rookie-radar-arvell-reese",
        kind="Rookie Radar",
        title="Arvell Reese, LB, New York Giants",
        author="Noah Labao",
        date="Week 9",
        team="giants",
        body=[
            {"img": [("reese-sack-eagles.jpg", "Arvell Reese wraps up an Eagles ball carrier in Philadelphia", "50% 33%")]},

            "Big Blue&rsquo;s No. 5 overall pick was unblockable all "
            "afternoon, finishing with 12 tackles (10 solo), three sacks, "
            "three tackles for loss, three quarterback hits and a forced "
            "fumble. The strip-sack was the play everyone will remember. "
            "Philadelphia had just recovered a muffed punt, and Reese gave "
            "the ball right back. New York sacked Joe Milton seven times in "
            "a 19-11 win, and Reese was the main reason the Eagles had no "
            "way to slow down the pass rush. He&rsquo;s just the fifth "
            "Giant ever to record three sacks against the Eagles in "
            "Philadelphia.",

            "## College Bio: Ohio State Buckeyes (2023 to 2025)",

            "Reese&rsquo;s college career started slowly, plagued by a "
            "combo of injuries and drowning via positional depth. A "
            "concussion limited him to six games as a freshman in 2023, and "
            "he didn&rsquo;t record a stat. He was part of the 2024 "
            "national championship team, then broke out completely in 2025 "
            "with 69 tackles and 6.5 sacks. That season made him a "
            "consensus All-American and the Big Ten Linebacker of the Year. "
            "His academics improved just as much: he went from a 0.4 GPA "
            "early in high school to a 3.7 in college and was a two-time "
            "Ohio State Scholar-Athlete.",

            "## High School Recruiting Profile: Glenville HS (Cleveland, "
            "OH)",

            "Glenville is one of the best pipelines to Ohio State, and "
            "Reese was the 24th player legendary coach Ted Ginn Sr. has "
            "sent to Columbus since 2002. He was a four-star recruit, the "
            "18th-ranked linebacker in the 2023 class and one of the top "
            "five prospects in Ohio. He won a state championship, playing "
            "on a defense that didn&rsquo;t allow a point in six games that "
            "title season, and was named a Division IV Defensive Player of "
            "the Year.",

            "At 6-foot-4 and 243 pounds, he has the size of an edge rusher "
            "and the range of an off-ball linebacker, and that combination "
            "is what makes him so hard to plan for.",

            "## Scheme Fit: Why He Works in New York",

            "Most rookie linebackers have one job. As a Harbaugh rookie "
            "though, your given title is only the beginning, as John and "
            "staff rotate him between inside linebacker and edge rusher "
            "depending on the matchup. That flexibility has been there from "
            "the start. He led the NFL in solo tackles through four weeks "
            "and won Rookie of the Week in Week 4. Against Philadelphia, "
            "the Giants leaned on him as a pass rusher, and he showed he "
            "can win off the edge as well as he fills gaps. An offense "
            "can&rsquo;t account for him the same way two plays in a row, "
            "and that&rsquo;s why he&rsquo;s being talked about as the "
            "Defensive Rookie of the Year favorite.",

            "## Similarity Comp: Micah Parsons",

            "The obvious comparison is Micah Parsons, and for once the "
            "obvious one is right. Parsons came into the league as a big, "
            "fast off-ball linebacker, and Dallas quickly found that his "
            "best position was wherever the quarterback was. Reese is "
            "following the same path. He&rsquo;s a top-five pick with the "
            "size to rush the passer and the speed to cover ground in "
            "space, and he&rsquo;s already showing up in the backfield more "
            "often as the season goes on. If New York keeps moving him "
            "around, Parsons-level production is a realistic goal.",

            "## On The Radar",

            "Three more rookies who stood out in Week 9:",

            ["David Bailey, EDGE, New York Jets &mdash; Week 9: nine "
            "tackles, two sacks, three tackles for loss and two forced "
            "fumbles against Kansas City, with a 90.0 PFF pass-rush grade. "
            "His 7.5 sacks lead all rookies.",
             "Caleb Downs, S, Dallas Cowboys &mdash; Week 9: an interception "
            "and a pass breakup, good enough for PFF&rsquo;s Rookie of the "
            "Week honors.",
             "Jaden Dugger, LB, San Francisco 49ers &mdash; Week 9: earned a "
            "Pepsi Rookie of the Week nomination alongside Bailey, Reese "
            "and Downs."],
        ],
    ),
    dict(
        slug="rookie-radar-emmett-johnson",
        kind="Rookie Radar",
        title="Emmett Johnson, RB, Kansas City Chiefs",
        author="Noah Labao",
        date="Week 8",
        team="chiefs",
        body=[
            {"img": [("johnson-td-denver.jpg", "Emmett Johnson breaks into the open field against Denver", "45% 45%")]},

            "Emmett Johnson turned one carry into 15 yards and caught all "
            "five of his targets for 128 more, including a 73-yard "
            "touchdown from Patrick Mahomes, the first score of his career "
            "against Bo Nix and Co. His 143 scrimmage yards were the "
            "third-most by any rookie this season. Kansas City lost 28-24, "
            "but Mahomes said afterward that the offense is going to need "
            "more of what Johnson showed, and the Chiefs faithful will "
            "surely agree.",

            "## College Bio: Nebraska Cornhuskers (2022 to 2025)",

            "Johnson&rsquo;s final season in Lincoln was the best by a "
            "Husker back in a decade. He ran for a Big Ten-leading 1,451 "
            "yards and 12 touchdowns in 2025, the program&rsquo;s first "
            "1,000-yard rusher since 2018 and its biggest total since Ameer "
            "Abdullah in 2014. He was named the Big Ten&rsquo;s running "
            "back of the year. He also caught 46 passes for 370 yards, "
            "which pushed him to 1,821 all-purpose yards, second among "
            "running backs nationally. That receiving work is exactly what "
            "showed up against Denver.",

            "## High School Recruiting Profile: Academy of Holy Angels "
            "(Richfield, MN)",

            "Minnesota isn&rsquo;t a running back factory, which may "
            "explain why Johnson slipped through. As a senior at Holy "
            "Angels he carried 326 times for 2,484 yards and 42 touchdowns, "
            "numbers that would have drawn far more attention in Texas or "
            "Florida. Nebraska took him, and he spent three seasons earning "
            "his way to a starring role before his senior breakout.",

            "He measured 5-foot-10 and about 202 pounds at the combine with "
            "a 4.56 forty. He isn&rsquo;t a burner, but his 77th-percentile "
            "hands for the position tell you where his value lies.",

            "## Scheme Fit: Why He Works in Kansas City",

            "Andy Reid has always found a role for a running back who can "
            "catch, and Johnson fits the mold. His one carry in Week 8 "
            "matters less than his five targets, because the Chiefs used "
            "him as a receiver out of the backfield and he made Denver pay "
            "for leaving him uncovered. With Mahomes looking for someone he "
            "trusts underneath, Johnson&rsquo;s routes and hands give him a "
            "path to steady snaps even if he never becomes the lead runner. "
            "Offensive coordinator Eric Bieniemy has already talked "
            "publicly about getting him more opportunities.",

            "## Similarity Comp: James White",

            "Akin to Super Bowl 51 hero James White, Johnson was a Day 3 "
            "back out of the Big Ten who made his name catching passes "
            "rather than piling up carries, and White went on to become one "
            "of Tom Brady&rsquo;s most trusted targets on third down. Like "
            "White, Johnson isn&rsquo;t built to carry the ball 20 times a "
            "game, but he runs good routes, catches cleanly and turns short "
            "passes into first downs. White&rsquo;s best moments came in "
            "big games, and if Johnson keeps earning Mahomes&rsquo;s trust, "
            "he could have the same kind of role.",

            "## On The Radar",

            "Three more rookies who made noise in Week 8:",

            ["Jonah Coleman, RB, Denver Broncos &mdash; Week 8: a 104-yard "
            "game and a fourth-quarter touchdown in the win over Kansas "
            "City, earning a Rookie of the Week nomination.",
             "Kevin Coleman Jr., WR &mdash; Week 8: caught all three of his "
            "targets for 46 yards and scored the only receiving touchdown "
            "by a rookie wideout that Sunday.",
             "Rueben Bain Jr., EDGE, Tampa Bay Buccaneers &mdash; Week 8: "
            "two pressures and three positively graded run stops as Tampa "
            "Bay posted a shutout."],
        ],
    ),
    dict(
        slug="state-of-the-football-week-9",
        kind="State of the Football",
        title="State of the Football",
        sub="Week 9",
        author="Adam Long",
        date="Week 9",
        body=[
            {"img": [("chargers-bag-head.jpg", "A Chargers fan watches from the stands with a paper bag over his head reading &ldquo;0-8? Who&rsquo;s got it better than us?&rdquo;", "55% 45%")]},

            "Another week, another stinging disappointment for my "
            "Washington Commanders. I believe I am nearing the end of my "
            "rope. I hope you all forgive me if I have less to say or seem "
            "less chipper than usual, cheering for this pathetic excuse of "
            "a team is making me actively hate football. So, if your club "
            "is doing well, or got a win this weekend, good for you! Must "
            "be nice. If your team, like mine, also sucks, then perhaps you "
            "will take solace in commiseration. Let&rsquo;s dive into all "
            "of the games from this past weekend.",

            "Thursday night was kicked off with a real headlining contest "
            "between the Super Bowl-hopeful Jaguars and the reeling Ravens. "
            "Due to injuries to both (!) of their quarterbacks, Baltimore "
            "was forced to start rookie signal caller Joe Fagnano. He "
            "played poorly, which was to be expected, but the 33-10 loss is "
            "not on his shoulders. Injuries have certainly held this team "
            "back from contention, but you can&rsquo;t blame a four-game "
            "losing skid entirely on the injury report. Minter needs to "
            "find an identity for his team and fast, as the AFC North is "
            "slipping further and further away every week. The addition of "
            "QB Jacoby Brissett should likely buoy the ship and keep "
            "Minter&rsquo;s first-year seat cool, even if the losses "
            "continue to pile up.",

            "The NFL made its annual pilgrimage to Madrid this past Sunday, "
            "as the Spanish city played host to the red-hot Cincinnati "
            "Bengals and the very forgettable Atlanta Falcons. Cincy QB Joe "
            "Burrow continued his MVP campaign, throwing for three more "
            "touchdown passes to extend his lead over the rest of the "
            "league. Cincinnati&rsquo;s receiving duo of Higgins &amp; "
            "Chase continued to excel, as both receivers scored and "
            "Ja&rsquo;Marr got loose for 10 grabs and 155 yards. For "
            "Atlanta, this team is still a mystery to me. I&rsquo;m pretty "
            "confidently able to say that they are not good, but how bad "
            "they are is hard to discern. QB Michael Penix Jr. again looks "
            "to be regressing, but if RB Bijan Robinson can continue his "
            "OPOTY candidacy this team always has a chance to steal a W.",

            "In Louisiana, QB Shedeur Sanders took over the Browns&rsquo; "
            "offense from Deshaun Watson who missed Week 9 due to "
            "concussion protocol. (Lol). Despite Sanders not turning the "
            "ball over and actually playing pretty serviceably in his "
            "stead, the Saints were able to get the victory to finally earn "
            "a much needed win and stay afloat in the NFC South. QB Tyler "
            "Shough, who has cooled off significantly following a very "
            "impressive start to the year, was able to find TE Juwan "
            "Johnson on a flag route in the end zone to put NOLA ahead in "
            "overtime. Although Sanders drove his team down the field (TE "
            "Harold Fannin Jr. scored on one of the best individual efforts "
            "of the year), Cleveland was unable to convert on what "
            "would&rsquo;ve been the game-winning 2-pt conversion try. To "
            "quote JuJu Smith-Schuster, &ldquo;The Browns is the "
            "Browns.&rdquo;",

            "The &ldquo;football game&rdquo;, if you could even call it "
            "that, between the Chiefs and the Jets went down Sunday at "
            "Arrowhead. Chief QB Patrick Mahomes II bounced back from a "
            "rough showing against the defending champs last week in "
            "resounding fashion, even fighting through what looked like a "
            "really gnarly elbow injury. KC was able to get their bellcow, "
            "RB Kenneth Walker III, back on track, who had a very nice "
            "showing himself to the tune of 100+ yards and three (!) "
            "touchdowns from scrimmage. The Chiefs should remain optimistic "
            "about their postseason chances in a division that looks "
            "cuddlier than initially advertised.",

            "In Charlotte, Bryce Young and his Carolina Panthers played "
            "host to the visiting Denver Broncos in a rematch of Super Bowl "
            "50 (which I found out to be the only Super Bowl not to be "
            "notated with Roman numerals, as Super Bowl L would&rsquo;ve "
            "looked strange in marketing materials. That&rsquo;s our "
            "research difference!) Denver looked firmly in control until "
            "Young stormed back, bringing Carolina within one score late in "
            "the game before falling short. Bryce bounced back from a few "
            "less than stellar weeks with a respectable offensive output in "
            "this one, especially considering his patchwork offensive line. "
            "On the flipside, not a lot for you here, Denver faithful. Good "
            "teams get wins, no matter how it looks. The Broncos are a "
            "legitimate contender.",

            "Despite my poor mood on this Miserable Monday, something that "
            "did brighten my spirits this past weekend was the continued "
            "implosion of the Dallas Cowboys. Now I know the Cowboys got a "
            "win over the vaunted Indianapolis Colts (lol), but man, being "
            "a Cowboys fan might be the worst football fate imaginable. "
            "Every year you&rsquo;ve got hope, big dreams of returning to "
            "the glory of the &rsquo;90s. And every year, the Football Gods "
            "crush all of that good will in increasingly hilarious fashion. "
            "Dallas is better than their 4-5 record on paper, but football "
            "is played on grass (or turf, because Jerry is too much of a "
            "stingy bastard to care about player safety). Barely eking out "
            "a win against a cellar-dwelling Colts team that has entirely "
            "moved on to 2027 is funny, we can all admit it!",

            "Not sure what I did to deserve having to watch the "
            "Eagles/Giants game, but man, that was a rough few hours. The "
            "Eagles only escape the dreaded #32 spot in my power rankings "
            "because the Chargers exist. That&rsquo;s very pleasing for me "
            "to be able to say. Similarly to the Ravens, the Eagles have "
            "been completely decimated by injuries, but this does not "
            "completely absolve HC Nick Sirianni of all wrongdoing. The "
            "product on the field would be untenable in any market, but "
            "when you think about Philadelphia&rsquo;s fanbase, I&rsquo;m "
            "surprised Sirianni is still alive. 2-15 is not out of the "
            "question for the Birds. For the Giants, this team will almost "
            "certainly win their division and make the playoffs, if for no "
            "other reason than their competition being terrible. This is a "
            "well-coached team with a really nasty defense, and that "
            "generally bodes well for teams as we wade into these colder "
            "winter waters.",

            "I guess there was a game in the nation&rsquo;s capital on "
            "Sunday, but does anyone actually want me to talk about that? I "
            "sure as hell don&rsquo;t. Can we just skip it? Here&rsquo;s my "
            "analysis: the Commanders are a bad football team. An "
            "average-at-best roster held hostage by terrible coaching week "
            "in and week out. The Rams are an average football team, held "
            "together by the power of their superstars (see WR Puka Nacua "
            "and DE Myles Garrett) and not much else. They will likely miss "
            "the playoffs as well. Next!",

            "The Detroit Lions beat the Miami Dolphins to improve to 6-2, "
            "behind a stellar performance from their much-maligned defense. "
            "This defense has absolutely flipped a switch in the last month "
            "to become one of the league&rsquo;s best units after the "
            "worst-case-scenario they had going on in September. RB Jahmyr "
            "Gibbs is an OPOTY frontrunner, and QB Jared Goff continues to "
            "fly under the radar as one of the most underrated and "
            "effective players in the NFL. DE Aidan Hutchinson is on a "
            "tear, and leads the entire league in pressures through nine "
            "weeks (50). Whichever team can emerge from the gauntlet that "
            "is the NFC North will be the Super Bowl favorite, and I think "
            "right now it&rsquo;s a four-way coin flip. Well, maybe a "
            "three-way coin flip. Sorry, Vikings.",

            "A really fun day for Texans fans. This defense played like "
            "they should, and QB CJ Stroud built on a dark horse MVP "
            "argument. Five touchdowns and 400+ passing yards for their "
            "captain, who picked apart the floundering Los Angeles defense "
            "with ruthless efficiency. Stroud simply had all the answers "
            "for Chris O&rsquo;Leary&rsquo;s test on Sunday. Houston "
            "improves to 3-5, not out of the hunt yet by any means, "
            "especially if this defense can continue to gel. DE Will "
            "Anderson Jr. leads the league in sacks, and is also my "
            "midseason pick for Defensive Player of the Year. Chargers "
            "fans, I won&rsquo;t kick you while you&rsquo;re down. Nothing "
            "else to say about this team that I haven&rsquo;t said already. "
            "0-8 is 0-8.",

            "The Dark Side reminded the league that they were still among "
            "the best defenses in football, keeping Arizona QB Gardner "
            "Minshew and the Cardinal offense in hell all Sunday. The "
            "Seahawks were on cruise control, delivering a decisive victory "
            "for their rabid fanbase and keeping hopes alive in the Emerald "
            "City. Hawks fans would likely appreciate more points than 17, "
            "but considering that they started a backup quarterback and "
            "still won by double digits, that&rsquo;s probably comfortable "
            "enough. I still think this division is up in the air, it just "
            "depends on what version of this team we get for the rest of "
            "the year. When they&rsquo;re on, they&rsquo;re borderline "
            "unbeatable and look like one of the dominant teams we&rsquo;ve "
            "seen in the last decade or so. But they&rsquo;re not that team "
            "all the time, so it&rsquo;s up to HC Mike Macdonald to get his "
            "squad to start stringing together some W&rsquo;s down the "
            "stretch.",

            "Staying with the NFC West, the San Francisco 49ers punched the "
            "Raiders in the face off the jump, and did not take their foot "
            "off the gas all day. Although Vegas had TE Brock Bowers "
            "proving he is the best tight end in the league (Sorry Trey "
            "McBride), this one was all Niners from wire to wire. QB Brock "
            "Purdy continues to excel off-schedule, and RB Christian "
            "McCaffrey is flying under the radar relative to his output. "
            "San Francisco is certainly still a contender, even if they "
            "feel less dominant than they did before the loss of WR Mike "
            "Evans.",

            "A lot of points scored in the contest between the Packers and "
            "Patriots. Big day for the over. Green Bay rolled to victory "
            "due to another offensive explosion from QB Jordan Love, and "
            "the opportunistic Packer defense intercepting New England QB "
            "Drake Maye thrice in the first half. This team looks so good "
            "when they are playing up to their full potential, I think all "
            "football fans would agree with me that there are few sights as "
            "beautiful to behold on the gridiron than Love letting one rip "
            "deep. And he sure does do that a lot. Why wouldn&rsquo;t he? "
            "He has one of the best pass-catching tandems in the league "
            "with WR Christian Watson and WR Matthew Golden, who are third "
            "and fourth in total receiving yards this year respectively. "
            "Imagine if they could catch!",

            "For Sunday Night Football, we go to your local high school "
            "cafeteria. A bona fide food fight in this one, where Tampa Bay "
            "QB Baker Mayfield and Chicago QB Caleb Williams combined for "
            "an eye-popping six interceptions. Williams threw four picks "
            "himself, and was genuinely terrible after a very effective "
            "first quarter. Luckily for Mr. Williams, the Bears are a very "
            "good and very dangerous football team. Well coached teams will "
            "beat poorly coached teams more often than not, and Tampa HC "
            "Todd Bowles has been over his skis all season. Despite two "
            "interceptions (including a pick-six that essentially won the "
            "game for Chicago), I&rsquo;ll maintain Mayfield&rsquo;s "
            "innocence in this one. It&rsquo;s hard to throw a football "
            "with a still-kind-of-broken right thumb. Chicago improves to "
            "7-2, and Tampa Bay falls to 3-6, tied for the most wins in "
            "their division.",

            "Finally, a Monday Night brawl between the league&rsquo;s best "
            "offense (Buffalo) and the league&rsquo;s best defense "
            "(Minnesota) in Minneapolis. A snoozefest through and through, "
            "as QB Josh Allen and the Bills were finally able to break "
            "through the Vikings&rsquo; steel curtain in the second half, "
            "powered by three turnovers from embattled Minnesota QB Carson "
            "Wentz. Simply put, Wentz had one of the most baffling games "
            "possible, with bad decision after bad decision. He could not "
            "stop throwing the ball to the defense. Minnesota&rsquo;s "
            "defense performed admirably against the league&rsquo;s top "
            "scoring unit, but the loss was ultimately attributable to the "
            "complete lack of assistance from the Viking offense. Minnesota "
            "now has two straight losses after winning six straight to open "
            "the season, and now starts an intra-divisional gauntlet. "
            "Buffalo cements their status at the very apex of the National "
            "Football League, coming in at #1 in my power rankings for a "
            "third straight week.",

            "Alright everyone, thanks for bearing with me through another "
            "tough week. Hopefully next week we get a little more "
            "excitement from the slate, as this one has honestly been a bit "
            "of a sleepy one. I just looked at the Week 10 schedule&hellip; "
            "and it doesn&rsquo;t look great.",
        ],
    ),
    dict(
        slug="bake-or-shake-week-9",
        kind="Bake or Shake",
        title="Bake or Shake",
        sub="So Close, Yet So Far&hellip;",
        author="Nate Kjormoe",
        date="Week 9",
        team="buccaneers",
        body=[
            {"img": [("mayfield-week-9.jpg", "Baker Mayfield throwing in a white Tampa Bay jersey against Chicago", "55% 40%")]},

            "## So Close, Yet So Far&hellip;",

            "Well, my friends, I correctly predicted the final score of the "
            "Buccaneers-Bears game. 27-24. Unfortunately, it appears the "
            "football gods misunderstood which team was supposed to score "
            "27.",

            "Hell, I even got the 4th-quarter comeback part right&hellip; "
            "well almost.",

            "Now, I&rsquo;ll be the first to admit, it&rsquo;s getting "
            "increasingly difficult to write this damn column. I&rsquo;m "
            "having to get pretty creative with my BAKES these days. Last "
            "week, I wrote an entire article defending a quarterback who "
            "didn&rsquo;t complete a single pass. I&rsquo;m starting to run "
            "out of material here, Baker. Help a brother out!",

            "Unfortunately, my guy didn&rsquo;t do me many favors against "
            "Chicago either.",

            "Baker finished the game with 18 completions on 32 attempts, "
            "243 passing yards, 0 touchdowns, 2 interceptions, and a passer "
            "rating of 54.6.",

            "Honestly, it has been hard finding the motivation to write "
            "this week 9 BAKE OR SHAKE. I really had high hopes for Baker "
            "coming into this game. Especially as a Hawks fan, I was hoping "
            "Baker could exact a little revenge for me. But that "
            "wasn&rsquo;t the case.",

            "Now, there were certainly flashes of the Baker we all know and "
            "love. A beautiful display of playmaking ability on a 44-yard "
            "completion to Kenny Gainwell, a 58-yard bomb to Tez Johnson, "
            "and a successful two-point conversion that Baker ran in "
            "himself to tie the game with 2:51 remaining. And as he made "
            "that play, I was grinning ear to ear and flying high thinking "
            "my prediction was coming true in real time.",

            "Then I fell back to fucking earth. Like Icarus my friends, I "
            "too flew too close to the sun. But for a brief moment, I "
            "looked like a fucking prophet.",

            "As much as I&rsquo;d love to blame the defense for allowing "
            "the game-winning field goal, those boys forced FIVE turnovers. "
            "One of which Baker followed up with a 67-yard touchdown pass "
            "to Jaylon Johnson.",

            "One small problem. Jaylon Johnson plays for the fucking Bears.",

            "As much as I appreciate Baker&rsquo;s ability to overcome "
            "adversity, I&rsquo;d prefer he stop creating his own.",

            "Listen, I love the man. But when your defense hands you five "
            "additional possessions, you&rsquo;ve got to capitalize. Two "
            "interceptions, zero passing touchdowns, and a loss in a very "
            "winnable football game.",

            "Even I can&rsquo;t turn this molehill into a mountain.",

            "That&rsquo;s a SHAKE.",

            "<em>Ya boi, Nathanael Alan Kjormoe</em>",

            "<em>Ed. Note: Coming off the bye week, I&rsquo;m begging for a "
            "legitimate BAKE against Detroit. No technicalities, no history "
            "lessons, no 1,500-word articles about a fucking block. Just "
            "give me some good quarterback play. However, Baker is "
            "currently listed as questionable, so there is a chance he "
            "doesn&rsquo;t even play. Again&hellip;</em>",

            "<em>Please, Baker. For the sake of my Sunday afternoons, my "
            "career as a writer, and all THAT IS FUCKING HOLY. Give me a "
            "real BAKE I can write about.</em>",
        ],
    ),
    dict(
        slug="bake-or-shake-week-8",
        kind="Bake or Shake",
        title="Bake or Shake",
        sub="The Good, the Bad and the Ugly",
        author="Nate Kjormoe",
        date="Week 8",
        team="buccaneers",
        body=[
            {"img": [("nate-griddle.jpg", "Nate Kjormoe working a griddle in a creamsicle Mayfield number 6 jersey", "50% 48%")]},

            "## The Good, the Bad and the Ugly",

            "Sounds like a great intro, right? I thought so. Only one "
            "problem. There wasn&rsquo;t a good, there wasn&rsquo;t a bad, "
            "hell, there wasn&rsquo;t even an ugly. There really "
            "wasn&rsquo;t anything to speak of in this Week 8 performance "
            "from Baker Mayfield. Probably because my guy only threw 3 "
            "passes the whole game.",

            "Yes, you heard me, 3 passing attempts, the whole damn game!",

            "Now, if you don&rsquo;t follow football or watch every slate "
            "like I do, you&rsquo;d probably think this was a disastrous "
            "SHAKE by Baker, and the Bucs lost in an embarrassing fashion.",

            "I mean, if you don&rsquo;t watch football, why the hell are "
            "you reading this? I appreciate the support regardless, but I "
            "digress.",

            "What may surprise you is this isn&rsquo;t a SHAKE! Now, is it "
            "a BAKE? That is the question at hand. With a stat line of 0/3 "
            "completions, 0 passing yards, 0 touchdowns, 4 rushing attempts "
            "for 14 yards, and a passer rating of 39.6, this certainly "
            "couldn&rsquo;t be a BAKE&hellip; Well, if I was able to turn "
            "that molehill in my backyard into a mountain the other day, I "
            "can definitely turn this stat line into a BAKE!",

            "Just give me a second and let me explain.",

            "For starters, let&rsquo;s set the stage. In Tampa on Sunday, "
            "November 1st, at 1 PM, there was a little thing we in the "
            "business like to call&hellip; rain. Now, this wasn&rsquo;t "
            "your typical Florida afternoon rain shower. This was a "
            "genuinely miserable day as far as weather is concerned. Tampa "
            "experienced 30 times its normal daily rainfall with wind "
            "speeds up to 25 mph. A true biblical fucking downpour. The "
            "field was muddy, the rain was pouring, and the playing "
            "conditions were abysmal.",

            "Two quarterbacks, same weather, and two very different "
            "outcomes. We&rsquo;ve already mentioned Baker&rsquo;s stat "
            "line, but what about the other guy? Michael Penix Jr., QB for "
            "the Atlanta Falcons, went for 8 completions on 24 attempts for "
            "a buck 25, 0 touchdowns, and 4, yes, 4 interceptions! If I "
            "cared, I&rsquo;d tell him to SHAKE it off. But this is BAKE or "
            "SHAKE, not Penix or Penis. And after judging that performance, "
            "neither one was getting up for the occasion.",

            "Applause? No? Okay, valid&hellip; to my point.",

            "Essentially, we had two quarterbacks and two minds. One played "
            "to the weather, the other played against it. The Bucs&rsquo; "
            "game plan was simple. Run the ball. And this was clearly the "
            "smart play as the Bucs shut out the Falcons 16-0. Todd Bowles "
            "acknowledged that the weather directly dictated the offensive "
            "strategy, forcing them to run the ball. And run the ball they "
            "did, breaking a single-game rushing record for the Tampa Bay "
            "Buccaneers. Rushing for 324 yards on 56 total carries (Baker "
            "having 4 of those! Can&rsquo;t stop this guy from "
            "contributing). Now, when the head coach makes a call to "
            "absolutely and unequivocally run the ball, can we really fault "
            "Baker for that?",

            "No, we can&rsquo;t. But we can respect the man for putting "
            "personal stats aside and doing what&rsquo;s best for his coach "
            "and his team.",

            "So, let&rsquo;s get back to the man of the hour. Baker did 4 "
            "things in this game that really turned this into a BAKE. "
            "Number 1, breaking records! Baker made history on this "
            "glorious Sunday, my friends. History indeed. He was the first "
            "quarterback since the 1945 Pittsburgh Steelers to lead his "
            "team to a double-digit win without completing a single pass! "
            "Along with being the first quarterback to combine for 0 "
            "completions and 300+ team rushing yards since 1933. Hot damn, "
            "how does he do it? One can only guess. Now, one point of "
            "emphasis: Baker actually did complete a pass! After a bobbled "
            "ball, Baker recovered it, threw it to Bucky for an amazing "
            "display of playmaking ability. Bucky then proceeded to fumble "
            "the ball in the back of the end zone.",

            "Now, &ldquo;technically&rdquo; this was a backward lateral, so "
            "it didn&rsquo;t count as a pass/completion. But tomato tomato, "
            "it was still a damn good play by Baker the Playmaker Mayfield.",

            "My second point for Baker BAKING is simple. 2/3 of "
            "Baker&rsquo;s passes were on target but unfortunately dropped "
            "by the WRs. I&rsquo;ve made the point of Baker getting poor "
            "support from his WRs before, so I won&rsquo;t go down that "
            "road again. But those drops did add to the adjustment call by "
            "Todd Bowles to just run the ball. And those drops were not due "
            "to poor accuracy by Baker in a downpour.",

            "My third point. Baker showed true leadership in this game. In "
            "his postgame press conference, Baker discussed changing plays "
            "to shotgun and pistol formations to make the wet snaps easier "
            "to receive. He did this after that bobbled ball I mentioned "
            "earlier. This not only made it easier to handle snaps, but "
            "allowed for better clock management and clearer running lanes. "
            "Just the kind of adjustment you&rsquo;d expect from a savvy "
            "vet like Baker!",

            "My 4th and final point, and my clear favorite, was a fucking "
            "block. Yes, you heard me. A block. From a quarterback. That is "
            "the main example of why this was an excellent performance. Not "
            "300 yards passing or 5 TD throws. A simple football play. "
            "Because hey, Baker is a simple football guy! And on a simple "
            "football run, Baker did what few quarterbacks would even "
            "consider doing.",

            "Late in the third quarter, Bucs running back Kenny Gainwell "
            "broke out for a deep rush into the second level. As Gainwell "
            "cut back across the open field, Baker took off. Turning from "
            "quarterback to the lead damn blocker, Mr. Mayfield met Jessie "
            "Bates III around the 10-yard line. But he didn&rsquo;t stop "
            "after contact, no sir, he continued to run those feet. "
            "Blocking Bates through the end zone and out of bounds. Sitting "
            "Jessie Bates straight on his ass into a puddle. Not only did "
            "Baker block this dude into the ground, but he got up and "
            "started scrapping with him!",

            "Now, if you can seriously find another example of a modern "
            "quarterback putting this amount of effort in for his guys, "
            "becoming a lead blocker and blocking a starting safety into "
            "the fucking floor, I will end this BAKE or SHAKE column today. "
            "But you can&rsquo;t. Because Baker is truly one of a kind.",

            "Now, jokes aside for a moment. I truly love watching this man "
            "play football. This is not the first time Baker has been a "
            "lead blocker, not the first time he&rsquo;s scrapped for his "
            "boys, and it will not be the last, I promise you that! Baker "
            "is a true football player, and the NFL is a better place with "
            "Baker in it.",

            "There are plenty of doubters of Baker. I&rsquo;ve spoken to "
            "many of you since starting this column (you know who you "
            "are&hellip;) and there are many more I haven&rsquo;t spoken "
            "to, but I know are out there. Baker has been doubted since the "
            "day he stepped onto that gridiron. From a walk-on at Texas "
            "Tech, to a walk-on at Oklahoma, to winning the Heisman, being "
            "selected number one overall. Leading the Browns to their first "
            "playoff victory in 26 years. Falling from grace before leading "
            "one of the greatest 4th-quarter comebacks in NFL history for "
            "the Rams. So, you can doubt Baker all you want, but one thing "
            "you cannot deny is that no one plays harder or will put their "
            "neck on the line like Baker does. And for those of you who can "
            "watch this man play and not get a smile on your face, I truly "
            "pity you.",

            "From the great words of Pete Weber:",

            {"quote": "&ldquo;Hate me or love me, you still watched. That&rsquo;s all "
            "you could do.&rdquo;",
             "cite": "Pete Weber"},

            "And I can&rsquo;t think of a better quote to describe Baker.",

            "Cut it, print it, take it to the fucking bank. I don&rsquo;t "
            "care what you do.",

            "But that&rsquo;s a fucking BAKE!",

            "<em>Ya boi, Nathanael Alan Kjormoe</em>",

            "<em>Ed. Note: You heard it here first. This week against the "
            "Bears, the Buccaneers will win 27-24. Led by a 4th-quarter "
            "come-from-behind win from the comeback kid, Baker Mayfield. "
            "Also, Baker scored me 1.40 points in fantasy, and I lost by 8 "
            "points. My backup Dak Prescott had 19.80. Damn.</em>",
        ],
    ),
    dict(
        slug="on-the-hill-get-your-popcorn-ready",
        kind="On the Hill",
        title="On the Hill",
        sub="Get Your Popcorn Ready",
        author="Henry Houghton",
        date="Week 9",
        body=[
            {"img": [("alabama-lsu-touchdown.jpg", "An Alabama ball carrier celebrates in the end zone against LSU", "45% 35%")]},

            "Last night we were presented with the first College Football "
            "Playoff ranking of the season! As an Alabama fan, I was "
            "thrilled with the committee&rsquo;s SEC bias and my "
            "team&rsquo;s placement. As for the rest of the country&hellip; "
            "I&rsquo;m not so sure. The rankings are all over the place in "
            "comparison to the AP poll causing a lot of confusion. "
            "Thankfully, with so many ranked matchups this weekend, this "
            "initial ranking can be taken with a grain of salt. There is "
            "bound to be even more drama on Saturday with SIX ranked "
            "matchups between top-20 teams. Once we can get a couple more "
            "in-conference games under our belts, we&rsquo;ll have a much "
            "better idea as far as what the field is going to look like. "
            "For college football fans, we are entering primetime. On "
            "Saturday, cancel your plans, stock the fridge, and get ready "
            "to stare at your TV for 12 straight hours!",

            "## College Football Playoff Rankings",

            "November 3, 2026",

            ["1. Miami",
             "2. Georgia",
             "3. Utah",
             "4. Indiana",
             "5. Alabama",
             "6. Kentucky",
             "7. Texas",
             "8. UCLA",
             "9. BYU",
             "10. Ole Miss",
             "11. Notre Dame",
             "12. Ohio State"],

            "## Get Your Popcorn Ready",

            "Alabama was off this weekend after a brutal stretch of games "
            "through October, and I figured it was only right that I took a "
            "bye week of my own. Crimson Tide faithful are still in "
            "recovery mode following a 20-17 loss at home to the Georgia "
            "Bulldogs and a 26-10 beatdown at Tennessee just a week later. "
            "I won&rsquo;t lie, it was quite nice not having to stress over "
            "my favorite squad this week. I took care of some cleaning, "
            "played some RuneScape: Dragonwilds with the fellas, and "
            "evaluated some teams I haven&rsquo;t watched this season. With "
            "that being said, Saturday cannot get here soon enough! In what "
            "is scheduled to be the final mandatory annual matchup between "
            "Alabama and LSU, the stakes couldn&rsquo;t be higher. Both "
            "teams were featured in the preseason top-15 poll and despite a "
            "lot of roster questions heading into the season, both SEC "
            "powerhouses are legit championship contenders. Since then, "
            "both squads have faced two hard losses. Sadly, the playoff "
            "can&rsquo;t be exclusive to the SEC and Big Ten so one of "
            "these teams will most likely miss the playoff with a loss this "
            "weekend. Obviously, there is no guarantee the victor will "
            "breeze through the rest of their season with easy wins, but I "
            "get the feeling that we&rsquo;ll look back in a month at this "
            "game as a major turning point for both teams.",

            "## LSU Tigers",

            "In the famous words of coach Kiffin: &ldquo;get your popcorn "
            "ready&rdquo;. The Tigers come into the weekend sitting at 6-2 "
            "and ranked #15 nationally. Nothing in Baton Rouge has "
            "generated more buzz over the past year than the arrival of "
            "Lane Kiffin. A matchup made in heaven! A greasy coach at a "
            "greasy program. Saltiness aside, Kiffin has proved to be one "
            "of the top offensive minds in all of football and recently "
            "resurrected the Ole Miss football program. Before heading to "
            "Oxford, Kiffin did a phenomenal job as the offensive "
            "coordinator at Alabama where Nick Saban resurrected his "
            "career. In his recent move to LSU, Kiffin received a lot of "
            "hate for how he handled his Ole Miss departure. As poorly as "
            "he handled the situation, Lane doesn&rsquo;t owe Oxford "
            "anything; he completely brought them back on the map and they "
            "should be thanking him.",

            "The biggest selling point this off-season in getting Kiffin to "
            "sign as head coach of the Tigers was LSU&rsquo;s spending "
            "power. Louisiana State has an estimated value of $1.2 billion, "
            "more than double Ole Miss&rsquo; worth. In today&rsquo;s "
            "collegiate environment, spending power is the name of the "
            "game. Kiffin wasted no time in the transfer portal upon his "
            "arrival at LSU and quickly acquired the highly sought-after "
            "transfer QB, Sam Leavitt. Leavitt had a bit of a shaky start "
            "this season, but has responded strongly in the past few games. "
            "Kiffin and Leavitt run a high-powered offense averaging 40 "
            "points per game this season. They lead the SEC at 510 yards "
            "per game and have kept defenses on their heels all season. WR "
            "Jackson Harris has had the hot hand for the Tigers with 15 "
            "catches for 263 yards and 4 TDs in the past 2 games! Watch out "
            "for Harris against a banged up Alabama secondary.",

            "The game will be played in Baton Rouge at Death Valley with a "
            "surprising 3:30 ET kickoff. Kiffin expressed to reporters this "
            "week that he thought Alabama had the advantage with the "
            "decision to make it a daytime kickoff instead of the Tigers "
            "hosting a night game. To be fair, he has a point. That stadium "
            "is intimidating at night, especially when you&rsquo;re "
            "Alabama. Give the fans a chance to spend the day getting "
            "liquored up and scream their vocal cords out at the ballgame. "
            "Maybe it will end up being a blessing for LSU to switch up the "
            "vibe, they&rsquo;ve lost at home to Alabama in night games all "
            "but once in the past 15 years.",

            "## Alabama Crimson Tide",

            "It&rsquo;s been a season of a lot of growth, but also a lot of "
            "growing pains. Redshirt freshman QB Keelon Russell has been "
            "the center of the show for Alabama, showing flashes of "
            "greatness in every game. He looks like a mix of the arm of Mac "
            "Jones and the legs of Jalen Milroe, a pretty elite package. "
            "While there has been brilliance, Russell has been prone to "
            "turnovers early on. Forcing throws in pressure situations and "
            "ball security in the pocket have been an issue thus far for "
            "Russell and the Tide offense. When Alabama visited Neyland "
            "Stadium a few weeks ago, the crowd noise absolutely shut the "
            "offense down. We can only hope that Russell and OC Ryan Grubb "
            "have learned from this experience and figured out a "
            "communication plan. Death Valley, no matter the time of day, "
            "is deafening. I think this is the biggest thing to watch for "
            "Alabama this Saturday.",

            "Star WR Ryan Coleman-Williams looks to return to the field "
            "this weekend after missing the last two games with a leg "
            "injury. He underwent a minor knee procedure but looks to be "
            "healthy and ready to go on Saturday. While Alabama is loaded "
            "at the wide receiver position and guys did a great job "
            "stepping up in Coleman-Williams&rsquo; absence, the offense "
            "has clearly missed his big-play ability. Establishing a "
            "run-game and long possessions will be the key to "
            "Alabama&rsquo;s success this weekend. Keeping the LSU offense "
            "off the field needs to be the #1 priority. I think in all of "
            "the changes in recent years within the program, my favorite "
            "part has been the rise of Defensive Coordinator Kane Wommack. "
            "He has brought a new fire and discipline to the Crimson Tide "
            "defense that hasn&rsquo;t been present since Saban. The "
            "ultimate goal NEEDS to be joyless murder-ball. If the "
            "secondary can stay healthy, I like Alabama&rsquo;s chances of "
            "stirring things up against Leavitt and the Tigers.",

            "Alabama Head Coach Kalen DeBoer has as much to play for this "
            "weekend as anybody. It&rsquo;s crazy to think that "
            "back-to-back seasons of 9-3 isn&rsquo;t getting the job done, "
            "but in Tuscaloosa, that&rsquo;s not living up to the standard. "
            "I like Kalen and think he&rsquo;s done about all he can "
            "stepping into a nearly impossible role to fill. However, this "
            "Saturday marks arguably the most important game of his career "
            "at Alabama and it&rsquo;ll be interesting to see if he&rsquo;s "
            "got his guys ready. These are the games you come to Alabama to "
            "play. You gotta want it more than the man across from you. "
            "DeBoer has been around football long enough to know "
            "what&rsquo;s at stake. It&rsquo;s eat or starve in Baton "
            "Rouge.",

            "This rivalry means more to me than any game in any sport. I "
            "feel honored to have witnessed some of the battles between "
            "these two schools through the years. The TJ Yeldon "
            "&lsquo;Grave Digger&rsquo;. Zach Mettenberger crawling off the "
            "field. Ruining Leonard Fournette&rsquo;s Heisman campaign. "
            "Burrow Super Team vs. Tua Super Team. It just doesn&rsquo;t "
            "get better. As much as I can&rsquo;t stand LSU and despise "
            "playing them, I&rsquo;m going to miss playing them every year. "
            "It&rsquo;s one of those traditions that is perfect the way it "
            "is. Would you separate peanut butter and jelly? Hell no. If it "
            "ain&rsquo;t broke, don&rsquo;t fix it. Either way, the rivalry "
            "will live on in college football history and will make their "
            "less-frequent matchups mean even more. Here&rsquo;s to a great "
            "game this weekend and cheers to an incredible rivalry. Roll "
            "Tide!",

            "## Games to Watch: Week 9",

            ["(#1) Miami @ (#11) Notre Dame",
             "(#3) Utah @ (#7) BYU",
             "(#9) Alabama @ (#15) LSU",
             "(#2) Georgia @ (#12) Ole Miss",
             "(#8) Kentucky @ (#16) Tennessee",
             "(#10) Texas @ (#19) Missouri"],
        ],
    ),
    dict(
        slug="hawks-talk-fleury",
        kind="Column",
        title="Hawks Talk",
        author="Nate Kjormoe",
        date="Week 8",
        team="seahawks",
        body=[
            {"img": [("seahawks-sideline-playsheet.jpg", "A Seahawks assistant coach walks the sideline with his play sheet at Lumen Field", "50% 28%")]},

            {"quote": "&ldquo;It was the best of times, it was the worst of "
            "times.&rdquo;",
             "cite": "Charles Dickens, A Tale of Two Cities (1859)"},

            "As Dickens finished that iconic verse, it was the winter of "
            "despair. Now, how did we get to this winter of despair? "
            "I&rsquo;ll tell you. Coming off the highest accomplishment in "
            "the sport, winning the coveted Super Bowl Championship and "
            "being named world champions, you&rsquo;d think the Seattle "
            "Seahawks would be on the highest of highs. But that has not "
            "been the story in the 2026 season. If I had been told at the "
            "beginning of the season that the Seahawks would be 4-4 coming "
            "out of Week 8, I would have laughed in your face.",

            "And my laughter would not have been unfounded. As the "
            "defending Super Bowl champs, we did what most champions "
            "can&rsquo;t do.",

            "The most common theme of a Super Bowl-winning team is "
            "typically turnover. We live in a copycat league, and teams "
            "want to replicate what successful programs do. A trophy "
            "normally results in other teams calling for coaches and "
            "trading for players to absorb some of that championship "
            "pedigree. And this certainly happened to the Seahawks after "
            "their win. The Seahawks lost running back Kenneth Walker III, "
            "along with Boye Mafe, Coby Bryant, Riq Woolen, and Dareke "
            "Young. Out of those five, only Walker and Bryant were starters "
            "in the Super Bowl.",

            "MEANING&hellip; THE SEATTLE FUCKING SEAHAWKS RETURNED 48/53 "
            "PLAYERS AND 88% OF TOTAL SNAPS.",

            "Returning this many players after a Super Bowl win is nothing "
            "less than rare. So, what the fuck happened? Well, if I were "
            "one to point fingers, which I certainly am, I would say "
            "there&rsquo;s only one clear answer. So, let&rsquo;s examine "
            "the facts.",

            "Our defense is still elite. Coming into this game, the Hawks "
            "held teams to a historic level of 233.9 yards per game through "
            "seven games. This was on pace to rank #1 among defenses this "
            "century! We ranked 1st in total yards allowed, 1st in passing "
            "yards allowed, 4th in points allowed, and 6th in rushing yards "
            "allowed. A dominant defense that arguably is beating its "
            "predecessor, the 2025 Dark Side, who, as mentioned, just won a "
            "Super Bowl. Even with the Minnesota Vikings&rsquo; dominant "
            "run, the Seahawks were still averaging 38 fewer yards allowed "
            "per game. And coming off a performance where they held the "
            "Kansas City Chiefs offense out of the red area for an entire "
            "game and held the leading rusher in the NFL to 36 rushing "
            "yards (yes, that was K9, let&rsquo;s not bring it up). This "
            "defense has clearly displayed that it is the #1 defense in the "
            "league.",

            "So, if it&rsquo;s not the defense, where does the finger lie?",

            "As previously mentioned, the Hawks returned 48/53 players from "
            "the Super Bowl-winning team, specifically returning 14/15 "
            "major offensive contributors. The offensive line at the end of "
            "last season ranked 15th overall and 10th in run blocking. The "
            "WR room had the #1 ranked player in Jaxon Smith-Njigba, and a "
            "running back room with 2 of the top 10 ranked players (K9 2nd, "
            "Zach Charbonnet 7th) per PFF grading. Now get this, because "
            "here&rsquo;s the fucking kicker. Sam Darnold finished the 2025 "
            "NFL season ranked 9th in PFF overall grade among qualifying "
            "QBs.",

            "FUCKING 9th!!",

            "So, we return 14/15 offensive players, have previously ranked "
            "top-10 units in almost every aspect, and we are 2-6&hellip; Ah "
            "fuck, sorry, I meant 4-4. Feels like 2-6, let&rsquo;s be "
            "honest, and it very well could be. We beat the New England "
            "Patriots with a backup QB, who, at the time, let&rsquo;s be "
            "honest, were not up to form (now 5-3 and playing well). And we "
            "beat the Chiefs, which, up until this Bears performance, felt "
            "like the Hawks&rsquo; true form, but now feels like the "
            "outlier of the season. It feels like an outlier mainly because "
            "our offense was actually able to play complementary to our "
            "defense for once this season.",

            "Our offense playing complementary football is the outlier.",

            "Through eight games, our offense has not played good football. "
            "Hell, it&rsquo;s barely played football, period. Going into "
            "this game, we were 23rd in run success rate, 20th in red-area "
            "conversions, 21st in third-down conversions, and 27th in "
            "turnovers. We ranked in the bottom 10 in most meaningful "
            "categories on offense. A strong contrast to our defense. Our "
            "only option is throwing to JSN, who, fuck it, why not? "
            "He&rsquo;s the best WR in the league. But overall, this has "
            "been an abysmal display of offensive football thus far this "
            "season.",

            "Yes, Sam Darnold has not performed well. I have been a huge "
            "Darnold supporter through this season. Hell, the man "
            "didn&rsquo;t turn the ball over once throughout the playoffs. "
            "He was decisive last season and, like I mentioned, finished "
            "9th in the league. This year, however, he has looked lost. "
            "Aside from the turnovers, and that is a large "
            "&ldquo;aside&rdquo; because it&rsquo;s a fucking problem, Sam "
            "looks genuinely uncomfortable. He has quick feet, is out of "
            "rhythm, and is missing his steps. This is resulting in him "
            "missing his reads, missing his throws, and throwing picks. He "
            "has not played well. But to Sam&rsquo;s credit, he is playing "
            "under a 42.3% pressure rate (5th highest among qualified QBs) "
            "and has taken 14 sacks this season, tied for 12th most. The "
            "point is, Sam has not been put in a position for success this "
            "season, especially with the disastrous run game this year. We "
            "can&rsquo;t give up on Sam just yet, or we&rsquo;re just as "
            "bad as the Vikings. And we all know they&rsquo;re a fraud of a "
            "franchise this year.",

            "Nate, wtf are we talking about right now? Great point, got "
            "lost in the ramble.",

            "So, where am I leading this? Essentially, we took something "
            "beautiful and nice and fun, and in one offseason, one man "
            "turned this into a disastrous giant turd. And who is that man?",

            "Brian Fucking Fleury.",

            "This Bears game was disgusting to watch. There simply was no "
            "game plan. For fuck&rsquo;s sake, who runs the ball "
            "back-to-back with six minutes left in the fourth "
            "quarter&hellip; DOWN 10!! The protection plan has been, and "
            "still is, nonexistent. Especially with the pressure rate in "
            "mind I mentioned earlier. The game plan was inconsistent, to "
            "say the least. I genuinely believe a high schooler playing "
            "Madden could have called a better game than Brian Fleury in "
            "this performance. Not to mention, we just traded for an "
            "eight-time Pro Bowl left guard, and we ran 47.1% to the right "
            "side of the ball, and only 23.5% went to Quenton "
            "Nelson&rsquo;s side (4/17 directly behind Nelson). Takes a "
            "real genius to call that.",

            "And let&rsquo;s make one thing abundantly clear. This is not "
            "some knee-jerk reaction to one embarrassing Monday Night "
            "Football performance. We are EIGHT weeks into the season, and "
            "the same offensive deficiencies have plagued this team since "
            "Week 1. No rhythm, no consistency, no identity. By Week 6, "
            "this offense ranked 25th in EPA per play and 30th in rushing "
            "EPA per carry. The coaching staff publicly acknowledged these "
            "struggles, promising adjustments. And for one glorious week "
            "against Kansas City, it looked like they had finally figured "
            "something out. Then came Chicago. One third-down conversion in "
            "eleven attempts, another nonexistent rushing attack, and an "
            "offense that looked completely lost. At what point does this "
            "stop being an execution problem and start becoming a coaching "
            "problem? Eight weeks of the same mistakes, eight weeks of "
            "failed adjustments, and eight weeks of watching a "
            "championship-caliber roster struggle to move the football. "
            "That&rsquo;s not a coincidence. That&rsquo;s a pattern. And "
            "patterns start at the top.",

            "Occam&rsquo;s Razor&hellip;",

            "The simplest explanation is usually the most likely answer. "
            "The Seattle Seahawks have returned almost all their players, "
            "even adding new pieces for strength. We run almost the same "
            "scheme and have maintained most of our coaching staff. Yet we "
            "are worse in every aspect of the offense (JSN excluded). The "
            "common denominator? Brian Fleury. The offense looks confused, "
            "out of rhythm, and without a plan. Much like a ship without a "
            "captain.",

            "We have a true captain, Mike Macdonald. And it&rsquo;s time "
            "for him to make the tough call.",

            "Fleury needs to go, or at least step down from play-calling "
            "responsibilities. Although firing an OC midseason rarely "
            "results in a successful turnaround, does anyone truly believe "
            "we would do any better with Fleury? Right now, Mike needs to "
            "send a message. He needs to show his defense he supports them "
            "by not blaming them for the offense&rsquo;s shortcomings. He "
            "needs to show his offense this mediocre performance will not "
            "go unpunished. And he needs to shift this downward spiral.",

            "Now, I know what you&rsquo;re thinking. Nate, you can&rsquo;t "
            "just fire your offensive coordinator halfway through the "
            "season and expect everything to magically fix itself. And "
            "you&rsquo;re right. But here&rsquo;s the thing: we have "
            "options. Jake Peetz, our current passing game coordinator and "
            "quarterbacks coach, served as LSU&rsquo;s offensive "
            "coordinator and play-caller in 2021. Justin Outten, our run "
            "game coordinator, served as the Denver Broncos&rsquo; "
            "offensive coordinator in 2022 and even took over play-calling "
            "duties for their final two games. Hell, both of these guys "
            "have more experience calling offensive plays than Fleury had "
            "when we handed him the keys to a Super Bowl-winning offense. "
            "And who says we even have to fire Fleury? Strip him of "
            "play-calling responsibilities, hand the headset to Peetz, and "
            "let Fleury focus on game planning and preparation. Is that "
            "guaranteed to fix this offense? Absolutely fucking not. But "
            "doing the same thing for another nine weeks and expecting "
            "different results isn&rsquo;t exactly a winning strategy "
            "either. At some point, Macdonald has to make a change. Because "
            "right now, standing still might be the worst decision of all.",

            "There is so much to fix, and moving into Week 9, there&rsquo;s "
            "not a lot of time to fix it. Can our defense hold its own? "
            "That&rsquo;s not a question in my mind. Can this offense turn "
            "it around and play well enough to support their team through "
            "the season and into the playoffs? A different question "
            "entirely, and certainly not one I&rsquo;d like to answer at "
            "this time.",

            "Hopefully yes. Likely no. But there is time.",

            "<em>Ya Boi, Nathanael Alan Kjormoe</em>",
        ],
    ),
    dict(
        slug="week-8-bengals-titans",
        kind="Game of the Week",
        title="Cincinnati 43, Tennessee 36",
        author="Adam Long",
        date="Week 8",
        teams=("titans", "bengals"),
        records=("1-7", "5-2"),
        venue="Paycor Stadium, Cincinnati, Ohio",
        body=[
            {"img": [("burrow-endzone-titans.jpg", "Joe Burrow walks into the end zone with the ball held out as Titans defenders look on", "55% 40%")]},

            "A Big XII football game broke out in the NFL this weekend in "
            "Cincinnati. Instead of doing my usual play by play recap of "
            "everything that went down in this instant classic, I might "
            "spend a little time talking about both teams as a whole. How "
            "this game in particular went for them, where they&rsquo;re at, "
            "and their outlook for the future. Let&rsquo;s dive in and "
            "start with the team that won this game, the Cincinnati "
            "Bengals.",

            "OK, Who Dey nation. You got the win. Nice work! But do you "
            "have that old, familiar feeling? The same one that&rsquo;s "
            "crept on you the last half-decade? That you need to rely on "
            "your offense to score 40+ to have any chance to win with this "
            "defense? Alright alright, I know things are better in Cincy on "
            "the defensive side of the ball, especially with the addition "
            "of DT Dexter Lawrence II. But yeesh, giving up 36 to the "
            "Titans in a shootout and making Cam Ward look like prime "
            "Mahomes? Not great. Hopefully just a blip on this unit&rsquo;s "
            "radar, as they have been overachieving compared to "
            "expectations pretty considerably this season. The pass rush "
            "and run stopping have been elite, so I do believe that this "
            "performance was simply an outlier in their overall defensive "
            "output thus far. DE Boye Mafe has been spectacular and is "
            "among the best edge rushers in football through eight weeks.",

            "So now that the boring part is out of the way (Sorry, Sexy "
            "Dexy. I still love ya.), let&rsquo;s talk about the fun part! "
            "This Bengals offense is B-A-C-K. Yeah, Green Bay, "
            "Ja&rsquo;Marr and Tee heard you talking. &ldquo;We have the "
            "best receiver duo in the league! We&rsquo;re going to win it "
            "all this year!&rdquo; Well, no, you don&rsquo;t, and no, you "
            "aren&rsquo;t. The NFL is simply more fun when #1 and #5 for "
            "Cincy are going bar for bar and both putting up 100+ yards per "
            "game. How about we add in a sprinkle of TE Mike Gesicki "
            "getting busy in the end zone so far this year? He is currently "
            "tied with Mr. Chase et al. at second in the league in "
            "touchdown receptions this season. This air-raid passing attack "
            "is no surprise, of course, when you look at the man driving "
            "the Bengal bus under center. Cincinnati QB Joe Burrow is my "
            "MVP pick halfway through the year, and he was also my MVP pick "
            "in the preseason. Coincidence? I think not. Burrow is all the "
            "way back, and leads the league in touchdown passes to this "
            "point in the year. He is on pace to sniff 50 (!) touchdown "
            "passes, a feat which has not been accomplished since Mahomes "
            "in 2018, and only two other times in league history. He is "
            "absolutely lighting it up this season. Burrow threw for 450+ "
            "yards in this one to go along with six total touchdowns, and "
            "shook off three pretty silly interceptions to a ball-hawking "
            "Titans defense. Actually, not the whole defense, just safety "
            "Amani Hooker, who had all three picks for Tennessee&rsquo;s "
            "defense.",

            "That&rsquo;s really the only bright spot for Tennessee "
            "defensively. The loss of All-Pro DT Jeffery Simmons really "
            "hurts this team. The Titans defense allowed over 500 yards to "
            "this Bengals offense, but the only reason this game was even "
            "close was due to the offensive explosion from much-maligned QB "
            "Cam Ward. I am a staunch Cam Ward defender, and Sunday was the "
            "first time I have been vindicated in that regard. Ward played "
            "the best game of his career, throwing for 300+ yards along "
            "with two scores and piloting the Titan offense to 440 yards of "
            "total offense. Ward looked competent under center, and finally "
            "was able to capitalize on the natural ability he has to extend "
            "off-script plays. Tennessee RB Tony Pollard has been a "
            "nightmare for opposing defenses as well recently, scoring five "
            "touchdowns and rushing for nearly 250 yards in his last two "
            "games.",

            "So, what&rsquo;s the outlook? I firmly believe Cincinnati is a "
            "Super Bowl contender in a relatively weak AFC. If this offense "
            "can look half this good week in and week out, Burrow has a "
            "chance to make good on his promise to finally bring a Lombardi "
            "to Cincinnati. For Tennessee, things are definitely looking "
            "better. Ward has looked less lost as of late, and the offense "
            "is starting to gel. Lots of draft capital for Titans fans to "
            "look forward to in the coming years, so the outlook is pretty "
            "far from bleak. Just keep holding the line and improving on "
            "what you are doing well, Robert Saleh. There are brighter days "
            "ahead.",
        ],
    ),
    dict(
        slug="state-of-the-football-week-8",
        kind="State of the Football",
        title="State of the Football",
        sub="Week 8",
        author="Adam Long",
        date="Week 8",
        body=[
            {"img": [("bucs-falcons-pile.jpg", "Buccaneers and Falcons players pile up at the goal line in heavy rain", "50% 30%")]},

            "Alright boys and girls, how was that one for ya? Week 8 has "
            "probably been the best week of football yet in my eyes. Is "
            "that because my Commanders got a big win and the Cowboys blew "
            "a double-digit fourth quarter lead to lose to the (checks "
            "notes) lmao, Cardinals? Yeah, probably. But we had some real "
            "classics this week! Let&rsquo;s dive in, match by match, as I "
            "guide you through all of the fireworks from Sunday.",

            "Well, technically we&rsquo;re not starting with Sunday, but "
            "with Thursday! A real marquee matchup between legit MVP "
            "candidates Jordan Love and Bryce Young took place on Thursday "
            "night in chilly Green Bay. The visiting Panthers were coming "
            "off an embarrassing division loss to the Buccaneers, and the "
            "Packers were coming off of Roughing the Passer-gate. Both "
            "teams were pissed off and needed a victory to get things back "
            "on track. Green Bay lit up the reeling Carolina secondary and "
            "ended up securing the win not only with the efficiency of "
            "their passing attack, but the stoutness of their pass rush, "
            "keeping Young&rsquo;s options limited through the air.",

            "Off to JerryWorld, where the Cowboys looked to be heating up. "
            "After a thorough drubbing of the Eagles in primetime last "
            "Monday, the &ldquo;Greatest Offense There Is&rdquo; was "
            "looking past the visiting Cardinals. A classic trap game for "
            "Dallas, although trap games generally come when the better "
            "team loses. Dallas is just not a very good team period. This "
            "defense is (say it with me!) the worst in the NFL. I "
            "don&rsquo;t want to take anything away from Quarterbacking "
            "Icon and Absolute Legend QB Gardner Minshew, who lit up the "
            "Dallas secondary all day and led his Cardinals to a "
            "much-needed win. This Arizona team is scrappy, man, and "
            "Minshew still looks great slinging the pill. I expect the "
            "Arizona Football Cardinals to notch a few more wins under "
            "their belt this season as they will undoubtedly look to play "
            "spoiler to the bigger fish in their division.",

            "Oof, Jacksonville vs. Indy is our next one. Take a look at the "
            "final score of this one. Yep, there&rsquo;s your analysis. "
            "Nothing to be said here aside from the Jaguars are a top-end "
            "NFL team and the Colts are a very bottom-end NFL team. Add in "
            "that Indy&rsquo;s morale has likely never been lower following "
            "the exodus of future Hall of Famer OG Quenton Nelson to "
            "Seattle and the departure of future Hall of Very Good-er DE "
            "DeForest Buckner back to California, and you have a recipe for "
            "a 42-7 loss. Jonathan Taylor and Josh Downs will be repping "
            "new teams here before the end of this week, I would be "
            "surprised if the Colts won another game this season. For "
            "Duuuuuval, nice work beating up on a weak division opponent. "
            "Lawrence and Tuten look great, and we even had a Brian Thomas "
            "Jr. sighting! Probably just looking to boost his value before "
            "the deadline. Indianapolis appears on a collision course with "
            "Jeremiah Smith, and Jacksonville has all but wrapped up their "
            "division after eight weeks.",

            "The Browns and the Steelers rematched after Week 4&rsquo;s "
            "Thursday Night matchup, and the Steelers ended up getting the "
            "last laugh in this one after losing to their division rivals "
            "in primetime. This time, a full beatdown to the tune of 27-6 "
            "resulted, where TJ Watt and the Pittsburgh pass rush had QB "
            "Deshaun Watson (rightfully) in hell all day. Watson did throw "
            "for 300+ yards with help from TE Harold Fannin Jr., who got "
            "loose for 154 yards and has quietly been one of the "
            "league&rsquo;s best receiving tight ends this season. The "
            "Steelers take over position A atop the AFC North and rise to "
            "6-2.",

            "In one of the strangest football games that you will ever see, "
            "the Tampa Bay Buccaneers defeated their division rival Atlanta "
            "Falcons in a Florida monsoon. Two different offensive "
            "philosophies going head to head here. The Falcons, who have a "
            "great running back, would not stop trying to throw the ball. "
            "The Buccaneers, who have several great running backs, did not "
            "stop running the ball. Falcons QB Michael Penix Jr. completed "
            "roughly 30% of his passes and threw four interceptions. "
            "Buccaneers QB Baker Mayfield did not complete a pass on three "
            "attempts. Tampa Bay dominated 16-0 behind nearly 300 rushing "
            "yards from their backfield. Both NFC South clubs are now 3-5, "
            "and the division is wide open.",

            "Ravens and Bills was an unfortunate one if you love football, "
            "as Buffalo got a 36-10 victory in a very boring game. The "
            "story from this one was not Buffalo&rsquo;s dominance but "
            "rather the fact that Baltimore QB Lamar Jackson was injured on "
            "his very first play after returning from an ankle injury that "
            "had sidelined him for nearly a month. Jesse Minter announced "
            "that they had placed Jackson on injured reserve after the "
            "game, effectively ending Baltimore&rsquo;s already "
            "injury-muddled season. For Buffalo, the NFL&rsquo;s best team "
            "took care of business against the reeling Ravens, and Josh "
            "Allen is quietly on pace to break Cam Newton&rsquo;s QB "
            "rushing touchdown record through eight weeks. He needs six "
            "more to do it, and has ten games remaining.",

            "Turning now to a much better football game, the Detroit Lions "
            "handed the red-hot Minnesota Vikings their first loss in "
            "nearly one calendar year. Minnesota was riding an eleven game "
            "win streak into this contest, not having lost a game since the "
            "addition of defensive coordinator Brian Flores last season. "
            "This Vikings defense is absolutely the best in football, and "
            "held the high-flying Lion offense to only 19 points in this "
            "one. Unfortunately, Minnesota&rsquo;s offense is abysmal. When "
            "looking at offensive EPA statistics, the Vikings rank higher "
            "than only the Titans and the Chargers. Very poor company, to "
            "say the least. WR Justin Jefferson had an unbelievable "
            "touchdown catch, but there is very little hope for a deep "
            "postseason run in the Twin Cities unless HC Kevin "
            "O&rsquo;Connell can get his offense to start scoring "
            "routinely. Especially considering the meat grinder that is the "
            "NFC North.",

            "A shootout in the Big Apple! Just like we all expected. The "
            "Raiders bounced back from a four game losing streak to take "
            "out the Jets on the road, propelled to victory behind big days "
            "from QB Kirk Cousins and TE Brock Bowers. Cousins has quietly "
            "been one of the league&rsquo;s most efficient passers, and "
            "looked fantastic against a very, very, very bad Jet defense. "
            "On the bright side for Gang Green, the offense is actually "
            "pretty good! QB Geno Smith, one of the last true gunslingers "
            "in football, is putting up points, and the Jets have a very "
            "balanced, explosive offense. Weird, right? On that note, it is "
            "time for HC Aaron Glenn to be shown the door. Can&rsquo;t have "
            "a defensive-minded HC running a team with such a poor "
            "defensive unit.",

            "If you&rsquo;d like to check out my thoughts on the Game of "
            "the Week between the Titans and Bengals, click <a "
            "href='/posts/week-8-bengals-titans'>here</a>. (Yes, "
            "you&rsquo;re reading that right. I&rsquo;m tired of writing "
            "about Chiefs games. I know they lost, but it&rsquo;s been "
            "years.)",

            "The Battle of SoFi took place last Sunday between the Chargers "
            "and Rams. Booooooring. News flash! Justin Herbert has "
            "completely forgotten how to play quarterback. The Chargers are "
            "the worst team in professional football and the way they are "
            "playing right now, 0-17 is not out of the question. The Rams "
            "also don&rsquo;t look very good but at least were able to "
            "climb back to 4-4 following a very poor start. That keeps them "
            "in the thick of things in the NFC West (sort of), but any "
            "further stumbling from the preseason darlings will effectively "
            "end their season. And who comes to town next week, but the "
            "big, bad Washington Commanders&hellip;",

            "The Patriots and Dolphins played in a divisional clash, where "
            "Mike Vrabel and his squad took care of business against an "
            "inferior opponent to get right back on track and improved to "
            "5-3. Although the score was close (26-19), I felt the Patriots "
            "were pretty firmly in control from wire to wire in this one. "
            "These teams know each other better than anyone, and divisional "
            "games halfway through the season can get weird. New England "
            "got the win here based on their coaching staff and team just "
            "being better than Miami&rsquo;s. Hard-hitting analysis, I "
            "know, but what? You want me to talk about how exciting it is "
            "watching Rhamondre Stevenson run between the tackles? Get "
            "real.",

            "In what probably should&rsquo;ve been the game of the week, "
            "the Broncos defeated the Chiefs to improve to 6-2. The Chiefs "
            "fell to 5-2 and have now lost two straight after starting the "
            "year off undefeated. Denver has seemed to assuage most of "
            "their offensive concerns in recent weeks, as HC Sean Payton "
            "has once again gotten comfortable calling plays and QB Bo Nix "
            "has started to turn it on. This defense can propel Denver to a "
            "deep postseason run yet again. Kansas City, trade for Josh "
            "Downs. Or sign Tyreek Hill. Or just find literally anyone who "
            "can play receiver.",

            "And now, for the moment you&rsquo;ve all been waiting for! THE "
            "WASHINGTON COMMANDERS WON THIS WEEK!!! Jump around, sing, "
            "dance, kiss a baby. Party like it&rsquo;s 2024! Now I know "
            "that we beat a Philadelphia Eagles team that has spent more "
            "time in the emergency room than in the end zone this season, "
            "but damn it, a divisional win is a divisional win, especially "
            "with all the pain Philly has put us through in recent years. "
            "After jumping out to a ten point lead in the first half, the "
            "Eagles hid under the bed for the rest of the game as QB Jayden "
            "Daniels reminded everyone that he&rsquo;s still really good. "
            "Despite Washington&rsquo;s procedural woes this year, Daniels "
            "has been extremely effective when he has been on the field. "
            "Beat the Rams on the road next week and anything is possible "
            "in this division. Yes, I&rsquo;m clearly biased. No, I do not "
            "care. Write your own damn article!",

            "Monday night was one of my most anticipated games of the year, "
            "the immovable object vs. the unstoppable force. Caleb Williams "
            "and his Chicago Bears came to town to take on the defending "
            "champs, and put the entire league on notice. Chicago dominated "
            "the vaunted Seattle defense, winning in convincing fashion to "
            "the tune of 34-17. Chicago is now firmly my midseason favorite "
            "to win the NFC and advance to their first Super Bowl in 20 "
            "years. Seattle is currently being held hostage from success "
            "this year by offensive coordinator Brian Fleury, their first "
            "year man who still somehow does not understand that the "
            "Seahawks should target WR Jaxon Smith-Njigba 95 times per game "
            "if they want to win. He is leading the NFL by 259 receiving "
            "yards, and is currently on pace to break every single major "
            "receiving record in a season. Seattle still has a chance to "
            "make it to the playoffs with their elite defense, but they "
            "need to play lights out with how good the rest of the "
            "conference is.",

            "So there it is folks, another week, another dollar. Or "
            "whatever it is. Tune in next week when I write 3500 words "
            "about how the Commanders went across the country and dominated "
            "the Rams and won by 50 points. Calling my shot!",
        ],
    ),
    dict(
        slug="on-the-hill-out-of-the-blue-into-the-black",
        kind="On the Hill",
        title="On the Hill",
        sub="Out of the Blue, Into the Black",
        author="Henry Houghton",
        date="Week 8",
        body=[
            {"img": [("arch-manning-ole-miss.jpg", "Arch Manning throws on the run as an Ole Miss defender closes in at Darrell K Royal Stadium", "42% 38%")]},

            "8 games down, 4 to go. College football has once again blessed "
            "us with another action-packed, unpredictable, and drama-filled "
            "weekend of action. We saw three top-10 ranked teams fall this "
            "weekend (#2 BYU, #7 Ole Miss, #8 Texas Tech) which further "
            "blurs what our CFB Playoff picture will look like this "
            "postseason. While upsets are one of the most important aspects "
            "in all of college football, could the increase in upsets be a "
            "result of a more level playing field due to NIL and the "
            "transfer portal? With only 3 programs still undefeated (#1 "
            "Miami, #9 UCLA, #10 Utah), this marks the first time since "
            "1977 that three or fewer teams remain undefeated through 8 "
            "weeks. If the last few weeks of games have proved anything, "
            "college football powerhouses are as volatile as ever. To quote "
            "one of my favorite Neil Young tunes, we are headed out of the "
            "blue and into the black.",

            "In the midst of all the uncertainty this season, it seems "
            "there may only be one Power-4 conference that we can "
            "confidently predict who the conference champion will "
            "be&hellip; the ACC. Miami has been absolutely dominant so far "
            "this season and there doesn&rsquo;t look to be a single team "
            "in the ACC who can hang with the Hurricanes. To be fair, Miami "
            "hasn&rsquo;t really played anyone that would lead me to "
            "believe they are the BEST team in football, but they will get "
            "their first real test of the season next weekend, taking on #5 "
            "Notre Dame in South Bend. As crazy as this sounds, I "
            "don&rsquo;t think a win or loss really matters for the Canes "
            "next week. With such a weak remaining schedule and a potential "
            "cakewalk to an ACC championship appearance, Miami could lose "
            "to ND and still be in a great position for a playoff berth.",

            "The CFB Playoff committee once again changed their selection "
            "criteria this offseason to all Power-4 conference champions "
            "(SEC, Big Ten, Big 12, and ACC) receiving automatic bids to "
            "the playoff. And speaking of the Irish, the new selection "
            "format will offer a special exemption for one of the two "
            "independent teams left in the FBS (Notre Dame and UConn), "
            "guaranteeing a spot in the playoff if either team finishes in "
            "the top-12. Everyone and their mother wants the Irish to join "
            "a conference already. They constantly sit at the top of the "
            "polls, play cupcake opponents, and lose postseason games. Yes, "
            "I understand the Irish played a solid postseason in the "
            "2024-25 season and made it to the national "
            "championship&hellip; but this is the only time in my lifetime "
            "that Notre Dame has shown up to play under the big lights. In "
            "2020, they faced Alabama in the first round of the CFB Playoff "
            "only to lose 31-14. In 2018, they played Clemson in the first "
            "round of the CFB Playoff and got slaughtered 30-3. Saving the "
            "best for last, in 2012, Manti Te&rsquo;o and the Irish faced "
            "Alabama in the national championship, losing 42-14. So to "
            "summarize, in the past 15 seasons, Notre Dame has made the "
            "playoff 4 times and got blown out in 3 of those games. Why do "
            "poll voters continue to take these guys seriously? The Irish "
            "haven&rsquo;t won a championship since Lou Holtz was coaching. "
            "Rudy was released 33 years ago. I can appreciate the "
            "historical importance of the program and would like to see "
            "them back in contention&hellip; but just join a damn "
            "conference and earn your spot like everyone else!!!",

            "## Game of the Week",

            "(#19) Texas 34 &ndash; (#7) Ole Miss 27",

            "In what felt like a classic SEC matchup, the Texas Longhorns "
            "hosted the Ole Miss Rebels in a crucial in-conference battle "
            "on Saturday in Austin. Two highly coveted quarterbacks, two "
            "teams loaded with Sunday talent, and two squads with "
            "everything to lose. In what has become the trademarked phrase "
            "of the SEC and the easiest rage bait for any Big Ten fan: "
            "&ldquo;It just means more&rdquo; felt like the perfect "
            "sentiment for Saturday&rsquo;s contest. The lights were "
            "bright, the fans screamed passionately, and just about "
            "everything in this game reeked of huge implications. The "
            "Longhorns have fallen well short of expectations this season, "
            "but Saturday could&rsquo;ve marked a pivotal turning point in "
            "their postseason pursuit.",

            "It was truly a tale of two halves at Darrell K Royal Stadium "
            "this weekend. Normally, that would entail one team coming back "
            "from a first-half deficit to win, but in this case, Ole "
            "Miss&rsquo; second half efforts came up just short. Texas QB "
            "Arch Manning clearly read and took offense to my article a "
            "couple weeks ago, where I called him &ldquo;concerningly "
            "average&rdquo;. Manning was surgical in the first half "
            "highlighted by a 50-yard bomb TD pass to Ryan Wingo and a "
            "rushing TD of his own, leading Texas to a 24-3 lead going into "
            "the break. It felt like Ole Miss never even got off the bus. "
            "Star QB Trinidad Chambliss has led an electrifying offense so "
            "far this season for the Rebels and has been in conversations "
            "as one of the best quarterbacks in the country. Unfortunately, "
            "Chambliss and the Rebs looked like a high school JV team in "
            "the first half. Maybe that&rsquo;s just a testament to the "
            "strength of Texas&rsquo; defense, but this game felt like it "
            "was over even with 30 minutes of football left to play.",

            "I&rsquo;m not sure what Pete Golding told his squad at "
            "halftime, but damn did they respond! We weren&rsquo;t even 2 "
            "minutes into the second half when the Rebels&rsquo; defense "
            "set the tone for the half with a huge strip sack on Manning "
            "which led to a fumble-recovery TD for Ole Miss. Finally, we "
            "had a game. Chambliss and the Rebel offense picked up on the "
            "vibe and completely changed their tune the rest of the game. "
            "Two quick touchdowns for Ole Miss followed and with 14 minutes "
            "left in the 4th quarter, we were tied at 24-24! Texas had lost "
            "all of their steam and completely passed the torch to Ole "
            "Miss. There was no way the Longhorns were going to choke away "
            "another lead, right? Texas just lost to Florida two weeks ago "
            "after starting off the game with a 17-3 lead. Surely, a team "
            "as good as Texas couldn&rsquo;t choke two in-conference games "
            "in a 3-week span&hellip;",

            "While Arch looked like a completely different player in the "
            "first half, his struggles became evident once again in the "
            "second half. Manning threw an absolutely horrible interception "
            "into triple-coverage with the game tied at 24. This throw was "
            "clip #1 in the &lsquo;Quarterbacks for Dummies: What Not To "
            "Do&rsquo; training guide. Compared to his deep balls earlier "
            "in the game, I think Arch may have been a little concussed "
            "after taking a huge hit in the second half from an Ole Miss "
            "defender. It was that bad. Thankfully, the Texas defense had "
            "Manning&rsquo;s back and finally held the Rebels to a punt "
            "after the interception. The Longhorns got the ball back with "
            "about 10 minutes remaining and the entire field to gain. Texas "
            "HC Steve Sarkisian finally remembered that his team can run "
            "the ball and RB Raleek Brown wasted no time when his number "
            "was called. Faced with a 2nd-and-9 at the Texas 21-yard line, "
            "Brown was given the handoff and exploded for a 47-yard run, "
            "putting Texas in Rebel territory. Two more running plays "
            "followed and backup RB Michael Terry busted out 31 more yards "
            "to put Texas 1st-and-Goal at the Ole Miss 1-yard line. The "
            "Longhorns capped off their impressive drive with an incredible "
            "play call, showing visions of Arch&rsquo;s HOF uncle, Peyton. "
            "Bunched up under center in an I-formation, Arch dropped back "
            "to hand the ball off to Brown where the entire stadium "
            "expected a collision at the goal line. Instead, Arch had faked "
            "the hand-off on a play action QB keeper and trotted towards "
            "the end zone without a Rebel defender in sight.",

            "Some late-game theatrics ensued but Ole Miss ended up coming "
            "just short of a historic comeback. Texas would hold on to win "
            "a thriller in Austin, 34-27. Both teams now have 2 losses, "
            "making it do-or-die for the rest of the SEC gauntlet. To make "
            "matters even worse for both squads, each team has an "
            "absolutely brutal schedule to finish out the season. I would "
            "be shocked if either team can find a way to finish 10-2. Texas "
            "will finish off their season with matchups against Mississippi "
            "State, #23 Mizzou, #15 LSU, Arkansas, and Texas A&amp;M. Ole "
            "Miss&rsquo; path isn&rsquo;t any easier as they will face "
            "Auburn, #3 Georgia, Oklahoma, and Mississippi State.",

            "## Games to Watch: Week 9",

            ["(#17) Florida @ (#3) Georgia",
             "(#2) Ohio State @ USC",
             "(#22) Arizona @ (#13) Texas Tech",
             "(#5) Notre Dame @ Navy",
             "(#1) Miami @ North Carolina",
             "Auburn @ (#12) Ole Miss"],
        ],
    ),
    dict(
        slug="purgatory-in-the-palouse",
        kind="Column",
        title="Purgatory in the Palouse",
        sub="How did Washington State get here, and how does it get out?",
        author="Noah Labao",
        date="Week 8",
        body=[
            {"img": [("wsu-sideline.jpg", "A Washington State head coach works the sideline with his play sheet", "50% 30%")]},

            "Washington State has never been a blue blood, and it has never "
            "needed to be. For most of the last three decades, the Cougars "
            "were a team that could win the conference. They won Pac-10 "
            "titles in 1997 and 2002, and the 1997 team went all the way to "
            "Pasadena to face No. 1 Michigan in the Rose Bowl. In 2018 they "
            "were a hair away from clinching the Pac-12 North. They were "
            "also the team nobody wanted on the schedule. Visitors flew "
            "into a regional airport, drove past miles of wheat and walked "
            "into a 35,000-seat stadium where the wind and the cold did "
            "half the work. A good team could show up in Pullman expecting "
            "a win and leave with its season in pieces. For a generation, "
            "Washington State was the trap game everyone else circled in "
            "red. Now, at 1-7 and winless in a rebuilt Pac-12, fresh off a "
            "home loss to Boise State, the Cougars are the ones getting "
            "circled as an easy win. How did we get here?",

            "The short version starts with Mike Leach. His Air Raid turned "
            "Pullman into appointment television, and it peaked in 2018, "
            "when Gardner Minshew threw for a Pac-12-record 4,779 yards and "
            "the Cougars went a school-record 11-2 and finished tenth in "
            "the country. Leach left for Mississippi State after the 2019 "
            "season, and the program hasn&rsquo;t found steady footing "
            "since. Nick Rolovich got a pandemic-shortened season and seven "
            "more games before he was fired in October 2021 for refusing "
            "the state&rsquo;s vaccine mandate. Jake Dickert steadied "
            "things at 7-6, 5-7 and 8-4 while realignment emptied the "
            "Pac-12 until only Washington State and Oregon State were left.",

            "December 2024: Quarterback John Mateer, coming off a breakout "
            "year that powered an 8-1 start, left for Oklahoma, and days "
            "later Dickert left for Wake Forest before the bowl game. Jimmy "
            "Rogers, fresh off an unbeaten FCS title at South Dakota State, "
            "rebuilt the roster on the fly, went 6-6 and left for Iowa "
            "State a year later. Now it&rsquo;s Kirby Moore, a first-time "
            "head coach who has beaten only FCS Duquesne through eight "
            "games. That&rsquo;s four full-time coaches since 2019, and "
            "every exit took players and momentum out the door with it. The "
            "losing is a symptom. The pattern is the problem. So what does "
            "it take to break it?",

            "None of this is a death sentence. Washington State still has "
            "things most programs in its spot would envy: a fan base that "
            "keeps making the drive, a brand that still shows up on "
            "national broadcasts, a conference it can realistically win, "
            "and a head coach who actually wants to be in Pullman. What it "
            "doesn&rsquo;t have is a structure that lets any of that last. "
            "Fixing that starts with money, because in this era everything "
            "does.",

            "Schools can now pay players directly and the biggest "
            "departments are spending as fast as the rules allow. "
            "Washington State isn&rsquo;t going to win a bidding war with "
            "Oklahoma for a five-star recruit, and we shouldn&rsquo;t try. "
            "Its edge has always been finding the overlooked 2 or 3 Star "
            "and turning him into a pro prospect. The problem is that the "
            "portal now lets richer programs collect those players as soon "
            "as they break out, which is exactly what happened when Mateer "
            "left amid reports of a seven-figure offer. The smartest use of "
            "every NIL and revenue-sharing dollar in Pullman is retention: "
            "paying to keep the quarterback, the left tackle and the "
            "breakout receiver the staff already developed, so a good "
            "season becomes the start of something instead of the end of "
            "it.",

            "That money has to come from somewhere, and Washington State "
            "has more of it in its alumni base than its football budget "
            "suggests. Jamie Kern Lima graduated summa cum laude from WSU "
            "and later sold IT Cosmetics to L&rsquo;Or&eacute;al for $1.2 "
            "billion. Edmund Schweitzer, the WSU-trained engineer behind "
            "Pullman-based Schweitzer Engineering Laboratories, has already "
            "given tens of millions to the university with his wife and his "
            "company. Kurt Beecher Dammeier, the founder of Beecher&rsquo;s "
            "Handmade Cheese, traces his love of food to discovering Cougar "
            "Gold in Pullman. Sean Tresvant earned two degrees at WSU "
            "before running marketing for the Jordan Brand and becoming CEO "
            "of Taco Bell. Paul Allen was a WSU Regents Distinguished "
            "Alumnus whose name is on the School for Global Animal Health, "
            "though reaching that estate for athletics is a long shot. "
            "Almost none of that goodwill has ever been pointed at "
            "football. The athletic department needs to go after it on "
            "purpose, with a real collective, a seat at the table for the "
            "people writing checks, and a clear plan for what their money "
            "buys. Pitched as an investment in the school&rsquo;s identity "
            "rather than a bailout, it&rsquo;s a far easier sell.",

            "Then there&rsquo;s the sideline. If Moore keeps underwhelming, "
            "there are two roads. The first is to move on quickly and chase "
            "a splash hire to wake up a tired fan base. But the pool of "
            "coaches with real buzz who would choose a smaller-money league "
            "is thin, and the last three hires proved that anyone good "
            "enough to win in Pullman is good enough to be hired away from "
            "it. A quick trigger would also make it five head coaches in "
            "eight seasons. The second road is patience, and it&rsquo;s "
            "probably the smarter one. Moore took over a roster rebuilt on "
            "the fly, in a brand-new conference, in his first year running "
            "a program. A real third season, judged on clear benchmarks "
            "like bowl eligibility, a competitive Pac-12 record and a "
            "portal class he manages to keep, would give the school a fair "
            "answer instead of a panicked one. Whoever the coach is, the "
            "contract matters as much as the hire. Buyouts that make "
            "leaving expensive and an assistant salary pool that keeps good "
            "coordinators in town are how a stepping stone becomes a "
            "destination.",

            "The plan on the field should play to what made Washington "
            "State dangerous in the first place. Moore built his reputation "
            "calling plays at Fresno State and Missouri, and an aggressive, "
            "recognizable offense gives a quarterback a reason to pick "
            "eastern Washington over a bigger name. The recruiting map "
            "should start at home. Moore grew up in Prosser, about two and "
            "a half hours from campus, and he can sell Washington, Idaho "
            "and Oregon kids on staying close to home and being the face of "
            "a comeback, a pitch no out-of-region power can match. In the "
            "portal, the target isn&rsquo;t the most expensive player "
            "available. It&rsquo;s the overlooked one who wants a starting "
            "job and a place to prove people wrong, the same profile "
            "Minshew fit in 2018.",

            "Finally, Washington State has to win the league it actually "
            "plays in. The rebuilt Pac-12, with Boise State, Fresno State, "
            "San Diego State and Colorado State, isn&rsquo;t the conference "
            "of the Rose Bowl era, but a title in it is the clearest path "
            "back to national relevance and to a seat at the table when "
            "realignment comes around again. That run starts at home. "
            "Martin Stadium was once the place good teams dreaded visiting, "
            "and making Saturdays in Pullman feel that way again, packed, "
            "loud and miserable for the other side, is where every rebuild "
            "begins.",

            "Purgatory, after all, isn&rsquo;t the end of the story. "
            "It&rsquo;s the waiting room. The fans still make the drive and "
            "&lsquo;Ole Crimson still shows up on ESPN set after set; so if "
            "you build it, we&rsquo;ll come. What Washington State "
            "hasn&rsquo;t had since Leach left is the one thing that cost "
            "nothing back then and costs almost everything now: time.",
        ],
    ),
    dict(
        slug="rookie-radar-kc-concepcion",
        kind="Rookie Radar",
        title="KC Concepcion, WR, Cleveland Browns",
        author="Noah Labao",
        date="Week 7",
        team="browns",
        body=[
            {"img": [("concepcion-titans.jpg", "KC Concepcion turns upfield after a catch against the Titans", "45% 35%")]},

            {"quote": "&ldquo;Did I stutter?&rdquo;",
             "cite": "KC Concepcion"},

            "Denzel Boston had been getting the highlight clips. In "
            "Nashville, Concepcion got the targets, racking up a total of "
            "ten, and Tennessee spent the afternoon regretting each one. A "
            "career-best 129 yards, his first triple-digit game in the NFL. "
            "Three carries for 23 more, the longest an 18-yard burst in the "
            "fourth quarter that set up a Browns touchdown. Cleveland won "
            "27-24 on a walk-off, stayed alone atop the AFC North at 5-2, "
            "and the rookie came away with a Pepsi Rookie of the Week "
            "nomination and a place among PFF&rsquo;s 15 highest-graded "
            "first-year players. The Browns keep on rolling, as another "
            "wideout on that Dawg Pound offense finally emerges to help "
            "lighten the load for Deshaun.",

            "## College Bio: NC State (2023 to 2024), Texas A&amp;M (2025)",

            "Unsurprisingly, NC State found out quickly not to blink around "
            "KC. Concepcion&rsquo;s true freshman season in 2023 rewrote "
            "the Wolfpack&rsquo;s freshman record book: 71 receptions, 839 "
            "yards, 10 touchdowns, plus 320 yards on the ground for good "
            "measure. The ACC named him Rookie of the Year and Offensive "
            "Rookie of the Year, and the FWAA put him on its Freshman "
            "All-America team. Year two was leaner (53 catches, 460 yards, "
            "six scores), so he packed for College Station. Texas A&amp;M "
            "got the best version of him. In 2025 he caught 61 balls for "
            "919 yards, topped the SEC with nine receiving touchdowns, "
            "brought two punts back for scores on 456 return yards, and "
            "finished fourth in the league with 1,450 all-purpose yards. "
            "Three seasons, 185 catches, 2,218 yards, 25 receiving "
            "touchdowns.",

            "## High School Recruiting Profile: Julius L. Chambers HS "
            "(Charlotte, NC)",

            "The story starts in Rochester, New York, and picks up speed in "
            "Charlotte, where his family moved when he was three. At "
            "Chambers he collected two state rings, the 2019 and 2020 North "
            "Carolina 4AA titles, and as a junior posted 36 catches, 458 "
            "yards, eight receiving scores, and three punt-return "
            "touchdowns. Scouting on Concepcion was drastic and oftentimes "
            "inconsistent between mainstream ranking organizations. Rivals "
            "saw a four-star and the No. 8 player in the state. Other "
            "services had him as a three-star buried past No. 500 "
            "nationally. NC State took the chance, and one season later the "
            "debate was over.",

            "Size isn&rsquo;t the selling point at 6-foot, 190 pounds. The "
            "first two steps are. College scouts kept coming back to his "
            "release off the line as one of the quickest in the class.",

            "## Scheme Fit: Why He Works in Cleveland",

            "As of right now, the Browns are blessed to have a WR room that "
            "schematically shouldn&rsquo;t be there &ndash; a productive "
            "multi-role wide receiver corps. Boston takes the top off, "
            "while Concepcion lives underneath, where a crossing route can "
            "turn into a footrace. Tennessee saw both halves of the plan on "
            "Sunday, as Cleveland called concept after concept over the "
            "middle and let his acceleration handle the rest. The handoffs "
            "matter too. His college coaches used him as a runner and "
            "returner, the Browns have started doing the same, and that "
            "gives a run-heavy offense one more way to get the ball to its "
            "best athletes. Through seven games he has 30 catches for 315 "
            "yards, in a role that keeps getting bigger.",

            "## Similarity Comp: Percy Harvin",

            "In 2009, Minnesota took Percy Harvin 22nd overall; seventeen "
            "years later, Cleveland grabbed Concepcion two picks later. The "
            "overlap doesn&rsquo;t stop at the draft board, as Harvin came "
            "out at 5-foot-11 and roughly 185 pounds, a 4.41 burner who did "
            "his damage as a receiver, a ball carrier, and a return man, "
            "and he parlayed that resume into Offensive Rookie of the Year. "
            "Concepcion leans more receiver than runner (Harvin carried it "
            "nearly 200 times at Florida), yet the job description reads "
            "the same. Get him the ball in space. Hand it to him once or "
            "twice. Make the first defender guess. Cleveland&rsquo;s Week 7 "
            "game plan looked like it was drawn from Harvin&rsquo;s old "
            "Vikings tape.",

            "## On The Radar",

            "A pair of rookies who also made noise in Week 7:",

            ["Spencer Fano, OT, Cleveland Browns &mdash; Week 7: the "
            "week&rsquo;s best PFF run-blocking grade in the league at "
            "92.4, opening the lanes for Cleveland&rsquo;s surge on the "
            "ground.",
             "Caleb Douglas, WR, Miami Dolphins &mdash; Week 7: two catches, "
            "two touchdowns. Our Week 1 watchlist pick doesn&rsquo;t need "
            "many touches."],
        ],
    ),
    dict(
        slug="bake-or-shake-week-7",
        kind="Bake or Shake",
        title="Bake or Shake",
        sub="Mayfield 7:1",
        author="Nate Kjormoe",
        date="Week 7",
        team="buccaneers",
        body=[
            {"img": [("nate-mayfield-jersey.jpg", "Nate Kjormoe in a creamsicle Mayfield number 6 jersey, shot from behind", "50% 30%")]},

            {"quote": "&ldquo;And on the 7th week, he rose again.&rdquo;",
             "cite": "Mayfield 7:1"},

            "I sat down last Sunday to watch good ol&rsquo; Baker Mayfield "
            "make his return to the gridiron after his three-week absence. "
            "As I attempted to find my journalistic nature, I grabbed a "
            "notebook and planned to take some extensive, detailed notes on "
            "the game. Recording every dropback, pass, completion, "
            "incompletion, etc., that Baker made that afternoon.",

            "Then I remembered&hellip;",

            "This is BAKE or SHAKE!",

            "We don&rsquo;t take notes here, we don&rsquo;t deeply pore "
            "over the stats, and we certainly do not do simple math while "
            "watching Baker Mayfield play fucking football!",

            "Hell, we don&rsquo;t even make rational decisions when "
            "watching Baker play football.",

            "So here we are again, zero notes and pure belief in the return "
            "of Baker Mayfield and hope for this Tampa Bay team. Now, as we "
            "dive into Baker&rsquo;s Week 7 performance, let&rsquo;s do a "
            "quick review of the numbers.",

            "Baker threw for a respectable 64 passing yards&hellip; ah "
            "shit, another SHAKE?",

            "Not on my watch.",

            "While 64 yards might not jump off the page, there is more to "
            "this story than meets the eye. The story on October 25th, "
            "2026, was of a team that finally learned to play as a unit. "
            "The Buccaneers&rsquo; offensive line had one of its strongest "
            "performances of the season in Week 7. Their line dominated the "
            "Panthers&rsquo; defensive front from start to finish, helping "
            "Tampa rush for 258 yards, including 171 yards before contact, "
            "and 3 rushing touchdowns!",

            "IF IT&rsquo;S NOT BROKE, DON&rsquo;T FUCKING FIX IT!",

            "With Tampa&rsquo;s O-line dominating in the trenches of "
            "Verdun, and their lead back Bucky Irving rushing for 106 yards "
            "on 24 carries, why the hell does Baker need to throw the damn "
            "ball?",

            "For Baker, it&rsquo;s hard to succeed when the goalposts are "
            "always moving. Oh, how easily people forget what Baker has "
            "accomplished throughout his career. And this week, he returned "
            "in just three weeks from a severe thumb injury and did what he "
            "needed to do.",

            "And what did he do? Glad you asked!",

            "Baker Mayfield threw his 64 complimentary passing yards with a "
            "109.7 passer rating! That outperformed Brock Purdy! You know, "
            "the guy some people apparently think is the second coming of "
            "Joe Montana!",

            "Baker also threw for a touchdown, maneuvered when needed, "
            "didn&rsquo;t take a single sack, and had 0 turnovers "
            "(interceptions&hellip; or fumbles! I knew you would ask).",

            "Baker did not need to throw for 300 yards and 3 touchdowns in "
            "this game. His team had their leaders back, knew to trust in "
            "his return, and played three phases of amazing football. Hell, "
            "the defense got in on the fun with five sacks, two "
            "interceptions, and a defensive touchdown of their own!",

            "Incredible how one man can turn around the energy of a team.",

            "Coulda swore there was a reason they paid him 165 million "
            "dollars?",

            "OH RIGHT!",

            "Because he&rsquo;s the heart of the fucking team, and when "
            "he&rsquo;s on the field, the boys in red and orange know they "
            "can run through a wall, because they know Baker would!",

            "And that, my friends, is exactly what the Buccaneers did. They "
            "ran through a wall, and another, and another after that, until "
            "the clock hit 0:00 and they had crumbled the Carolina Panthers "
            "to rubble. Defeating them 43-13.",

            "That&rsquo;s a 30-point victory on Baker&rsquo;s return.",

            "A quiet night for Baker, maybe, but there were fireworks my "
            "friends.",

            "With just 12 seconds remaining in the first half, Baker, "
            "rather than taking the easy way out and throwing quickly from "
            "the pocket, scrambled to his right. With the eye of the tiger, "
            "he located Tez Johnson in the end zone for a 14-yard dagger "
            "with only 4 seconds left. Smothering the Panthers&rsquo; hopes "
            "and dreams and converting them to the truth of Baker Mayfield.",

            "Last week I called upon Tampa&rsquo;s team to show up for "
            "Baker, and for the first time this season, they did.",

            "But what was most important is that Mr. Mayfield himself came "
            "back! He toughed out the pain, pushed aside the drama, and did "
            "what he was born to do: play football. His team came to play "
            "for him, especially his O-line, who buried that personal "
            "vendetta of theirs I mentioned last week and finally blocked "
            "for their leader.",

            "Did I not say:",

            {"quote": "&ldquo;If Tampa Bay can figure out how to protect its "
            "quarterback for more than three seconds&hellip; there&rsquo;s "
            "no reason this season can&rsquo;t turn around.&rdquo;",
             "cite": "Bake or Shake, Weeks 1&ndash;3"},

            "And they certainly fucking did on Sunday afternoon.",

            "Moving forward, I expect nothing but the best from Baker. With "
            "a team that&rsquo;s finally backing him up and his thumb "
            "healing, the sky isn&rsquo;t even the limit for this "
            "cast-down, unsung hero.",

            "As the great Commissioner Gordon once said&hellip; "
            "kinda&hellip;",

            {"quote": "&ldquo;Baker isn&rsquo;t the hero Tampa Bay deserves, but "
            "he&rsquo;s the one it needs right now.&rdquo;",
             "cite": "Commissioner Gordon"},

            "I stand behind Baker Mayfield moving into Week 8 against the "
            "Falcons. And he is once again going to prove the doubters "
            "wrong and deliver us our second BAKE of the season!",

            "Oh, did I not already mention? As if you couldn&rsquo;t tell.",

            "Week 7 Verdict: THAT&rsquo;S A MF BAKEEE!",

            "<em>Ya boi, Nathanael Alan Kjormoe</em>",

            "<em>Ed. Note: Moving forward, Baker Mayfield will remain my "
            "starting fantasy QB. I&rsquo;m 5&ndash;2, and rain or shine, "
            "Baker will start. Week 7: 6.66 points. Calling a BOOM in Week "
            "8 now.</em>",
        ],
    ),
    dict(
        slug="week-7-rundown",
        kind="State of the Football",
        title="State of the Football",
        sub="Week 7",
        author="Adam Long",
        date="Week 7",
        body=[
            {"img": [("vikings-takeaway.jpg", "Minnesota defenders celebrate a takeaway against the Colts", "50% 34%")]},

            "The time is 10:33PM, the date is October 25th, 2026. We have "
            "made it to the good old days, my friends. We are now fully "
            "entrenched, elbow-deep into the real meat of the NFL season, "
            "and I for one could not be happier. Most teams in the league "
            "now squarely fit into one of three boxes. We have the real "
            "contenders, the teams that I and most others predict will be "
            "able to make strong runs into January. We have the Who Knows? "
            "clubs, the teams who could either make it into the dance via a "
            "wild card spot or finish the season losing ten straight. "
            "Finally, we have the cannon fodder, the teams who purely exist "
            "so the contenders can make their resumes look just a touch "
            "better come playoff time.",

            "I am in a delightful mood this evening as I sit down to pen "
            "this particular recap, as this week just so happened to be one "
            "of my favorites of the year. It was the Commanders&rsquo; Bye "
            "Week, of course! I was very glad to not have to subject myself "
            "to the self-flagellation that comes with the title of Diehard "
            "Commanders Fan, if only for one Sunday. So without further "
            "ado, let&rsquo;s talk ball.",

            "A real clash of the titans in Chicago kicked off the week, "
            "with the Bears emerging victorious over the visiting Patriots. "
            "If you&rsquo;d like to take a gander at my full take on "
            "Thursday&rsquo;s action, go <a "
            "href='/posts/tnf-recap-patriots-bears'>here</a>. Sunday "
            "started bright and early in the beautiful city of Paris, "
            "France, where QB Aaron Rodgers led his Steelers to victory "
            "over the freefalling New Orleans Saints. This was the first "
            "NFL game ever to be played in France, and the timing could not "
            "possibly have been any better. Paris is just beautiful this "
            "time of year. Church facades burning in the sunrise, bird "
            "songs accompanied by the wailing of sirens and gunshots. "
            "Lovely stuff. The Steelers finally got a strong showing from "
            "their expensive defense, holding Shough and the Saints to a "
            "measly ten points. Rodgers and RB Jaylen Warren did just "
            "enough to secure the W and improve to a surprising 5-2 mark on "
            "the year.",

            "The 49ers went down to Georgia, not for a fiddling contest, "
            "but to play the Dirty Birds in Atlanta. Two teams on "
            "completely different trajectories in this one coming into "
            "Sunday. The Falcons were coming off a tough loss to the Bears "
            "in which they were outmatched in every phase, and held a 2-4 "
            "record. The Niners were coming off a close win against the "
            "Commanders, but had won six straight and held one of the last "
            "remaining undefeated records. Pretty easy one to pick, right? "
            "Wrong. San Francisco was unable to get anything going against "
            "the Falcons, who were propelled to victory by way of their "
            "stout defense and a strong showing from QB Michael Penix Jr. "
            "and WR Drake London. The substation has claimed numerous big "
            "names in San Francisco so far this season, and the injuries "
            "finally proved too much for the 49ers to overcome.",

            "In Cincinnati, the battle of Skyline Chili vs. Chesapeake Bay "
            "Crabcakes went down, a proxy war in the age-old clash between "
            "Bengal and Raven. Baltimore QB Lamar Jackson did not play yet "
            "again, and Cincinnati rolled to a three score victory due to "
            "the strength of their defense and a return to form for QB Joe "
            "Burrow and their offense. They scored all five of their "
            "touchdowns in the second half, a blazing hot finish for one of "
            "the most balanced teams in the league. Baltimore did not have "
            "any answers for Cincinnati&rsquo;s passing attack, and QB "
            "Snoop Huntley was unable to move the ball effectively in the "
            "red area against a Bengal defense that has been better than "
            "expected this year. Huntley did set a new career high mark for "
            "passing yards, but it was too little, too late.",

            "Down to the Carolinas we go, where the upstart Panthers hosted "
            "the cellar-dwelling Tampa Bay Buccaneers. Carolina QB Bryce "
            "Young has been one of the best signal callers in the league so "
            "far this season, but he was absolutely suffocated by the "
            "Bucs&rsquo; defense, and the Panthers were decimated utterly "
            "and completely at home. A 30-point loss at home to a division "
            "rival with one win is not a good look. Tampa Bay did return QB "
            "Baker Mayfield in this contest, who had missed the last few "
            "games with a thumb injury, but it was the ferocity of this "
            "defense and the Buccaneer running game that left Charlotte "
            "burning. RB Bucky Irving continues to excel, he has 300+ "
            "rushing yards and three scores in his last three games. This "
            "Tampa Bay team could still be sneaky down the stretch in a "
            "very confounding division.",

            "The New York Football Giants traveled south to Houston, where "
            "RB Cam Skattebo figured out how to hold onto the football with "
            "both hands in overtime. The red-hot Texans could not handle "
            "the Giants&rsquo; rushing attack, and the three-headed monster "
            "of Skattebo, Tracy, and Singletary propelled NYG to an upset "
            "victory. New York actually looks relatively competent under "
            "the guidance of QB JJ McCarthy. Eighteen kind of looks elite? "
            "So don&rsquo;t take my word for anything, I guess. This Giants "
            "front seven is honestly probably good enough to win a Super "
            "Bowl, and the rest of the team is rounding out nicely as well "
            "as the season goes on. This is what I was afraid of when "
            "Harbaugh came to town. Super Bowl? No, probably not. NFC East "
            "winner? Sigh.. probably.",

            "In the Twin Cities, the Colts and Vikings squared off in one "
            "of the most boring games I have ever had the displeasure of "
            "watching. The Vikings offense still sucks, and RB Aaron Jones "
            "aggravated a knee injury that will sideline him for at least "
            "the next few weeks. Luckily for Minnesota, this is one of the "
            "most insane defenses I have ever seen, and can absolutely "
            "bring the Vikings their first ever Lombardi Trophy if the "
            "offense is even league-average. I know you can&rsquo;t give "
            "out MVP awards to coaches, but defensive coordinator Brian "
            "Flores would get my vote in a world where they gave me one. "
            "For Indianapolis, take solace in the sacking of GM Chris "
            "Ballard, because right now that&rsquo;s pretty much all "
            "you&rsquo;ve got. Minnesota is now the sole threat to the 1972 "
            "Miami Dolphins with the only undefeated record left in the "
            "league at 6-0, and the Colts are in hell.",

            "Take a look at my recap of my Game of the Week <a "
            "href='/posts/week-7-dolphins-jets'>here</a>. Yep. I know. "
            "Dolphins/Jets was the best one this week? Yes. It was awesome. "
            "Shut up.",

            "On to the witching hour! Or I guess just the late slate. Can "
            "Scott Hanson come up with a cooler name for the late window "
            "games? Seems like there&rsquo;s a lot of meat left on that "
            "bone for him. Browns vs. Titans was honestly pretty exciting, "
            "and Cam Ward actually threw for more than 75 yards! 181 today. "
            "The kid is heating up! He has only thrown for 200+ passing "
            "yards once this season in seven games. Yikes. The Browns got a "
            "victory on a field goal as time expired, propelled by a "
            "breakout game from rookie WR KC Concepcion. Cleveland "
            "possesses an embarrassment of riches in young talent on both "
            "sides of the football, as Concepcion and fellow rookie WR "
            "Denzel Boston both look incredible in year one. The Browns are "
            "now 5-2, and it&rsquo;s no longer a fluke. Their defense is "
            "genuinely elite, led by a very strong core of guys on rookie "
            "deals. If QB Deshaun Watson can just not suck complete ass, "
            "this team can be a perennial contender. Big ask, I know.",

            "Denver vs. Arizona was surprising to me for a number of "
            "reasons, chief among them being Bronco QB Bo Nix learned how "
            "to play football again. A 62-yard TD sprint from Nix "
            "highlighted his big day, a day where Denver scored 30 points "
            "and Sean Payton finally got the offense rocking again. I was "
            "less surprised by the final score, as Arizona is certifiably "
            "Not Good and I think Denver is certifiably Good. Not much to "
            "say on the Cardinal side, outside of the fact that I think "
            "it&rsquo;s cool when a tight end leads the league in "
            "receptions, so shout out to Arizona TE Trey McBride. And shout "
            "out to all the tight ends out there, Happy National Tight Ends "
            "Day!",

            "A very interesting game in Detroit, where the Packers lost to "
            "the Lions on a last second field goal. I&rsquo;m not going to "
            "say a peep about the officiating in this one. Not one single "
            "word. The fact that NFL referees feel like they need to prove "
            "themselves to the nth degree this year after labor disputes in "
            "the offseason is not only destroying the public&rsquo;s faith "
            "in the integrity of the game, but also making a lot of "
            "professional football borderline unwatchable. I&rsquo;m all "
            "for labor disputes, but holy shit, the zebras need to relax. "
            "The amount of costly penalties is hurting the product. "
            "It&rsquo;s something every fan knows, and this year is the "
            "worst it&rsquo;s ever been. Add in the broad legalization and "
            "commercialization of sports gambling taking center stage on "
            "every single commercial break, and it is getting genuinely "
            "difficult to refute theories that Vegas is actually calling. "
            "Roger Goodell, fix these officials. THEY ARE RUINING THE GAME. "
            "Anyway, Green Bay got robbed due to two of the stupidest "
            "roughing calls I have ever seen and Detroit improved to 4-2.",

            "The Los Angeles Rams rolled over the Las Vegas Raiders in a "
            "game that would&rsquo;ve effectively ended the Rams&rsquo; "
            "season if they had lost. I am sad about the Raiders, it seems "
            "like a lifetime ago that they were 3-0 and vibes in the desert "
            "were high. They are now 3-4, and after getting blown out by "
            "the Rams today and the Patriots a few weeks ago, it might be "
            "time to see what you have in first overall pick QB Fernando "
            "Mendoza? Kirko Chainz is still playing well, but with the "
            "rapid regression of the defense, there&rsquo;s really not a "
            "lot of options on the table for Vegas, specifically with the "
            "Broncos and Chiefs both excelling within their division. Rams, "
            "good job I guess? You beat up on a bad team like you were "
            "supposed to. Do you think you&rsquo;re special or something? "
            "Try beating a real team, like the Cardinals.",

            "Finally, Sunday night had the Kansas City Chiefs flying to the "
            "PNW to take on the defending champs. The Chiefs entered this "
            "contest at 5-0 riding the hot hand (or foot, I guess) of RB "
            "Kenneth Walker III, the Seahawks entered on a two game losing "
            "skid due to costly turnovers from their QB Sam Darnold. In "
            "short, the Chiefs were completely outmatched in every single "
            "aspect of the game of football in this one. This Seahawks team "
            "looked identical to the team that blew everyone out in the "
            "playoffs last year. Darnold played effectively (outside of the "
            "end zone pick), JSN is JSN (JBest SPlayer in the NLeague), and "
            "this defense is the best in the league. I would give all of my "
            "money to DraftKings if it meant getting to watch Mike "
            "Macdonald&rsquo;s defense against Brian Flores&rsquo; defense "
            "in the NFC championship this year. That would be so awesome. "
            "That would probably end like 9-3 or something, and I would "
            "love every minute of it.",

            "Despite looking relatively competent offensively early in the "
            "Monday night matchup, the Philadelphia Eagles have thrown in "
            "the towel. Seems like GM Howie Roseman finally missed when he "
            "paid DT Jalen Carter and DT Jordan Davis a combined $230 "
            "million, as this whole defense is checked out. Props to Dallas "
            "for getting the primetime win, I guess. Dak looked pretty "
            "good, and Dallas was able to run the ball extremely well (200+ "
            "yards!) on a team that has no fire. I fully expect a reckoning "
            "in Philly, and soon. The Sirianni experiment worked out great "
            "for you, Eagles fans, but now is the time to turn over a new "
            "leaf.",

            "Another week of ball in the books. Thanks again for following "
            "along, we&rsquo;ll see you next week, same time, same place.",
        ],
    ),
    dict(
        slug="week-7-dolphins-jets",
        kind="Game of the Week",
        title="Miami 28, New York 25",
        author="Adam Long",
        date="Week 7",
        teams=("dolphins", "jets"),
        records=("1-5", "2-5"),
        venue="MetLife Stadium, East Rutherford, New Jersey",
        body=[
            {"img": [("dolphins-td-metlife.jpg", "Ollie Gordon II raises both arms after a touchdown at MetLife Stadium", "50% 30%")]},

            "Yes, I&rsquo;m just as surprised as you are. I didn&rsquo;t "
            "think I was going to write one of these about either of these "
            "teams all season, and now we&rsquo;ve got a good old fashioned "
            "two for one. When you think offensive explosions, surely you "
            "think about perennial Pro Bowl names like Malik Willis, Caleb "
            "Douglas, and Omar Cooper Jr. I am so happy for Dolphins fans "
            "that they no longer have to live in a world where their "
            "favorite team is winless. Although I&rsquo;m not sure "
            "they&rsquo;re so thrilled, as this is clearly a season for "
            "Miami where every win means a worse shot at the Jeremiah Smith "
            "sweepstakes. But to hell with tank talk, let&rsquo;s talk "
            "Sunday&rsquo;s victory. Fins Up!",

            "Our heroes in teal and orange got off to a fast start, as QB "
            "Malik Willis marched his team down the field and scored on a "
            "quick strike to rookie WR Caleb Douglas. Dolphins&rsquo; RB "
            "Ollie Gordon II is an angry runner, and he has filled in very "
            "nicely for De&rsquo;Von Achane in Miami&rsquo;s backfield. He "
            "had a long, powerful run that moved the chains and helped "
            "start the Fins off strong.",

            "It did not take long for the Jets to respond, though, as QB "
            "Geno Smith hit rookie WR Omar Cooper Jr. on a long ball that "
            "got New York into the red area. Smith fired a rocket to TE "
            "Mason Taylor a few plays later that had the score all knotted "
            "up at sevens. Three drives so far in this one, and three "
            "straight touchdowns to open the game, as Miami drove back down "
            "the field and scored on a 1-yard Gordon II touchdown dive to "
            "go up by a touchdown.",

            "On the ensuing Jet possession, Smith made a poor decision to "
            "throw the football to the incorrect team and thus squandered "
            "solid New York field position. Luckily for Gang Green, Miami "
            "also squandered their opportunity and had to give the ball "
            "back to Smith. After a Jet punt, the Dolphins had the ball "
            "with a few minutes left in the half and an opportunity to "
            "steal a touchdown before the stoppage in play. Malik Willis "
            "put the entire state of Florida on his back on this drive, "
            "where he converted multiple fourth downs with his legs before "
            "powering his way into the end zone to put Miami up 21-7 at the "
            "half.",

            "Two punts for both teams followed halftime, and a doink ended "
            "a Jets drive that actually had their offense moving the chains "
            "quite well. When they got the ball back, Cooper Jr. reminded "
            "everyone that he has arrived as a true WR1 in this league in "
            "his first year as a pro. Sorry Garrett Wilson, #11 is the best "
            "player in this receiver room, he has been on an absolute tear "
            "this year and shows no signs of slowing down. He had another "
            "huge play on this drive, an incredible concentration catch "
            "that set the Jets up nicely. Fast forward a few plays later, "
            "and Smith hit (Guess who!) Cooper Jr. in the flat to get the "
            "Jets back into the game with a touchdown.",

            "After another Miami punt, Smith once again had his offense "
            "rolling, slinging the ball around the yard like vintage Favre. "
            "The Jets nearly scored on an RB Braelon Allen scamper that was "
            "ruled down at the one, but a penalty pushed them back to the "
            "five, and the Jets were unable to convert after Smith took a "
            "bad sack. New York tacked on a field goal to cut the Dolphin "
            "lead to 21-17.",

            "Both offenses failed to score on their next drive, as multiple "
            "players fell victim to the architecture of MetLife Stadium. "
            "One of the main questions I would imagine architects ask "
            "themselves when building a football stadium is &ldquo;Is the "
            "sun going to get in anyone&rsquo;s eyes during the "
            "game?&rdquo; But apparently I&rsquo;m much smarter than most "
            "of these architects, as this is an issue that is much more "
            "annoying than you would initially think. Anyway, Miami got the "
            "ball back with five minutes remaining and a chance to ice the "
            "game with a touchdown and grab their first W of the season. "
            "What did Malik Willis do? He avoided a sack and threw a sick "
            "sideline pass to Douglas, who broke a tackle and sprinted down "
            "the sidelines to put the icing on the cake for the Fins. "
            "Douglas was dealing with an injury at the beginning of the "
            "year, but he looks as advertised and will certainly be a focal "
            "point for a Dolphin offense that has been largely unable to "
            "get it up so far this season.",

            "But wait! It&rsquo;s not over yet! Smith captained his offense "
            "back down the field and hit Taylor again on a 50-50 ball in "
            "the end zone that the big tight end was able to secure to keep "
            "the Jets&rsquo; hopes alive. After an extra shot at the "
            "two-point conversion, the Jets converted on a quick pass from "
            "Smith to&hellip; who else? Mason Taylor!",

            "Fins&rsquo; ball with two minutes left. Gordon was rolling "
            "through the New York run defense, but was stopped short of the "
            "first down marker on a run that would&rsquo;ve effectively "
            "ended the game. 4th and 1 now, and Miami HC Jeff Hafley had a "
            "decision to make. Punt the ball back to Geno with time to "
            "score, or trust your quarterback, who had been hooping all "
            "game, to get the win? Hafley chose the latter. Willis dove "
            "through the line on a sneak and won the game for Miami, their "
            "first green mark on the year.",

            "Congrats Dolphins, and congrats to all the NFL fans that "
            "actually tuned into this one expecting a stinker and getting "
            "handsomely rewarded with a great football game. I can&rsquo;t "
            "imagine I&rsquo;ll be revisiting these teams at any point this "
            "year, so Dolphins/Jets fans, drink it up.",
        ],
    ),
    dict(
        slug="tnf-recap-patriots-bears",
        kind="Thursday Night Recap",
        title="Caleb Williams is the Best Quarterback in the NFL Right Now",
        author="Adam Long",
        date="Week 7",
        body=[
            {"img": [("caleb-williams-snow.jpg",
                      "Caleb Williams jogs off the field in the snow giving a "
                      "thumbs up",
                      "58% 28%")]},

            "Okay, okay, I know what you&rsquo;re thinking. Adam, you all say "
            "in unison, you&rsquo;re a day late with your weekly Thursday "
            "Night Recap! Well, contrary to popular belief, I do in fact have "
            "a job. So I would like to start by apologizing for my "
            "transgressions against all you loyal 3rd &amp; Long fans out "
            "there. Luckily, we have a whole crew of talented contributors "
            "aboard this ship now, so the plan as of now is to have a new "
            "article for every day of the week! We&rsquo;re out here doing "
            "this shit for the love of the game, and the love of the game "
            "alone.",

            "Anyway, what was I talking about? Oh right, there was a football "
            "game on Thursday night! And despite what you may have heard "
            "about Thursday Night Football, this one was actually pretty "
            "entertaining. We had a real high stakes, high drama matchup on "
            "our hands in the Windy City, where 2024 first-overall pick QB "
            "Caleb Williams led his team against 2024 third-overall pick, "
            "Patriots QB Drake Maye. Both teams were red-hot coming into this "
            "primetime contest, Maye and the Patriots had ripped off three "
            "straight wins to get their record to 4-2, and the Bears were "
            "able to weather Williams&rsquo; hamstring injury to keep the "
            "ship afloat at 4-2 as well. Both teams are looking to replicate "
            "their successes from 2025, in which both second year "
            "quarterbacks took massive leaps and propelled their teams deep "
            "into January (and even February, in Maye&rsquo;s case).",

            "Now, let me go off on a bit of a tangent here. Seeing as you can "
            "read (nice work!), you probably read the title of this article. "
            "I really think that Williams is the NFL&rsquo;s best "
            "quarterback? A guy who&rsquo;s missed three and a half games "
            "this year due to injury? Adam, you ask me incredulously, have "
            "you ever heard of a guy called Allen? Jackson? Stroud? Burrow? "
            "Yes. I have heard of all of these gentlemen. Wouldn&rsquo;t "
            "really be much of an amateur sportswriter if I hadn&rsquo;t. Why "
            "do I think a guy who has won one singular playoff game is better "
            "than a guy named Mahomes who&rsquo;s won three rings? Two words. "
            "Eye test. When I watch Caleb Williams play football, I watch "
            "something that is difficult for me to describe. Call it arm "
            "talent, call it leadership, call it the It-Factor. I know there "
            "are other signal callers in the league who have these "
            "intangibles as well, but there&rsquo;s something else with the "
            "guy who wears #18 in Chicago. I&rsquo;m going to say this now, "
            "so I have it in writing, but Caleb Williams is going to win "
            "multiple Super Bowls and firmly cement himself as the greatest "
            "player in the history of the Chicago Bears. Respect to Urlacher, "
            "Butkus, Ditka (RIP), Sayers, and Sweetness, but I don&rsquo;t think the "
            "ceiling for a Bears player has ever been higher. He has every "
            "skill necessary for greatness. I&rsquo;m saying all of this, "
            "shouting from the rooftops, and you can&rsquo;t chalk it up to "
            "bias because I&rsquo;m not even a Bears fan. When I watch "
            "Williams play, I see early-2010s Aaron Rodgers.",

            "You probably also clicked on this article to get a recap of what "
            "actually happened in the game between New England and Chicago. "
            "So I guess I owe that to you, although what I really want to do "
            "is keep talking about how good Caleb Williams is. Good football "
            "gets me fired up, man. I feel like Gruden out here. Anyway, Maye "
            "and the Patriots received the opening kickoff, which they "
            "promptly turned over on downs due to a sack courtesy of elite "
            "edge rusher Kyler Gordon. Now, despite that last sentence, Kyler "
            "Gordon actually plays corner, which is one of the most "
            "interesting stories of the young NFL season. Caleb and Da Bears "
            "rolled down the field and scored on a field goal, and also added "
            "on an RB De&rsquo;Andre Swift touchdown run to make the lead "
            "10-0 at the end of one. Maye answered right back with a "
            "touchdown drive of his own, scoring on a gutsy seven-yard rush "
            "to convert on 2nd &amp; Goal. Add in a Bears field goal, an "
            "absolute meatball from Maye throwing into the end zone, and "
            "you&rsquo;ve got a recipe for 13-7 Chicago halfway through the "
            "second. Chicago WR Luther Burden III was fully unleashed in this "
            "game, going for 130 yards and a score, and he earned that score "
            "on a 24-yard screen pass. Now this is usually the sentence where "
            "I say something like &ldquo;Both teams went to halftime looking "
            "ahead to the second half&rdquo; or something boring like that, "
            "but not in this one. 0:16 left in the half. Maye hits RB "
            "Rhamondre Stevenson on a check down, and he jogs through the "
            "Bears&rsquo; defense to score from 48 yards out. He&rsquo;s not "
            "even the fast Patriots running back! Chicago, what the hell was "
            "going on out there! Ben Johnson nearly had an aneurysm on the "
            "sideline, and the teams headed to their respective locker rooms "
            "to the tune of 20-14.",

            "Dueling touchdowns started the second half, one from Williams to "
            "TE Colston Loveland, and one from Maye to TE Eli Raridon. "
            "Raridon has been excellent so far in his young career, and I was "
            "especially excited to see him score immediately following a "
            "boneheaded penalty that he committed. Bears&rsquo; K Cairo "
            "Santos was bitten by the doink bug and couldn&rsquo;t convert "
            "from 53 yards out. Maye and the Pats went three and out, and "
            "Chicago got the ball back, up six points with a chance to put "
            "the icing on the cake. There were two plays on this drive in "
            "particular that cemented the idea in my head for the title of "
            "this article. Both were third down conversions from Williams to "
            "WR Rome Odunze, where Caleb attempted and completed two throws "
            "that defied all reason. It was pure command of the game, gutsy, "
            "gunslinging quarterbacking in its truest sense. Those two throws "
            "showed me everything I needed to see from this kid. Now, credit "
            "where credit is due only works if the opposite is true. Williams "
            "had the Bears in field goal range when he decided to NOT be the "
            "best quarterback in the NFL for a snap. He took a bad sack on "
            "third down that knocked them out of Santos&rsquo; range, so Ben "
            "Johnson had a real decision to make. One of the reasons that "
            "Johnson is also one of the NFL&rsquo;s best coaches is that he "
            "has the utmost trust in his players. Cairo Santos&rsquo; career "
            "long was 55 yards up until Thursday night. He had just missed a "
            "kick off the upright from 53. This kick to ice the game was from "
            "58. Johnson trusted his guy, and Santos nailed it. There "
            "would&rsquo;ve been a lot of chatter from the peanut gallery had "
            "Santos missed that kick and given the ball back to Maye at "
            "midfield down six, but luckily for the Bears, they won&rsquo;t "
            "have to hear a peep all week.",

            "So Chicago wins the game and improves their season mark to 5-2. "
            "Tough sledding in their division, as Minnesota is undefeated and "
            "both Green Bay and Detroit only have two losses themselves. With "
            "that being said, give me Chicago in a heartbeat to take the "
            "North. You know what, I&rsquo;m feeling crazy. Give me Chicago "
            "to win the NFC.",
        ],
    ),
    dict(
        slug="bake-or-shake-weeks-1-3",
        kind="Bake or Shake",
        title="Bake or Shake",
        sub="The Gospel According to Baker Mayfield",
        author="Nate Kjormoe",
        date="Weeks 1&ndash;3",
        team="buccaneers",
        card_band=830,
        body=[
            {"img": [("nate-candle.jpg",
                      "Nate in a creamsicle Buccaneers jersey and bucket hat "
                      "beside a Saint Baker Mayfield prayer candle",
                      "50% 42%")]},

            "Per the Accountable Sports Journalism: Guidelines for Covering "
            "Sports Responsibly, a sports journalist should:",

            [
                "Avoid conflicts of interest.",
                "Establish a clear distinction between fact and personal "
                "opinion.",
                "Promote positive sports values, fair play, and an "
                "environment of peace and understanding.",
            ],

            "This op-ed&hellip; will be none of those things!",

            "Here on Bake or Shake, we discuss one thing and one thing only: "
            "the greatness of Baker Fucking Mayfield.",

            "If you&rsquo;re looking for an unbiased, factual, straightforward "
            "piece of sports journalism, please continue looking. Because "
            "you&rsquo;ve come to the wrong place.",

            "Each week, I&rsquo;ll take the time to analyze Baker "
            "Mayfield&rsquo;s on-field performance and decide whether Baker "
            "did indeed BAKE, or whether he needs to SHAKE that performance "
            "off.",

            "With Baker potentially returning in Week 7 against the Panthers, "
            "this seems like the perfect time to look back at his first three "
            "performances of the season before continuing through this "
            "glorious Baker run we&rsquo;re all lucky enough to witness.",

            "Buckle up. It hasn&rsquo;t been the easiest start, but hey, "
            "greatness was never supposed to be easy.",

            "## Week 1: Cincinnati Bengals",

            "Let&rsquo;s begin with Baker&rsquo;s season opener against the "
            "Cincinnati Bengals.",

            "Heading into this game, Baker made some hefty statements. When "
            "asked about the upcoming season, he proclaimed, &ldquo;I think "
            "we&rsquo;re going to shock a lot of people this year,&rdquo; "
            "continuing, &ldquo;So I&rsquo;m excited to just get on the road "
            "and do that.&rdquo;",

            "And oh boy, did he certainly surprise me&hellip;",

            "Baker threw for a respectable 216 yards, completing 23 of 28 "
            "passes for an 82.1% completion rate (DAMN!). If that were his "
            "only stat line, we&rsquo;d have ourselves a certified BAKE!",

            "Unfortunately, Mr. Mayfield also took four sacks and lost three "
            "fumbles, including a particularly devastating one near the goal "
            "line that cost the Bucs a potential touchdown.",

            "Now, was this Baker&rsquo;s fault? Certainly fucking not. Well, "
            "maybe a little. But that&rsquo;s beside the point.",

            "Tampa Bay&rsquo;s offensive line allowed a 38.9% pressure rate, "
            "surrendering four sacks, 11 total pressures, and 6 hurries. At "
            "this point, the offensive line was less of a protective unit and "
            "more of a welcoming committee for Cincinnati&rsquo;s defensive "
            "front.",

            "Now, PFF may have ranked Tampa&rsquo;s offensive line third in "
            "the league heading out of Week 1, but anybody who watched Baker "
            "run for his life would know that&rsquo;s a bullshit grade.",

            "Despite his impressive accuracy, Baker couldn&rsquo;t carry the "
            "entire team on his back, as he has so many times before. Tampa "
            "Bay fell to Cincinnati 33&ndash;27 on the road.",

            "It pains me to say this, but three lost fumbles are difficult to "
            "defend, even for a man of Baker&rsquo;s stature.",

            "<strong>Week 1 Verdict: SHAKE</strong>",

            "Shake it off, baby. We&rsquo;ll get &rsquo;em next time.",

            "## Week 2: Cleveland Browns",

            "Moving into Week 2, Baker had a lot of carrying to do, but still "
            "plenty of time to do it.",

            "Our lord and savior led the Tampa Bay Buccaneers into battle "
            "against his former team, the Cleveland Browns. Surely this would "
            "be the week Baker reminded Cleveland of the greatness they so "
            "foolishly let walk out the door.",

            "Well&hellip; not exactly.",

            "Baker finished with 182 passing yards, completing 21 of 34 "
            "attempts for a 61.8% completion rate. He also threw one singular "
            "interception, but before you start pointing fingers at our "
            "beloved quarterback, let&rsquo;s examine the evidence.",

            "With 1:19 remaining in the first quarter, Baker knew his team "
            "needed a spark. Facing 1st-and-10, he targeted Ted Hurst III and "
            "delivered what I can only describe as a dart.",

            "Unfortunately, Browns cornerback Myles Harden undercut the "
            "route, intercepted the pass, and returned it 25 yards.",

            "Was Baker perhaps a little too confident in that throw? Maybe. "
            "Could Hurst have prevented the interception by not running such "
            "a lazy fucking route? I&rsquo;d certainly like to think so.",

            "Regardless, I refuse to let one interception define the "
            "performance of a former first-overall pick.",

            "And Baker responded.",

            "In the second half, Mayfield threw for 137 yards, one touchdown, "
            "and ZERO turnovers.",

            "HOT DAMN! That&rsquo;s Baking.",

            "That&rsquo;s the resilience we&rsquo;ve come to expect from "
            "Baker Mayfield. Throw a pick? Who gives a shit? Get back out "
            "there and sling that football.",

            "Unfortunately, Baker&rsquo;s resilience couldn&rsquo;t overcome "
            "his team&rsquo;s shortcomings, and the Buccaneers suffered their "
            "second consecutive loss, falling 23&ndash;19 to the Browns.",

            "The fucking Browns.",

            "There were certainly flashes of greatness in this one, "
            "particularly in the second half. But with one touchdown, one "
            "interception, and another loss, I must once again deliver a "
            "verdict that brings me absolutely no joy.",

            "<strong>Week 2 Verdict: SHAKE</strong>",

            "Two weeks down. Two losses. Two Shakes.",

            "I&rsquo;m beginning to dislike this job.",

            "## Week 3: Minnesota Vikings",

            "A concerning trend was beginning to emerge as the Tampa Bay Bucs "
            "entered Week 3 against the then-undefeated, and still "
            "undefeated, Minnesota Vikings.",

            "Now, some may argue this was Baker&rsquo;s worst performance of "
            "the season.",

            "Personally? I saw a gutsy performance under nearly insurmountable "
            "odds against one of the league&rsquo;s toughest defenses.",

            "Baker threw for 217 yards, completing 17 of 34 passes, with one "
            "costly drop from our &ldquo;star running back&rdquo; Bucky "
            "Irving.",

            "Yes, a 50% completion rate isn&rsquo;t exactly something to "
            "celebrate. But before you start criticizing Baker&rsquo;s "
            "accuracy, I&rsquo;d encourage you to examine the circumstances.",

            "Baker was under duress all night, taking SIX sacks for 31 yards "
            "lost.",

            "Six. Fucking. Sacks.",

            "Remember that concerning trend I mentioned earlier?",

            "It&rsquo;s Tampa Bay&rsquo;s offensive line, which apparently "
            "believes protecting its franchise quarterback is more of a "
            "suggestion than a responsibility.",

            "Through three games, the Buccaneers had allowed a staggering 13 "
            "sacks, averaging 4.33 per game and ranking DEAD FUCKING LAST in "
            "the NFL.",

            "It&rsquo;s a near-impossible task to ask any quarterback to "
            "perform under that much pressure, even if that quarterback "
            "happens to be first-overall pick Baker Mayfield.",

            "But the most inexcusable moment came with 1:54 remaining in the "
            "fourth quarter.",

            "Facing 4th-and-13 and trailing 20&ndash;16, Minnesota&rsquo;s "
            "pass rush forced Baker to scramble backward nearly 20 yards.",

            "(Lol, classic Baker.)",

            "Rather than surrender to the inevitable sack, Baker did what "
            "Baker does best.",

            "He played fuckin ball.",

            "Attempting a desperation throw to keep his team&rsquo;s hopes "
            "alive, Baker&rsquo;s throwing hand collided with Vikings "
            "linebacker Blake Cashman, dislocating his right thumb.",

            "The heart displayed on that play was nothing short of "
            "impressive. Was scrambling backward 20 yards the smartest "
            "decision? Probably not. Was it the most Baker Mayfield thing "
            "imaginable? Absolutely.",

            "Unfortunately, the resulting injury was considerably less "
            "inspiring.",

            "Tampa Bay fell to Minnesota 23&ndash;16, dropping to 0&ndash;3 "
            "and leaving Baker with an injured throwing hand.",

            "Three games. Thirteen sacks. Three losses. And now our franchise "
            "quarterback is hurt.",

            "At this point, I don&rsquo;t know whether to blame the offensive "
            "line, the football gods, or my own hubris.",

            "While Baker showed incredible tenacity and grit, three straight "
            "losses and a dislocated thumb are certainly not baking.",

            "<strong>Week 3 Verdict: for the love of god, FUCKING SHAKE IT "
            "OFF.</strong>",

            "And somebody PLEASE get this man some protection.",

            "## Three Weeks In: Is There Hope?",

            "Now, I know what you&rsquo;re thinking.",

            "Three games. Three losses. Three Shake verdicts.",

            "What the hell happened to the greatness of Baker Fucking "
            "Mayfield?",

            "Well, my friends, I&rsquo;m glad you asked.",

            "Despite Tampa Bay&rsquo;s miserable start, there are some "
            "legitimate positives that absolutely should not be overlooked.",

            "In Week 1, Baker reminded everyone just how accurate an elite "
            "quarterback can be, completing an astonishing 82.1% of his "
            "passes.",

            "Against Cleveland, he demonstrated the resilience that makes him "
            "so damn entertaining. Following an early interception, Baker "
            "responded with 137 second-half passing yards, a touchdown, and "
            "zero additional turnovers.",

            "And let&rsquo;s not forget the legs.",

            "While Baker isn&rsquo;t your traditional running quarterback, we "
            "all love watching that beautiful bastard scramble downfield. "
            "Through three games, he contributed 65 rushing yards and a "
            "rushing touchdown against Cincinnati.",

            "Perhaps most importantly, Baker has continued to keep his team "
            "competitive despite circumstances that would have lesser "
            "quarterbacks questioning their life choices.",

            "All three losses came by a single score.",

            "Six points against Cincinnati. Four against Cleveland. Seven "
            "against Minnesota.",

            "That&rsquo;s not a team getting blown off the field. That&rsquo;s "
            "a team that&rsquo;s painfully close to figuring things out.",

            "And who better to lead that turnaround than Baker Mayfield?",

            "## Final Thoughts",

            "Look, I&rsquo;m not going to sit here and pretend Baker has been "
            "perfect.",

            "He hasn&rsquo;t.",

            "There are turnovers to clean up, throws he&rsquo;d like back, "
            "and decisions that even I, a devoted member of the Church of "
            "Baker Mayfield, have a difficult time defending.",

            "And trust me, my devotion runs deep. I have a literal prayer "
            "candle with Baker Mayfield&rsquo;s face on it. At this point, I "
            "might have to light that bad boy and say a few Hail Mayfields in "
            "hopes of turning this season around.",

            "But what I refuse to do is ignore the grit, resilience, and "
            "determination this man has displayed while playing behind an "
            "offensive line that apparently has a personal vendetta against "
            "him.",

            "Baker Mayfield is a competitor. He&rsquo;s a leader. And most "
            "importantly, he&rsquo;s the kind of quarterback who makes "
            "football worth watching.",

            "If Tampa Bay can figure out how to protect its quarterback for "
            "more than three seconds, and his receivers can start creating "
            "some separation, there&rsquo;s no reason this season can&rsquo;t "
            "turn around.",

            "Whether Baker returns in Week 7 against Carolina or Week 8 "
            "against Atlanta, one thing is certain:",

            "I&rsquo;ll be watching. I&rsquo;ll be defending. And I&rsquo;ll "
            "be ready to witness the glorious return of Baker Fucking "
            "Mayfield.",

            "Three weeks. Three Shakes.",

            "But the oven&rsquo;s just getting warmed up, baby. It&rsquo;s "
            "time to Bake!",

            "Ya boi,<br>Nathanael Alan Kjormoe.",
        ],
    ),
    dict(
        slug="rookie-radar-omar-cooper-jr",
        kind="Rookie Radar",
        title="Omar Cooper Jr., WR, New York Jets",
        author="Noah Labao",
        date="Week 6",
        team="jets",
        body=[
            {"img": [("omar-cooper-jets.jpg",
                      "Omar Cooper Jr. celebrates with the ball as Patriots "
                      "defenders look on behind him",
                      "60% 35%")]},

            {"quote": "&ldquo;Touchdown! Wow! Omar Cooper! "
                      "Unbelievable!&rdquo;",
             "cite": "Gus Johnson, Indiana @ Penn State"},

            "Four weeks on injured reserve with a high-ankle sprain had "
            "buried the Jets&rsquo; first-round investment before it ever got "
            "going. Then Omar Cooper Jr. came back and reminded the Gang "
            "Green exactly why they traded up into the first round to get "
            "him. Against the Patriots he led the Jets with six catches for "
            "103 yards and the first touchdown of his career, a 48-yard "
            "strike from Geno Smith in the third quarter that briefly dragged "
            "a flagging offense back into the game. It wasn&rsquo;t enough in "
            "a 26-19 road loss, but it made him just the third Jet since the "
            "merger to post a 100-yard receiving game within his first two "
            "career outings, joining Garrett Wilson and Derrick Gaffney, and "
            "earned him a Pepsi Rookie of the Week nomination.",

            "## College Bio: Indiana Hoosiers (2022 to 2025)",

            "Cooper saved his best for the brightest stage. After two quiet "
            "early seasons, he broke out as a deep threat in 2024 (21.2 yards "
            "per catch) and then became a volume star in 2025, leading the "
            "receiving corps on Indiana&rsquo;s first-ever national "
            "championship team with 69 catches for 937 yards and 13 "
            "touchdowns. He left Bloomington among the most productive "
            "pass-catchers in program history, fourth on the "
            "Hoosiers&rsquo; career receiving-touchdown list with 22, and a "
            "favorite target of Heisman winner Fernando Mendoza down the "
            "stretch of the title run.",

            "## High School Recruiting Profile: Lawrence North HS "
            "(Indianapolis, IN)",

            "A hometown product, Cooper starred at Lawrence North in "
            "Indianapolis as a three-sport athlete (football, basketball, and "
            "the long jump) before committing to stay in-state at Indiana. A "
            "four-star recruit by some services, he piled up 132 catches for "
            "2,856 yards and 22 touchdowns across his prep career, with a "
            "senior line of 43 grabs for 702 yards and seven scores to go "
            "with a well-rounded basketball stat sheet. The multi-sport "
            "athleticism shows up in his game today.",

            "The measurables back up the tape: a compact 6-foot, 199 pounds "
            "with 4.42 speed and a 37-inch vertical, good for a 9.16 Relative "
            "Athletic Score.",

            "## Scheme Fit: Why He Works in New York",

            "The Jets&rsquo; offense needed a receiver who could win now, and "
            "Cooper slotted in as exactly that in his first extended look. "
            "He&rsquo;s a polished route runner with reliable hands and the "
            "deep speed to stretch a defense, versatile enough to line up "
            "outside or in the slot; he was a vertical outside threat early "
            "at Indiana before thriving from the slot in his breakout year. "
            "Paired with Geno Smith, who&rsquo;s on a record pace, Cooper "
            "gives the Jets a chain-mover who can also take the top off, and "
            "the 48-yarder against New England was a glimpse of the ceiling. "
            "Health is the only real question after the ankle; the role is "
            "there for the taking.",

            "## Similarity Comp: Rashee Rice",

            "The closest template is Rashee Rice: a sturdy, do-it-all "
            "receiver who wins with physicality, polished routes, and "
            "run-after-catch juice rather than elite size. Like Rice, Cooper "
            "is comfortable working the slot or the boundary, plays bigger "
            "than his frame, and turns short and intermediate targets into "
            "chunk plays. If he stays healthy and the target share grows, a "
            "Rice-style high-volume, chain-moving role is a reasonable "
            "projection for what he becomes in New York.",

            "## On The Radar",

            "Three more rookies worth circling before this week&rsquo;s "
            "slate:",

            [
                "Germie Bernard, WR, Pittsburgh Steelers - Week 6: 11 catches "
                "on 12 targets for 87 yards and the game-winning overtime "
                "touchdown against Tampa Bay, a poised closing act from the "
                "former Alabama receiver.",

                "David Bailey, EDGE, New York Jets - Week 6: kept his hot "
                "start rolling off the edge for the Jets, backing up his "
                "three-sack Week 5 breakout as one of the rookie "
                "class&rsquo;s most disruptive pass rushers.",

                "Carnell Tate, WR, Tennessee Titans - Week 6: another "
                "productive afternoon for the No. 4 pick, staying among the "
                "rookie receiving leaders and earning a Pepsi Rookie of the "
                "Week nomination alongside Cooper.",
            ],
        ],
    ),
    dict(
        slug="on-the-hill-playoff-expansion",
        kind="On the Hill",
        title="On the Hill",
        sub="Playoff Expansion",
        author="Henry Houghton",
        date="Week 7",
        card_band=830,
        body=[
            {"img": [("indiana-hands-on-helmet.jpg",
                      "An Indiana receiver stands with his hands on his "
                      "helmet after a loss at home",
                      "50% 35%")]},

            "What a week in college football! Five of the AP&rsquo;s top-7 "
            "teams fell this weekend, marking an unprecedented day of upsets "
            "since the poll was introduced in 1936. Back in 2014, we saw five "
            "of the top-8 teams go down in a single weekend, but never have "
            "this many top-ranked teams fallen in a single day. If the "
            "weekend proved anything, it&rsquo;s that college football is as "
            "unpredictable as ever&hellip; and with the College Football "
            "Playoff Committee announcing plans on October 15th to expand the "
            "playoff from 12 teams to 24, the sport may be entering its most "
            "transformative era yet.",

            "## Playoff Expansion",

            "When is enough going to be enough? According to multiple "
            "sources, CFP leadership and ESPN officials have reached an "
            "agreement to expand the playoff field from 12 to 24 teams "
            "beginning in the 2027 season. This is bad news for anybody who "
            "likes good things. Sure, I can understand the argument for fans "
            "getting to watch more football&hellip; but what does this mean "
            "for regular-season games? Power 5 teams will have no reason to "
            "schedule big in-conference games (other than mandatory "
            "opponents) and even less of a reason to schedule strong "
            "out-of-conference opponents. If you grind out a few wins against "
            "mid-tier in-conference opponents and play a bunch of cupcake "
            "out-of-conference games to fill in the gaps, good chance "
            "you&rsquo;ll be sitting in the top 4-5 range of your conference "
            "and have a great chance to make the playoff.",

            "In theory, I like the idea of more mid-major programs earning a "
            "spot in the playoff and trying their luck against the big dogs. "
            "But more often than not, these teams are getting spanked once "
            "they face a blue-blood program. We saw a strong James Madison "
            "program put up a solid fight in the 2025 CFB Playoff against "
            "Oregon, but adding more of these games seems more like a "
            "cash-grab and a participation trophy for some of these schools, "
            "rather than a legit opportunity to win it all.",

            "Just like everything else in the world, it all comes down to "
            "money. ESPN will continue to make billions of dollars off of the "
            "expanded format and schools will profit from more opportunities "
            "to play football games. It is what it is. As a fan, it seems "
            "crazy that I&rsquo;m complaining about more football games being "
            "played&hellip; but there is something special about midseason, "
            "in-conference games that ultimately decide your postseason fate. "
            "These are the games that the fans look forward to all season and "
            "leave the longest legacy. I hate the idea of an 8-4 SEC team who "
            "is ranked 24th in the country making the playoff. Like yeah, "
            "they are probably one of the best 24 teams in the country and "
            "have played an incredibly hard schedule, but did they really "
            "earn the opportunity to play for a national championship? "
            "Football does not need to turn into March Madness. I was more "
            "than happy with a 4-team playoff and think most collegiate "
            "programs probably were too.",

            "One of the most important uncertainties that the expansion "
            "threatens is conference championship games. Last year, the CFB "
            "Playoff committee told us that teams shouldn&rsquo;t be punished "
            "for earning a spot and then losing a conference championship "
            "game. So if losing the game doesn&rsquo;t matter, what is the "
            "point of playing it? Sure, bragging rights and potentially "
            "better seeding. But aren&rsquo;t the #3 and #4 ranked teams in "
            "the conference getting the better end of the deal because they "
            "don&rsquo;t have to play an extra game, risk injury/fatigue, and "
            "waste their time on a game that has minimal playoff "
            "implications? If you&rsquo;re ranked inside the top-20 teams, I "
            "would think you&rsquo;d be a lock for the playoff. Realistically, "
            "the SEC and the Big 10 will both have 4-5 teams each who will "
            "make the playoff. I&rsquo;m really not sure how playing in a "
            "conference championship is a &ldquo;reward&rdquo; for the best "
            "teams in each conference anymore.",

            "## Game of the Week: (#3) Ohio State 19 &ndash; (#6) Indiana 15",

            "Our last two national champions and top-dogs of the Big 10 "
            "squared off on Saturday in what was one of the most highly "
            "anticipated matchups of the 2026-27 season. Anytime Gus Johnson "
            "is on the call, you know it&rsquo;s gonna be wild. In what "
            "started as a grid-locked, defensive battle, the scoring heated "
            "up a bit at the end of the game for an insane finish. Heading "
            "into the 4th quarter, Ohio State was up 13-7 and it was still "
            "clearly anyone&rsquo;s game. Superstar WR Jeremiah Smith had "
            "been relatively quiet all day and was due for a big play at any "
            "moment. Smith&rsquo;s time came just 2-minutes into the 4th "
            "quarter when Julian Sayin tossed up a 38-yard moon ball towards "
            "the endzone where Smith boxed out two defenders and came down "
            "with the TD.",

            "Just when Ohio State thought they had some momentum, Indiana "
            "came flying back the following drive and punched in a quick TD "
            "followed with a 2-point conversion and cut the lead to 19-15. On "
            "Ohio State&rsquo;s next drive, Buckeye fans&rsquo; hearts "
            "stopped when Sayin was hit in mid-throwing motion and came down "
            "hard on his shoulder. Sayin went straight to the locker room and "
            "was replaced by true freshman Luke Fahey. Both teams traded "
            "possessions after a couple three-and-outs and finally, the "
            "Hoosiers had the ball, down 4, and a chance to win the game. "
            "Indiana QB Josh Hoover led an impressive drive down to the "
            "Buckeyes&rsquo; 27-yard line where they faced a 4th-and-4 with "
            "the game on the line. Hoover took the snap in shotgun and "
            "launched what looked like a beautiful toss to the back left "
            "corner of the endzone to WR Nick Marsh. Marsh had the defender "
            "beat by at least 2 steps but the open space failed to be enough "
            "as Marsh caught the ball with his left foot out-of-bounds. "
            "Indiana failed to score the go-ahead touchdown and Ohio State "
            "went on to win a thriller in Bloomington.",

            "For the defending national champions and coach Curt Cignetti, "
            "this marks their first loss in 666 days (number coincidence? I "
            "think not!) and 22-straight games. Even for a Big 10 team, what "
            "an incredible streak of dominant football. Cignetti and the "
            "Hoosiers have a relatively safe schedule for the remainder of "
            "the season and still have very strong odds to reach the college "
            "football playoff and Big 10 championship. As far as the Ohio "
            "State Buckeyes, they got revenge from last year&rsquo;s Big 10 "
            "championship loss, but at what cost? Coach Ryan Day confirmed "
            "that Sayin would be out for at least &ldquo;several weeks&rdquo; "
            "which puts a big question mark on the Buckeyes&rsquo; future as "
            "they get ready to face USC, Oregon, Northwestern, Nebraska, and "
            "Michigan.",

            "## Games to Watch: Week 8",

            "(#7) Ole Miss at (#19) Texas<br>"
            "Texas A&amp;M at (#13) Alabama<br>"
            "(#6) Indiana at Michigan<br>"
            "(#18) LSU at Auburn<br>"
            "(#11) Tennessee at South Carolina<br>"
            "(#16) USC at Wisconsin",
        ],
    ),
    dict(
        slug="week-6-texans-jaguars",
        kind="Game of the Week",
        title="Houston 34, Jacksonville 31",
        author="Adam Long",
        date="Week 6",
        teams=("texans", "jaguars"),
        records=("2-4", "4-2"),
        venue="Wembley Stadium, London, England",
        body=[
            {"img": [("fairbairn-wembley.jpg",
                      "Ka&rsquo;imi Fairbairn&rsquo;s game-winning kick clears "
                      "a wall of leaping Jaguars at Wembley",
                      "50% 40%")]},

            "I&rsquo;d like for you to imagine for a moment, a foggy autumn "
            "morning in London. As you sit sipping your tea, nestled in a "
            "comfy chair in your favorite caf&eacute; overlooking the River "
            "Thames, you notice a crowd of people in strange kits meandering "
            "along past your perch. This rowdy group is clad in sports "
            "jerseys, unfamiliar sports jerseys to you, a lifelong Londoner. "
            "Your closet is full of Arsenal shirts, and the gaudy dark teal "
            "duds in front of you offend your dainty European eyes. These "
            "people are diehard fans of the Jacksonville Jaguars, a team just "
            "over 4,200 miles (sorry, 6,800 kilometers, you dorks) away from "
            "London, a club who plays a sport light years away from the "
            "football that you know and love.",

            "It is very interesting to me, as someone who has never really "
            "looked at the NFL&rsquo;s commitment to scheduling more and more "
            "international games every year as a net positive for our game, "
            "that the people of London have really taken to their surrogate "
            "home team. The Jaguars now hold their British residency for two "
            "weeks a year across the pond, and this year is the first year I "
            "can remember when international games haven&rsquo;t been, for "
            "lack of a better word, shit. The decision for the NFL to hold "
            "important divisional games thousands of miles away from both "
            "teams&rsquo; home stadiums seems absurd, but it may just turn "
            "out to be another Goodell Gamble that delights NFL owners "
            "and disenfranchises NFL fans.",

            "Anyway, you&rsquo;re probably here to hear about the game, not "
            "to listen to me think out loud about the future of our league "
            "and what schedules may look like in a decade (I can&rsquo;t wait "
            "for the Rio de Janeiro Royals to take on the Berlin Tigers "
            "before their Week 29 bye). So let&rsquo;s talk about the game, "
            "god damn it. Don&rsquo;t let both teams&rsquo; records coming "
            "into this game fool you, these are two good football teams. The "
            "1-4 Houston Texans came into this game as 2.5 point underdogs, "
            "although their rival Jaguars held a 4-1 mark through five weeks. "
            "The Jaguars have looked like one of the league&rsquo;s most "
            "complete teams of the young season, and the Texans have looked "
            "competitive albeit not able to deal finishing blows to get "
            "W&rsquo;s. Both teams entered Sunday coming off wins last week, "
            "the Jaguars getting their fourth in a nail biter vs. "
            "Philadelphia, and Houston getting their first win of the season "
            "in a thorough drubbing of the lowly Titans.",

            "A bit of a snoozer early in this one, the only touchdown of the "
            "first quarter came on a short strike from Texans QB CJ Stroud to "
            "TE Foster Moreau. Jacksonville QB Trevor Lawrence threw an "
            "interception early in the second quarter, but rebounded nicely "
            "with two touchdown passes to RB Bhayshul Tuten. Stroud and the "
            "Texans answered the bell, adding a K Ka&rsquo;imi Fairbairn "
            "field goal and Stroud&rsquo;s second scoring pass of the "
            "contest, again to Moreau. Houston headed to their locker room "
            "leading by three.",

            "Things grew considerably more exciting in the second half. The "
            "Texans offense controlled the ball down the field, capping off a "
            "strong drive with a Stroud-to-WR Jaylin Noel touchdown. Two "
            "punts ensued, and then the Jaguars roared back. Lawrence hit a "
            "pop pass to rookie TE Nate Boerkircher, who climbed the ladder "
            "and secured his first professional touchdown catch with one "
            "hand, a highlight-reel play for the young man. Stroud again "
            "retorted by commanding his Texan offense to paydirt, courtesy of "
            "a 25-yard scamper from RB Jawhar Jordan.",

            "Enter Travis Hunter. 2025&rsquo;s second overall pick and former "
            "Heisman Trophy winner has shown flashes of greatness in his "
            "young career, but Sunday was truly his coming out party. "
            "Arguably the most impactful two-way player since Green "
            "Bay&rsquo;s "
            "B.J. Raji, Hunter has clearly learned a lot from his former head "
            "coach and mentor Deion Sanders. As soon as Jacksonville got the "
            "ball back following the Jordan touchdown, the Travis Hunter show "
            "started. He had three receptions on that drive, one explosive "
            "catch and run for 26 yards, a 12-yard catch that moved the "
            "chains, and a 7-yard grab for a Jaguar touchdown. Fast forward a "
            "few minutes later, and Stroud had driven his team down the field "
            "yet again and was knocking on the door of the end zone with a "
            "chance to go up 10. Stroud rolled to his right and floated a "
            "pass to WR Xavier Hutchinson, but Hunter jumped the route to "
            "secure his second career interception. For all of you living "
            "under a rock for the last five or so years, Travis Hunter excels "
            "at both wide receiver and cornerback.",

            "The Jags once again produced on offense, converting on a 60-yard "
            "field goal try from arguably the best placekicker in the league, "
            "K Cam Little. I haven&rsquo;t talked a lot about Stroud in "
            "particular during this recap, and that&rsquo;s because "
            "<a href='/posts/stroud-deserves-an-apology'>someone else can do "
            "it better than I can</a>. He was sensational today, and has been "
            "sensational all season. Despite the Win-Loss record for the "
            "Texans, Stroud is, at least in my eyes, in the thick of the MVP "
            "race. He shook off the late pick and rebounded by steering the "
            "Houston ship to victory by way of a 49-yard Fairbairn field goal "
            "as time expired.",

            "What a game! Really woke me up this morning. The AFC South is a "
            "difficult egg to crack so far this year, if Jacksonville had won "
            "this morning and resigned Houston to 1-5 while themselves "
            "climbing to 5-1, they probably would&rsquo;ve had this division "
            "locked up. Now, especially with the Texans actually looking like "
            "we thought they would in the preseason, who knows? The winner "
            "of this division was absolutely playing in this game today. "
            "Which team is it? Flip a coin.",
        ],
    ),
    dict(
        slug="stroud-deserves-an-apology",
        kind="Guest Column",
        title="CJ Stroud Deserves an Apology",
        author="Daniel Brents",
        date="Week 6",
        body=[
            {"img": [("stroud-london.jpg",
                      "CJ Stroud celebrates with Texans teammates at Wembley, "
                      "all three in white road uniforms",
                      "50% 38%")]},

            "CJ did not have the best end to his 2025 season; his playoff "
            "performances were bad, and there is no sugarcoating it. This "
            "offseason has been brutal for all the Stroud boys out there as "
            "the public used the last two games to condemn our fearless "
            "leader. The countless memes, photoshops, and media digs lasted "
            "the entire offseason.",

            "Then Stroud turns down the contract extension, and the people "
            "go crazy. Coleridge Bernard bet on himself, and as of Week 6, "
            "he has proven the doubters wrong. The Texans&rsquo; record does "
            "not reflect the level of play coming from the quarterback "
            "position. Stroud just went across the pond and dropped 312 with "
            "three touchdowns on the Jags&rsquo; heads. Stroud looked "
            "confident, he was making difficult throws with ease, and led "
            "his offense down the field for a game-winning drive. He&rsquo;s "
            "been having a sneaky great year with 1,700 yards, 9 touchdowns, "
            "and only one interception.",

            "What&rsquo;s impressed me the most about CJ is the maturity at "
            "such a young age. With everything that was going on in the "
            "offseason, my GOAT stood fearless in the face of scrutiny. He "
            "cut his hair and locked in, and I believe we are back to the "
            "Stroud we thought we had at the beginning of his career. The "
            "Texans still need to get better protection for Stroud, and the "
            "inconsistency from Caley can be frustrating, but this offense "
            "is really impressive when things are all working.",

            "Anyways, if you ever doubted CJ Stroud, please apologize out "
            "loud to yourself right now. All that&rsquo;s left to say is "
            "PAY THAT MAN.",
        ],
    ),
    dict(
        slug="tnf-recap-seahawks-broncos",
        kind="Thursday Night Recap",
        title="Death, Taxes, Thursday Night Football",
        author="Adam Long",
        date="Week 6",
        body=[
            {"img": [("darnold-throwbacks.jpg",
                      "Sam Darnold is dragged down by a Broncos rusher, both clubs in throwbacks",
                      "50% 38%")]},

            "In football, as in life, we can be sure of but a few things. "
            "Death, taxes. Thursday night football, terrible offensive "
            "outputs. Another absolute TNF stinker "
            "brought to you courtesy of our overlords at Amazon Prime. I hate "
            "to say it, as the man is truly a legend, but it might be time for "
            "Al Michaels to hang up the headset. The voice is iconic, but "
            "unfortunately as Al confronts the twilight of what is truly a "
            "Hall of Fame career, things have been shaky in the booth to say "
            "the least. But this is a football website, and you came here to "
            "hear about football! Not octogenarians. If you wanted that, "
            "you&rsquo;d watch C-SPAN! Ba-doom-tss. Anyone? No? Alright, "
            "I&rsquo;ll see myself out.",

            "I digress; on to the ball. We talk BALL here at 3rd &amp; Long. "
            "The reigning, defending Super Bowl champion Seattle Seahawks "
            "journeyed to the Mile High City to take on the Denver Broncos to "
            "kick off Week 6. The product on the field was an utter snoozefest "
            "for the vast majority of the contest, unless you&rsquo;re one of "
            "those sick bastards that loves defense. I bet you root for ties, "
            "too. You disgust me. Anyway, both of these quarterbacks are not "
            "very good right now. I don&rsquo;t think anyone would argue with me on "
            "that. Denver QB Bo Nix genuinely looks like a high school player, "
            "and Seattle QB Sam Darnold has once again reverted to full "
            "Pumpkin Mode. Way to get in the Halloween spirit, Sammy! Both "
            "offenses experienced acute anemia for essentially this entire "
            "game, save for two first half touchdown runs by Bronco stallions "
            "RB RJ Harvey and RB JK Dobbins. If there&rsquo;s anything to know "
            "about the Denver running back room, it&rsquo;s that these guys "
            "hate first names. The Broncos were actually able to get players "
            "into the end zone in the first half (they entered Thursday&rsquo;s "
            "contest with 23 total first half points this SEASON), and went "
            "into the locker room ahead 14-3. The defense was absolutely "
            "rocking, led by edge rusher Nik Bonitto, who is still largely "
            "underrated and is solidly in that highest, elite tier of sack "
            "artists in our league. Even without their secondary&rsquo;s two best "
            "players, CB Patrick Surtain II and S Talanoa Hufanga, "
            "Denver&rsquo;s defense looked more similar to their 2025 unit, "
            "which was one of the stoutest in the NFL.",

            "Seattle&rsquo;s offense "
            "wasn&rsquo;t able to get in a rhythm until the fourth quarter, "
            "when Seahawks offensive coordinator Brian Fleury finally "
            "remembered that they have the best player in the entire league "
            "wearing #11 for their offense. In a down game for the Emerald "
            "City Route Artist, WR Jaxon Smith-Njigba still had 12 receptions "
            "for 134 yards. Brian. Just force the ball to him every single "
            "play. He is uncoverable. Don&rsquo;t run the ball. Don&rsquo;t "
            "trust Darnold to make a read. Just throw it to JSN every single "
            "time, and I promise you that these offensive woes will abate. I "
            "know that sounds facetious, but I&rsquo;m being completely "
            "serious. RB George Holani exorcised his Week 5 demons by not "
            "fumbling, and also scoring a clutch touchdown in the fourth "
            "quarter. WR Rashid Shaheed made a dazzling, highlight-reel "
            "2-Point Conversion catch in the back of the end zone to cut "
            "the Bronco lead to three. Shades of Omar Cooper Jr. vs. Penn "
            "State last year.",

            "Seattle "
            "bounced back again from a late would-be game-sealing interception by "
            "the Denver defense and kicked a field goal to send the game to "
            "extra innings. Take notes Dan Quinn! After receiving (and being "
            "penalized on) the kickoff, Seattle had a solid drive going until "
            "Darnold promptly threw another boneheaded interception. Nix and "
            "the Broncos ran a conservative three plays, and then K Will Lutz "
            "split the uprights for the game winner to seal a 17-14 Denver "
            "victory. Shoutout to our own Daniel Brents, the only dissenting "
            "opinion in our pregame predictions, who (almost) hit the nail on the head "
            "with his score prediction.",

            "So where do both teams go from here? Denver is sitting at 4-2, "
            "second in their division, and are allowed to be thrilled with a "
            "tight victory over the defending champs. But Broncos fans, are "
            "you really convinced this is a team that can go deep into "
            "January? I get it, defense wins championships. And this is "
            "absolutely a defense that can win you a championship. But man, "
            "Nix is seeing ghosts out there. He&rsquo;s averaging less air "
            "yards per attempt than any other quarterback in the league. "
            "I&rsquo;m going to need to see a real explosion from Nix (pause) "
            "before I really start drinking that Denver Kool-Aid. Seattle "
            "falls to 3-3, and it&rsquo;s a similar story for them. Their "
            "defense is outstanding, and is also a unit that can bring a "
            "second Lombardi in as many years to the Pacific Northwest. But "
            "Seahawks fans, do you stay the course with Darnold? The man "
            "brought you to the top of the mountain last year, but I "
            "don&rsquo;t know a single fan that&rsquo;s not infuriated with "
            "his play this season. Seven interceptions in 4.1 games in 2026 "
            "is not a stat that inspires confidence. At least Drew Lock was "
            "out there slinging it.",

            "<strong>Editor&rsquo;s note:</strong> Holy shit, how did I "
            "not talk about the most important part of this whole game. "
            "The uniforms!!! These are probably the two best throwback "
            "duds in the game. NFL, I hereby petition you to make every "
            "team wear throwback jerseys every single week. Unless "
            "you&rsquo;re the Steelers. Don&rsquo;t think we forgot "
            "about the bumblebees. Yuck.",
        ],
    ),
    dict(
        slug="on-the-hill-five-to-watch",
        kind="On the Hill",
        title="On the Hill",
        sub="Five to Watch",
        author="Henry Houghton",
        date="Week 6",
        card_band=830,
        body=[
            {"img": [("texas-tennessee.jpg",
                      "Colin Simmons celebrates in front of the "
                      "Tennessee sideline",
                      "50% 50%")]},

            "About halfway through the late-slate games on Sunday, Scott "
            "Hanson confirmed we are already 25% of the way through the "
            "2026-27 NFL season. Crazy right? With the season flying by and "
            "your fantasy team already 0-4, it&rsquo;s probably a smart idea "
            "to start looking at some 2027 mock drafts and see how some of "
            "our top prospects are shaping up this college season. Here are 5 "
            "guys you should keep on your radar over the next few weeks:",

            "## Arch Manning: Time to Panic?<i style='font-style:normal;color:var(--down);margin-left:.4em'>&#9660;</i>",

            "The &ldquo;Golden Boy&rdquo; of college football has been "
            "extremely underwhelming through 5 games so far this season. Now "
            "in year 3 for the Longhorns, Manning has huge expectations "
            "following a family of multiple NFL Hall of Famers. On paper, "
            "he&rsquo;s got it all - big arm, great runner, sharp kid. In "
            "reality, he looks concerningly average. Surrounded by one of the "
            "most expensive rosters in all of football, Arch has no excuse to "
            "be playing at this level. Manning doesn&rsquo;t even rank in the "
            "top-40 in the NCAA for Passing Yards, Touchdowns, or QBR through "
            "5 weeks. He&rsquo;s got quite a lot of work to do if he wants to "
            "live up to his uncles and grandpappy.",

            "## Colin Simmons: Not Human<i style='font-style:normal;color:var(--up);margin-left:.4em'>&#9650;</i>",

            "On the other side of the ball for Texas, they&rsquo;ve got "
            "something really special. Disregarding his viral "
            "&ldquo;simulating using the restroom&rdquo; unsportsmanlike "
            "conduct penalty against Tennessee, Simmons could be a household "
            "name on Sundays in a few years. Funny enough, the penalty may "
            "have been warranted considering he finished with 5.5 sacks. "
            "He&rsquo;s got 9.5 sacks and 2 forced fumbles through five games "
            "this season and has been a nightmare for offensive tackles. I "
            "wouldn&rsquo;t be surprised if Simmons ends up going top-5. "
            "He&rsquo;s really that good.",

            "## Drew Mestemaker: Touchdown-Maker<i style='font-style:normal;color:var(--up);margin-left:.4em'>&#9650;</i>",

            "Nobody really expected the North Texas transfer to be getting "
            "this much attention so early in the season&hellip; but this dude "
            "can ball. He can sling it, has great running ability, and looks "
            "really confident so far. I heard someone say &ldquo;Phillip "
            "Rivers with wheels&rdquo;. The next few weeks will be crucial to "
            "monitor Mestemaker and the Cowboys&rsquo; progress and see if "
            "the hot hand continues. Mestemaker followed both his head coach "
            "and QB coach from North Texas to Oklahoma State this off-season "
            "and their chemistry has been quite apparent so far this season.",

            "## Dylan Stewart: Hot Head with Unlimited Upside<i style='font-style:normal;color:var(--down);margin-left:.4em'>&#9660;</i>",

            "What I said earlier about Colin Simmons&rsquo; potential also "
            "applies to Dylan Stewart. Stewart stands at 6&rsquo;5&rdquo; and "
            "250 lbs and is the ideal prototype NFL teams are looking for in "
            "edge-rushers. However, we watched Stewart potentially tank his "
            "draft stock when the Gamecocks played Alabama earlier this "
            "season. After throwing a right hook at an Alabama player, South "
            "Carolina coaches attempted to sub out Stewart, but he "
            "wouldn&rsquo;t leave the field. Once the game came to a stopping "
            "point, Stewart was greeted with a warm gesture on the sideline "
            "from his coach Shane Beamer. Stewart was given a 1-game "
            "suspension. Last weekend, Stewart followed up his suspension "
            "with an upset win against Florida where he contributed 5 "
            "tackles, 2 forced fumbles, and a sack.",

            "## Jeremiah Smith: HIM<i style='font-style:normal;color:var(--pick);margin-left:.4em'>&#9733;</i>",

            "Just when you thought this guy couldn&rsquo;t exceed your "
            "expectations anymore, he is establishing himself as one of the "
            "greatest wide receivers in the history of college football. "
            "Currently the Heisman trophy front-runner, Smith is looking to "
            "be just the third WR in the last 30 years to win the award. He "
            "is the rare type of player who can change the direction of a "
            "franchise the second he gets drafted. As an NFL GM with the 1st "
            "overall pick in the 2027 Draft, I&rsquo;m not concerned with "
            "what the team&rsquo;s &ldquo;crucial needs&rdquo; are. "
            "I&rsquo;m drafting Jeremiah Smith. Get this guy even a "
            "semi-serviceable QB and he will be generational.",
        ],
    ),
    dict(
        slug="rookie-radar-jalon-daniels",
        kind="Rookie Radar",
        title="Jalon Daniels, QB, Tampa Bay Buccaneers",
        author="Noah Labao",
        date="Week 5",
        team="buccaneers",
        body=[
            {"img": [("jalon-daniels.jpg",
                      "Jalon Daniels releases a pass under pressure from two "
                      "Cowboys rushers",
                      "50% 32%")]},

            {"quote": "&ldquo;You can&rsquo;t be the thermometer, you have to "
                      "be the thermostat&rdquo;",
             "cite": "Jalon Daniels"},

            "In his first game as an NFL Starter, Daniels completed 19 of 25 "
            "for 189 yards and a touchdown, good for a 110.2 passer rating, "
            "leaning on Bucky Irving&rsquo;s 175 scrimmage yards and picking "
            "his spots with the kind of moxie you only see once in a blue moon "
            "from a free-agent rookie QB. He became just the fourth undrafted "
            "rookie to win a primetime game since 2000, and the second to do "
            "it on the road. Fitting, for a guy who preaches being the "
            "thermostat and not the thermometer: on a hostile Thursday night "
            "in a drama, disaster and disgrace filled Jerry-world, Daniels "
            "cranked up the heat from his first snap.",

            "## College Bio: Kansas Jayhawks (2020 to 2025)",

            "Daniels was the face of Kansas football&rsquo;s revival. A "
            "second-team All-Big 12 pick in 2022, he engineered the "
            "Jayhawks&rsquo; 5-0 start that season before a shoulder injury "
            "cost him four games, and he closed his career ranked second in "
            "program history in both passing yards (9,282) and passing "
            "touchdowns (67) behind Jayhawk legend, Todd Reesing. A true "
            "dual-threat, he hurt defenses with his legs as readily as his arm "
            "across a long six-year college run, becoming the kind of program "
            "cornerstone that made his draft-weekend snub all the more "
            "surprising.",

            "## High School Recruiting Profile: Lawndale HS (Lawndale, CA)",

            "The overlooked theme starts early with Daniels. A three-star "
            "prospect out of Lawndale, California, he was rated something like "
            "the No. 61 dual-threat athlete in the 2020 class, and Kansas was "
            "the only Power Five program to offer him a scholarship, a "
            "connection owed to then-Jayhawks staff Les Miles and Brent "
            "Dearmon. A growth spurt before his junior year allowed him to come "
            "into full form: he led Lawndale to a 14-2 record with 2,351 "
            "passing yards, 940 rushing yards, and 36 total touchdowns. The "
            "blue bloods never came calling, which makes the primetime stage "
            "he&rsquo;s on now all the sweeter.",

            "## Scheme Fit: Why He Works in Tampa Bay",

            "Tampa Bay&rsquo;s offense doesn&rsquo;t ask its fill-in to be a "
            "hero, and that suits Daniels perfectly. With Bucky Irving "
            "powering the ground game and a defense keeping things close, and "
            "Egbuka &amp; Godwin with the experience to account for "
            "inexperienced throws or decisions, Daniels&rsquo; job is to be a "
            "maestro, exactly what he did in Dallas. His version of mobility "
            "adds a dimension that Mayfield may be losing due to age or style "
            "of running, letting Bowles lean on designed movement and "
            "bootlegs, and his poise under primetime pressure suggests the "
            "moment isn&rsquo;t too big. He&rsquo;ll keep the seat warm as the "
            "starter while Mayfield heals, and on this evidence Tampa Bay "
            "won&rsquo;t be giving games away in the interim.",

            "## Similarity Comp: Gardner Minshew",

            "The closest template is Gardner Minshew (biased, but the facts "
            "add up). An overlooked, late-draft-or-undrafted gamer who seized "
            "an injury opening and played with far more focus and command than "
            "his pedigree suggested. Like Minshew, Daniels wins with "
            "confidence, mobility, and ball security rather than prototype "
            "measurables, the kind of backup who keeps a team afloat and "
            "occasionally steals one it had no business winning. To me, "
            "that&rsquo;s always what organizations want in their backup "
            "quarterback. If he keeps protecting the ball the way he did "
            "against Dallas, he&rsquo;s exactly the sort of feel-good bridge "
            "starter we may see bouncing around from org-to-org, which "
            "isn&rsquo;t a bad career at all in the grand scheme of the "
            "national football league.",

            "## On The Radar",

            "Three more rookies worth circling before this week&rsquo;s slate:",

            [
                "David Bailey, EDGE, New York Jets - Week 5: a monster "
                "breakout with three sacks, nine pressures, and seven tackles "
                "in a 17-12 win over Cleveland, topping the NFL in sacks and "
                "run stops for the week and becoming the fifth player since "
                "1982 with five sacks in his first five career games.",

                "Jacob Rodriguez, LB, Miami Dolphins - Week 5: another "
                "11-tackle afternoon against Cincinnati to push his "
                "league-leading total to 57 on the season, the kind of "
                "tackle-machine production that has been the throughline since "
                "his Texas Tech days.",

                "KC Concepcion, WR, Cleveland Browns - Week 5: the rookie "
                "wideout kept climbing the rookie-of-the-year radar as a "
                "steady contributor in Cleveland&rsquo;s passing game "
                "alongside fellow first-year Denzel Boston.",
            ],
        ],
    ),
    dict(
        slug="fantasy-stock-market-week-6",
        kind="Fantasy",
        title="The Fantasy Stock Market",
        author="Chase Mooney",
        date="Week 6",
        body=[
            {"img": [("stonks.jpg",
                      "The stonks meme, a mannequin in a suit in front of a rising stock chart",
                      "50% 42%")]},

            {"picks": [
                dict(
                    title='Stock Up',
                    sub='Trending in the right direction',
                    rows=[
                        ('steelers', 'Jaylen Warren', 'RB', 'Three straight 100-yard scrimmage games. Finally getting the workload.'),
                        ('buccaneers', 'Bucky Irving', 'RB', 'Volume is real. Becoming a key piece in Tampa&rsquo;s offense.'),
                        ('packers', 'Christian Watson', 'WR', 'His fantasy ceiling continues to rise each week, establishing himself as Green Bay&rsquo;s clear WR1.'),
                        ('patriots', 'Drake Maye', 'QB', '374 yards and 4 TDs in Week 5. The breakout is here.'),
                        ('lions', 'Jameson Williams', 'WR', 'Scored again in Week 5. Confidence and usage are through the roof.'),
                    ]),
                dict(
                    title='Stock Down',
                    sub='Trending in the wrong direction',
                    rows=[
                        ('chargers', 'Justin Herbert', 'QB', 'Five straight games with just one passing TD. Chargers&rsquo; offense is stuck.'),
                        ('giants', 'Cam Skattebo', 'RB', 'Receiving targets are drying up, and Skattebo treats ball security like an optional subscription.'),
                        ('bears', 'Colston Loveland', 'TE', 'Just a guy. The volume isn&rsquo;t there.'),
                        ('chargers', 'Omarion Hampton', 'RB', 'Three-man committee. Too risky to start.'),
                        ('bengals', 'Chase Brown', 'RB', 'Samaje Perine&rsquo;s role is growing. Touchdowns will be hard to come by.'),
                    ]),
            ]},

            {"picks": [
                dict(
                    title='Waiver Wire Watch',
                    sub='Players to add before it&rsquo;s too late',
                    rows=[
                        ('texans', 'Woody Marks', 'RB', 'David Montgomery is injured. Marks handled 15 carries in Week 5.'),
                        ('steelers', 'Germie Bernard', 'WR', '6 catches, 80 yards and 9 targets in Week 5. Seeing real volume.'),
                        ('eagles', 'Darius Cooper', 'WR', 'Three TDs in the last two weeks. Big opportunity while DeVonta Smith is out.'),
                        ('colts', 'Keenan Allen', 'WR', '9 targets in Week 5. Averaging 7.3 per game. Still producing.'),
                        ('jaguars', 'Brenton Strange', 'TE', '14 catches and 163 yards in the last two games. Volume is real (tough matchup vs. HOU, but usage is hard to ignore).'),
                    ]),
                dict(
                    title='Start &rsquo;Em',
                    sub='Confidence plays for Week 6',
                    rows=[
                        ('packers', 'Christian Watson', 'WR', 'WR3 overall. Start him like it.'),
                        ('49ers', 'Brock Purdy', 'QB', 'Washington is not good. That&rsquo;s the analysis.'),
                        ('saints', 'Chris Olave', 'WR', 'Elite matchup vs. the Giants. Should feast.'),
                        ('patriots', 'Drake Maye', 'QB', 'The Jets suck. Massive dual-threat upside.'),
                        ('steelers', 'Jaylen Warren', 'RB', 'Momentum is real. Workhorse role continues.'),
                    ]),
            ]},

            {"picks": [
                dict(
                    title='Sit &rsquo;Em',
                    sub='Players to leave on your bench',
                    rows=[
                        ('chargers', 'Justin Herbert', 'QB', 'Five bad games. Why not make it six?'),
                        ('raiders', 'Kirk Cousins', 'QB', 'Facing Buffalo in Week 6. This could get ugly.'),
                        ('packers', 'Matthew Golden', 'WR', 'I don&rsquo;t give a damn about last week&rsquo;s 100 yards. Too many mouths to feed in Green Bay.'),
                        ('broncos', 'RJ Harvey', 'RB', 'Limited workload and touchdown-dependent.'),
                        ('panthers', 'Jalen Coker', 'WR', 'Nursing a quad injury. Tetairoa McMillan just dropped 45 fantasy points.'),
                    ]),
                dict(
                    title='Buy Low / Sell High',
                    sub='Make the right moves now',
                    rows=[
                        'Buy Low',
                        ('chargers', 'Ladd McConkey', 'WR', 'Injury concerns have tanked his value. The talent and role are still elite.'),
                        ('patriots', 'A.J. Brown', 'WR', 'Fantasy owners have been staring at zeros. Drake Maye is heating up and his WR1 is getting closer to returning.'),
                        ('jaguars', 'Brian Thomas Jr.', 'WR', 'Slow start, but the talent is undeniable. Buy before the breakout.'),
                        'Sell High',
                        ('cowboys', 'Javonte Williams', 'RB', 'The touchdown train can&rsquo;t run forever. Time to cash in.'),
                        ('cowboys', 'George Pickens', 'WR', 'Good production, but CeeDee will be healthy soon. Sell while the value is high.'),
                    ]),
            ]},

            "## Matchup Edge",

            "Defenses allowing the most fantasy points by position, through Week 5, PPR.",

            {"picks": [
                dict(
                    title='Quarterbacks',
                    rows=[
                        ('lions', 'Lions', '27.4'),
                        ('commanders', 'Commanders', '23.2'),
                        ('cardinals', 'Cardinals', '22.6'),
                    ]),
                dict(
                    title='Running Backs',
                    rows=[
                        ('saints', 'Saints', '31.5'),
                        ('packers', 'Packers', '28.4'),
                        ('dolphins', 'Dolphins', '28.3'),
                    ]),
                dict(
                    title='Wide Receivers',
                    rows=[
                        ('bills', 'Bills', '41.0'),
                        ('texans', 'Texans', '41.0'),
                        ('lions', 'Lions', '40.8'),
                    ]),
                dict(
                    title='Tight Ends',
                    rows=[
                        ('lions', 'Lions', '31.9'),
                        ('chiefs', 'Chiefs', '22.6'),
                        ('commanders', 'Commanders', '22.2'),
                    ]),
            ]},

            {"picks": [
                dict(
                    title='Sleepers',
                    sub='Under the radar players who can deliver',
                    rows=[
                        ('patriots', 'Efton Chism III', 'WR', '5 catches for 57 yards on 6 targets in Week 5. Drake Maye is creating opportunities.'),
                        ('bills', 'Keon Coleman', 'WR', 'Low IQ. High touchdown upside.'),
                    ]),
                dict(
                    title='Bold Predictions',
                    sub='Outrageous takes that could actually hit',
                    rows=[
                        ('buccaneers', 'Emeka Egbuka', 'WR', 'Torches Pittsburgh&rsquo;s secondary. Tampa wins by two touchdowns.'),
                        ('seahawks', 'Seahawks D/ST', 'D/ST', 'Forces four turnovers and leads the way to victory in Colorado.'),
                        ('49ers', 'Christian McCaffrey', 'RB', 'Turns back the clock with his first 30-point game of the season. Two receiving touchdowns.'),
                    ]),
            ]},
        ],
    ),
    dict(
        slug="week-5-bills-rams",
        kind="Game of the Week",
        title="Buffalo 37, Los Angeles 34",
        author="Adam Long",
        date="Week 5",
        teams=("bills", "rams"),
        records=("4-1", "2-3"),
        venue="SoFi Stadium, Inglewood, California",
        body=[
            {"img": [("bills-rams-ot.jpg",
                      "Buffalo teammates lift Tyler Bass after his "
                      "game-winning field goal",
                      "50% 32%")]},

            "11 total lead changes on Monday night in what was undoubtedly "
            "the most chaotic and exciting football game of the week, and "
            "probably the best game of the year so far. In a marquee matchup "
            "between two preseason Super Bowl favorites that have looked less "
            "surefire than we expected through four weeks of our young "
            "season, we the fans got our money&rsquo;s worth and more from "
            "this one. This contest pitted our league&rsquo;s last two MVP "
            "award winners against each other in Buffalo&rsquo;s Josh Allen "
            "and LA&rsquo;s Matthew Stafford, and both quarterbacks fully "
            "backed up their status as two of the game&rsquo;s absolute "
            "best.",

            "Let&rsquo;s dive in. This one was riveting right from the "
            "opening kick, where Buffalo&rsquo;s Ray Davis nearly cribbed it "
            "off the hop on a 70-yard kick return. Buffalo&rsquo;s offense "
            "stalled in the red area and were not able to fully capitalize "
            "off the explosive, but K Tyler Bass (keep this legend in mind "
            "for later) tacked on three points for the Bills. The Rams&rsquo; "
            "K Harrison Mevis (keep this legend in mind for later, but for "
            "different reasons) missed his first field goal attempt on "
            "LA&rsquo;s long opening drive, and Allen and the Bills drove "
            "down the field and again added another three points. Stafford "
            "responded with a short strike to WR Davante Adams for a "
            "touchdown, which was promptly answered by Buffalo in a 17-yard "
            "RB James Cook touchdown trot.",

            "We went to the half with a six point Buffalo lead, a game that "
            "was tight but not as explosive as we may have predicted, and "
            "then all hell broke loose in the last 35 minutes. After an early "
            "RB Blake Corum touchdown dive for LA, back to back three and "
            "outs for the offenses opened the floodgates. Six straight "
            "touchdown drives ensued. It was answer after answer, with both "
            "quarterbacks putting their teams on their backs, a high-powered "
            "slugfest in which neither offense would be denied. After a late "
            "would-be game-winning touchdown run from Cook, Buffalo took the "
            "lead at 34-27, and booted the ball back to Stafford with a "
            "minute and a half remaining. The former first overall pick from "
            "1958 drove his team down the field with authority, dissecting "
            "the Buffalo secondary with surgical precision on throw after "
            "throw until finally punching it into the end zone courtesy of RB "
            "Kyren Williams to tie the game at the end of regulation.",

            "We go to extra innings! Buffalo received the opening kick, and "
            "wasted no time getting the ball to WR Khalil Shakir, who nearly "
            "broke free and scored on the first drive if not for what "
            "might&rsquo;ve been a game-saving tackle by LA S Kamren "
            "Kinchens. On the very next play, Cook put the ball on the turf "
            "and the Rams recovered. Shades of Cam Skattebo. Please God "
            "don&rsquo;t make me talk about that game anymore. Heartbreak for "
            "Bills fans, many of whom would not be blamed for switching off "
            "their television sets/laptops/phones at this point, as it was "
            "sudden death now, and Stafford was as hot as anyone in LA not "
            "named Jim Harbaugh. Stafford commanded his offense down the "
            "field, close enough to set up another Mevis field goal attempt "
            "to steal the win from the Bills. However, the stars aligned for "
            "Bills Mafia, and Defensive Player of the Year candidate Greg "
            "Rousseau got one of his big meaty paws on the football and "
            "blocked the kick! Vindication for Cook! Josh Allen promptly put "
            "the team on his back (literally, he gained 32 of the "
            "Bills&rsquo; 35 yards on that final drive with his legs), before "
            "Bass split the uprights from 45 yards out and won the game. An "
            "instant classic in LA, and Josh Allen&rsquo;s first ever "
            "overtime victory. I did a double-take at that one too, "
            "don&rsquo;t worry.",
        ],
    ),
    dict(
        slug="dynasty-prospects-2027",
        kind="Guest Column",
        title="Three Dynasty Prospects to Watch for in 2027",
        author="Daniel Brents",
        date="2027 Draft",
        body=[
            {"img": [("duff-rutgers.jpg",
                      "A Rutgers receiver stretches for a pass as a Penn "
                      "State defender falls away",
                      "55% 35%")]},

            "It is never too early to begin thinking about the 2027 NFL "
            "Draft. A highly esteemed class of skill position players led by "
            "what we believe to be a generational prospect in Jeremiah Smith, "
            "but what kind of sports advisor would I be if I told you to make "
            "sure Jeremiah Smith is on your radar? Let me dive a little "
            "deeper and make sure these three guys are players you are aware "
            "of.",

            "## KJ Duff, WR, Rutgers",

            "KJ Duff is not a sleeper by any means, but the 6&rsquo; 6&rdquo; "
            "225-pound wideout will not get the same national recognition as "
            "players like Smith, Coleman, or RCW. Duff is currently ranked "
            "4th in receiving yards with an impressive slash of 33/628/7. "
            "Watch the tape; Duff rarely has to utilize his massive frame as "
            "his above-average speed and solid route running allows him to "
            "create separation with ease.",

            "<strong>NFL Comparison:</strong> Drake London, a big-body WR "
            "that can run the full route tree.",

            "<strong>Ideal NFL Team:</strong> Seattle Seahawks, a team in "
            "need of a WR2 who can stretch the field for JSN.",

            "## Isaac Brown, RB, Louisville",

            "Speed kills, baby. Brown is the fastest RB in the 2027 NFL "
            "class, and his breakaway speed leads to massive chunk plays. "
            "Against Florida State, Brown went for 235 yards on 17 carries, "
            "scoring twice. Brown had a thousand-yard season with Louisville "
            "in 2024, but slightly regressed in 2025. The big RB names in "
            "this class are out of the SEC, but with Hardy likely returning "
            "to Missouri, Brown will likely shoot up the board.",

            "<strong>NFL Comparison:</strong> De&rsquo;Von Achane, one cut "
            "running back with elite speed.",

            "<strong>Ideal NFL Team:</strong> Baltimore Ravens, a nightmare "
            "of a pace switch up between an aging Henry.",

            "## DJ Vonnahme, TE, Iowa",

            "Who doesn&rsquo;t like an Iowa TE? A good old-fashioned tight "
            "end factory from Iowa has produced another NFL prospect. DJ is "
            "listed at 6&rsquo; 4&rdquo;, 240-pound which is on the smaller "
            "side of this year&rsquo;s TE class. I believe he fits the mold "
            "of the modern TE, one who is built for route running and less "
            "for goal line sets. DJ is a great blocker, as are almost all "
            "Iowa tight ends, but his strong point is his versatility as a "
            "pass catcher. He can catch passes out of the backfield, on the "
            "line of scrimmage, or even in the slot.",

            "<strong>NFL Comparison:</strong> Dalton Schultz, a useful "
            "matchup asset that can be reliable out of multiple formations.",

            "<strong>Ideal NFL Team:</strong> Kansas City Chiefs, time to "
            "replace Kelce with a versatile vertical threat TE.",
        ],
    ),
    dict(
        slug="nirv-column-around-the-league",
        kind="The Nirv Column",
        title="Around the League",
        author="Noah Irving",
        date="2026 Week 5",
        body=[
            {"img": [("nirv5-penguins.jpg",
                      "Two gentoo penguins walking across the snow",
                      "50% 40%")]},

            'First and foremost, if the Washington State Cougars decide to '
            'trot out Pinnick again at ANY point this year, we&rsquo;ll '
            'bring J6 to Pullman directly into Kirby Moore&rsquo;s office.',

            'Now that that is out of the way, welcome to yet another '
            'rendition of the Nirv Column. We decided to take a bit of a '
            'different approach this week, and actually talk some ball. '
            'Fret not, I&rsquo;m not the one doing the talking. Instead, we '
            'took to the streets, to see what other NFL fans around the '
            'league are feeling about their team. Editor&rsquo;s note: '
            'these questions were asked prior to the week 5 games playing '
            'out. I&rsquo;m sure we would have some updates if we followed '
            'up after Sunday&rsquo;s batch of crap.',

            'I wanted to get a quick pulse check after a few games under '
            'our belts. Below are some answers from different fans around '
            'the league, to the questions everyone has been wondering:',

            'Do you like where your team is at right now? What changes, if '
            'any, would you make?',

            'What is the best red food?',

            '(Second editor&rsquo;s note: in case you haven&rsquo;t heard '
            'already, they found a new species of penguin. Check &rsquo;em '
            'out <a '
            'href="https://www.bbc.co.uk/newsround/articles/cm93vrgkrvx4o" '
            'target="_blank" rel="noopener">here</a>.)',

            'Now, to hear what you all have to say on the state of your '
            'teams:',

            '## Huber K (Chicago Bears)',

            'I love that the Bears are still able to win games with where '
            'they are at right now. Of course I would love to see Caleb '
            'Williams out there but the offense appears efficient under Ben '
            'Johnson even without him. Our defense has shown signs of being '
            'much better than last year. We led the league in takeaways but '
            'the points allowed were killing us. Which after the Panthers '
            'game I thought was still going to be an issue. I&rsquo;d say '
            'if I were to rate it out of 10, I&rsquo;d probably go 6.5/10 '
            'given that I want Caleb out there and I&rsquo;ll probably '
            'never forgive Sam Roush.',

            'Best red food: Strawberries are definitely up there for me but '
            'if I could pick anything probably Chamorro Empanadas, '
            'they&rsquo;re pretty red/orange in comparison to traditional '
            'empanadas.',

            '## Spencer T (Las Vegas Raiders)',

            'How do I like where my team is at. Happy? Yes. Furious? Also '
            'yes. Being 3-1 as a Raiders fan is weird because every win '
            'still feels like a hostage situation. Back-to-back special '
            'teams turnovers is the football equivalent of setting your own '
            'kitchen on fire then being shocked there&rsquo;s smoke in the '
            'house. We literally gift-wrapped points for the Chiefs. You '
            'can&rsquo;t spot Mahomes opportunities and expect him to '
            'politely decline. That said, Kirko Chainz has me believing '
            'again. Klint Kubiak&rsquo;s offense actually looks like it was '
            'designed by people who have watched football before. For the '
            'first time in a long time, the Raiders look competent, which '
            'honestly might be the scariest part. So yeah, I&rsquo;m loving '
            'where we&rsquo;re at. If we could stop treating special teams '
            'like a weekly charity event, I&rsquo;d be even happier.',

            'Spencer then went on to describe his intramural softball team:',

            'For my softball league teams, I&rsquo;m somehow both happy and '
            'annoyed. My Tuesday men&rsquo;s team (Pitches be Crazy) '
            'finished 3rd, which sounds great until you realize we '
            'absolutely should&rsquo;ve finished 1st. A couple of crappy '
            'innings turned us ahead 4 runs to losing by 2. It&rsquo;s like '
            'getting a bronze medal after tripping over your own shoelaces '
            'on the way to gold. It&rsquo;s sad because it wasn&rsquo;t '
            'even pitches that were crazy, it was poor fielding in routine '
            'plays. My Wednesday co-ed team (Battered Souls) went '
            'undefeated all season, so naturally our reward was&hellip;not '
            'getting to play in the playoffs because of scheduling '
            'conflicts. Apparently our toughest opponent this year '
            'wasn&rsquo;t another team, it was a damn calendar. If I could '
            'change anything? I&rsquo;d like a scheduling coordinator who '
            'understands that adults have jobs, families, and about 17 '
            'other commitments beyond chasing a yellow ball around a '
            'diamond. Overall though, one team finished 3rd when they '
            'should have been 1st, and the other never lost a game. '
            'I&rsquo;ll take it. I just wish our season didn&rsquo;t end '
            'because we got defeated by logistics instead of another team.',

            'Best red food: I&rsquo;ve always said Italian is something I '
            'think I could eat every day for the rest of my life but as '
            'I&rsquo;ve gotten older the red sauces have started haunting '
            'me and popping Pepcid and Tums like it&rsquo;s Halloween '
            'night. The indigestion is too much so I prob lean towards '
            'steak or burgers although it&rsquo;s technically more pink '
            'than red I like medium rare so some red there and then paired '
            'with a nice Cab. I did make Brook a nice stuffed bell pepper '
            'chicken parm that was very delicious but haunted me later.',

            '## Justin B (Denver Broncos)',

            'Thanks for the opportunity to answer such an important '
            'question.',

            'Looking at the state of the Denver Broncos so far this season '
            'I would say I&rsquo;m underwhelmed. The defense has been good '
            'but not top 3 as expected. Granted they have played a very '
            'difficult schedule to open the year. A lot rides on Pat '
            'Surtain getting healthy.',

            'The offense has basically been a middle school offense. No '
            'down field throws. So safe. So conservative. No points. Sean '
            'needs to take back the play calling. Bo showed last year he '
            'can make things happen and put up points if you let him go for '
            'it. Sure there will be mistakes but he also has more game '
            'winning drives than almost everyone in the league over the '
            'last 5 years or so. I&rsquo;d rather lose taking some shots '
            'than lose running RB flat and 8 yard crossing routes.',

            'Not a supey year like I hoped sadly. Not sure where they go '
            'from here to crack into that level.',

            'Best red food: Alaskan King crab. Gail said Twizzlers.',

            '## Michael C (Chicago Bears)',

            'Absolutely. I was excited for the offense and dreading '
            'watching the defense going into the year. The offense has '
            'surpassed or at the very least met high expectations, which '
            'includes games with 2 different backup quarterbacks. And then '
            'the defense has been playing much better than I expected. Week '
            '1 was a rough go, but since, they&rsquo;ve been an average to '
            'above average defense while limited talent wise. I still want '
            'them to add a big name and some depth in the front 7, but I '
            'cannot complain about how they have looked. If the offense '
            'keeps this pace, an average defense will be enough for the '
            'Bears to be at least interesting in the playoffs. I had never '
            'experienced Bears coaches that can elevate both sides of the '
            'ball to this level but Ben Johnson and Dennis Allen have been '
            'unbelievable. Not necessarily saying they&rsquo;re a top Super '
            'Bowl contender this year but I&rsquo;m very excited for the '
            'next few years with this team.',

            'Best red food: Lasagna.',

            '## Cole F (Washington State Cougars)',

            'First on the agenda, exchange Matt Miller&rsquo;s headset for '
            'a vacuum, he would be more of a benefit to the team cleaning '
            'the locker room rather than calling plays. Second, seems like '
            'Pinnick might have some dirt on Kirby Moore (only reason I see '
            'why he hasn&rsquo;t been benched) so pull a little Tonya '
            'Harding and get him out of commission. Third, see how offense '
            'looks against Utah State but if it looks the same as before '
            'complete overhaul and bust out the good ol triple option with '
            'Duggar. Absolutely hate where we&rsquo;re at right now.',

            'Best red food: Hmm, maybe a good bolognese with pasta if '
            'that&rsquo;s pushing the red agenda, salsa is another one that '
            'comes to mind.',

            '## Paul E (LA Chargers)',

            'No I do not. The game has passed Jim by. The 4th down decision '
            'making is archaic, the press conferences are a mess. He '
            'genuinely looks like he has no idea what&rsquo;s going on up '
            'there. The hallmark of a Jim Harbaugh football team is '
            'supposed to be toughness and mistake free football. The '
            'Chargers are a disaster operationally, the interior of the '
            'O-Line has been neglected for years, and he hired an offensive '
            'coordinator that was supposed to elevate a top 5 talent at '
            'quarterback, and instead he changed his footwork and tried to '
            'turn him into a timing anticipation thrower. Joe Hortiz is '
            'cocky in press conferences when he hasn&rsquo;t hit on a draft '
            'pick not named Joe Alt in three years. Tear the entire thing '
            'down and sell the team while they&rsquo;re at it.',

            'Best red food: This is New Mexico as fuck, but carne adovada '
            'with red chile.',

            '## Adam L (Washington Commanders)',

            'I could probably answer this question with nuance, I could '
            'probably answer this question with a million different things '
            'that have gone right and gone wrong over the last three '
            'seasons (and I will), but to start off I will answer this '
            'question with a fairly firm and resounding No. Although, to be '
            'fair, as a lifelong fan of the Washington Redskins/Football '
            'Team/Commanders, I have never really ever been able to answer '
            'Yes to this specific question. I can remember two times '
            'specifically in which I remember being able to answer in the '
            'affirmative, once during the 2012 season, when we were riding '
            'high off the dazzling rookie season of RGIII, and once in '
            '2024, when we rode a different rookie QB all the way to the '
            'NFC championship in a run nobody outside of Ashburn '
            'could&rsquo;ve possibly predicted.',

            'After that beautiful run in Jayden Daniels&rsquo; rookie year, '
            'where we defied all odds and he brought us from a 4-13 2023 '
            'campaign to a 14-6 season and one game from our first Super '
            'Bowl appearance since 1992, things have been tenuous in the '
            'nation&rsquo;s capital. Our front office spent their first '
            'offseason post-NFC championship building the wrong way, where '
            'GM Adam Peters put a premium on signing free agents from '
            'yesterday in order to build around the now second-year signal '
            'caller. See Deebo Samuel, Von Miller, and Marshon Lattimore. '
            'These signings weren&rsquo;t disastrous, as Miller was our '
            'sack leader last year (I know, ouch) and Samuel was largely '
            'serviceable when he was available. We won&rsquo;t talk about '
            'Lattimore. The most notable problem with this team has been '
            'building through the draft (an issue inherited from previous '
            'head coach Ron Rivera, who did not hit on a single first-round '
            'draft pick during his four-year tenure), although the last two '
            'classes look much better than in years past. Last year saw the '
            'additions of a starting tackle (Josh Conerly), a starting '
            'corner (Trey Amos, will be elite when he returns from injury, '
            'had a great rookie year), and a starting running back (Bill '
            'Croskey-Merritt). This draft was fine, but 2026 looks to be '
            'even better with the most notable addition of LB Sonny Styles '
            'from Ohio State, who we selected with the seventh overall '
            'pick. He is probably the brightest spot on this team as of '
            'Week 4 of the 2026 season.',

            'So with these relatively successful draft classes recently, '
            'you might wonder why my outlook seems so sour, especially for '
            'a team that has so recently gone deep into the postseason. '
            'This roster is not good. Injuries are rampant, and significant '
            'injuries to a team whose roster isn&rsquo;t deep enough in the '
            'first place are a death sentence to any team, let alone a '
            'squad that won five games in 2025. Outside of Daniels, '
            'McLaurin, Tunsil, Cosmi, and Amos, the lack of star power '
            'leaves too much to be desired, especially considering that all '
            'five of those previously mentioned players, who are probably '
            'the five best players on the team, are currently injured. '
            'Daniels, who is the primary superstar, is the one that makes '
            'fans the most nervous, as he missed 10 games last year in some '
            'capacity and will probably miss his third game of the year on '
            'Sunday already. JD5 is an incredible football player, but '
            'anyone who knows the NFL knows that the best ability is '
            'availability, and if your best player(s) can&rsquo;t get on '
            'the field week in and week out, then you don&rsquo;t really '
            'have a competitive pro football team.',

            'I really hope that these guys can get back on the field soon, '
            'especially with how weak the division looks this year, but '
            'starting the year off once again bitten by the injury bug and '
            'holding a 1-3 record does not inspire much confidence. '
            'Hopefully I can eat my words when Jayden comes back in Week 5 '
            'against the Giants, goes for 6 total touchdowns en route to an '
            'MVP season. What&rsquo;s being a fan if you&rsquo;re not '
            'smoking at least a little bit of hopium?',

            'Best red food: pizza. Or any big red bug.',

            '## Jacob C (Seattle Seahawks)',

            'As far as the Seahawks I do like where we are at for the most '
            'part, pretty tough to critique the defending champs but if I '
            'had to I would like to see Shaheed getting some more action '
            'with teams only trying to take away JSN more and more. And '
            'clean up penalties to keep the defense fresh. And I&rsquo;d '
            'bring back the white throwbacks like yesterday.',

            'We then asked Jacob about the team he coaches for, the Ephrata '
            'Tigers:',

            'As far as Ephrata I think we&rsquo;re in an interesting spot, '
            'numbers have been going down the last couple years but not '
            'necessarily a football issue, seems that&rsquo;s the case for '
            'youth sports all around us so need to get that fixed somehow. '
            'Our program in particular I think needs a revamp, seems to be '
            'getting a tad stale so looking into redesigning the playbook '
            'and practice structure for next year.',

            'Best red food eh? Basic bitch but I go crazy for lasagna.',

            '## Alex H (Seattle Seahawks)',

            'I sure liked how the Seahawks looked week 1&amp;2 more than '
            '3&amp;4. We can easily chalk that up to RB &amp; safety '
            'injuries, and Sam Darnold being shaky sure. But what I need to '
            'see this next week against SF offensively is solidifying our '
            'WR2. JSN is on a generational run, but I am really looking for '
            'Horton or Shaheed to take over this divisional showdown. We '
            'have been getting KILLED on 3rd and long all year, I need to '
            'see a WR2 step up and make some plays. If the run game '
            'isn&rsquo;t going to be there this year, we need to make up '
            'for it with all the talent we have in WR depth, because what '
            'we&rsquo;ve seen so far ain&rsquo;t cutting it.',

            'Best red food: Strawberries. Including that one strawberry '
            'candy. Also strawberry pop tart. Mmmmm.',

            '## Reece R (video games)',

            'Not an easy task but I think we have a winner for favorite '
            'game and only one super small change. I think we have to break '
            'it down into a few categories a little bit though.',

            [
                'Story',
                'Gameplay (how fun is it to just run and jump around)',
                'Replay-ability',
                'Nostalgia',
                'Hours of fun',
            ],

            'Hands down the winner for me has to be Halo Reach. I thought '
            'back on a lot of fun I&rsquo;ve had playing games over the '
            'years but something about Halo Reach always stuck with me. The '
            'way Bungie was in the flow state by the 4th halo game is '
            'something I feel like we might never see again in our '
            'lifetime.',

            'Halo 1 changed shooter games forever, Halo 2 was the '
            'grandfather of Xbox Live multiplayer gaming (plus dual SMGs) '
            'then they drop Halo 3 on us with the best multiplayer and '
            'create Forge mode. So Halo Reach has to now follow up possibly '
            'the greatest trilogy in gaming with one of the most iconic '
            'main characters ever.',

            'Luckily Bungie delivered with the final Halo game they ever '
            'made and gave us a masterpiece. Something about that reveal '
            'that a team of the coolest 6 Spartans are the only reason '
            'humanity even had a chance with good ole Master Chief. I can '
            'still remember how shocked I was after watching each of the '
            'Noble team deaths (besides Jun, I&rsquo;m pretty sure he got '
            'away after Halsey gives Jorge Cortana) Jorge throwing you back '
            'to earth out the side of Covenant ship that blows up only to '
            'reveal 1000 more. Or when Kat gets sniped out of nowhere mid '
            'sentence. Commander went out like a badass just to give you a '
            'few extra seconds and then the boy Emile taking out ships for '
            'you until the last possible minute. Then that last mission '
            'Lone Wolf where you realize as a kid there is no winning this '
            'game and the win was getting Cortana off the planet, and then '
            'they just hit you with that helmet sitting in the mud with the '
            'mountain in the background, absolutely masterpiece.',

            'That&rsquo;s just for story and then we get into why this game '
            'really wins and that&rsquo;s because it sweeps the last 4 '
            'categories. Sure Minecraft is fun but Halo Reach&rsquo;s forge '
            'mode gave me and boys hundreds of hours of fun and that same '
            'feeling you get in Minecraft.',

            'Then you get the buttery gameplay and the addition of the '
            'armor upgrades. Nothing like sending your decoy out in swat '
            'just to see someone walk right in front of you for the '
            'cleanest headshot ever. Still to this day no multiplayer game '
            'competes with the fun I had getting a 20 piece in Halo Reach '
            'swat. It still has insane replay-ability too. Every time I go '
            'back I can get into a lobby or even just run a campaign '
            'mission for a shot of nostalgia.',

            'I think hours of fun and nostalgia go hand in hand too. There '
            'was something incredible about the way me and the boys could '
            'lock into a forge build for hours on end. The amount of mazes '
            'and obstacle courses we made and tested for what seemed like '
            'weeks on end was some of the best times I&rsquo;ve ever had '
            'gaming. Then there&rsquo;s going on Live with a headset and '
            'talking crazy shit playing 4 player split screen. Or every '
            'time we would play 4 player split screen and get mad because '
            'the god damn kill feed would go directly over your gun sights. '
            'And then the whole world of firefight was hours of more fun '
            'when the other stuff finally got old. The rotation in this '
            'game was crazy and it just never got old, nothing like it and '
            'don&rsquo;t think there ever can be again.',

            'Only change I would make to this masterpiece is to make '
            'leveling up easier because god damn that was a grind, '
            'otherwise 10/10 RIP Bungie made Halo games.',

            'Best red food: Easy&hellip;Honeycrisp apple.',

            '## Shawn P (LA Rams)',

            'Don&rsquo;t love where the Rams are at but don&rsquo;t hate '
            'it. They are one bad PI call away from being 3-1.',

            'As long as Myles Garrett comes back healthy we should be in '
            'good shape for down the stretch. McDuffie is a beast. And the '
            'offense should be clicking finally now that Puka is back.',

            'Best red food: Strawberries.',

            '## And there you have it',

            'Some great insight from around the league. We&rsquo;ll follow '
            'up with these guys in a few weeks, to get an update on their '
            'teams. Until then, just be thankful you aren&rsquo;t an Eagles '
            'or a Commanders fan. And don&rsquo;t get me started about the '
            'Chargers (sorry Paul E from New Mexico. At least you have the '
            'Ducks!)',
        ],
    ),
    dict(
        slug="dan-quinn-shadow-realm",
        kind="Column",
        title="Dan Quinn Must Be Banished to the Shadow Realm",
        author="Adam Long",
        date="Week 5",
        team="commanders",
        body=[
            {"img": [("dan-quinn.jpg",
                      "Dan Quinn at the podium after the tie with the Giants",
                      "50% 28%")]},

            "So, fair warning here with this one. If you&rsquo;re coming to this "
            "article expecting objective coverage or unbiased analytics "
            "pertaining to the Week 5 matchup between the Washington Commanders "
            "and the New York Giants, today, that is absolutely not what "
            "you&rsquo;re going to get. I am a diehard Washington football fan, "
            "and even through the trials and tribulations of the last two "
            "decades, I don&rsquo;t think I&rsquo;ve ever been more disgusted by "
            "this team than I was with their loss today. Yes. I know it was a "
            "tie. But don&rsquo;t get it twisted, this was a LOSS. A big fat L. "
            "We had every single opportunity to beat an inferior opponent today "
            "and squandered every single one of them. It&rsquo;s not going to go "
            "on the record as a loss, and yes, the NFC East is the most "
            "hilariously hapless division in football so the season is not "
            "officially over. But this is as pathetic of an ending to a "
            "professional football game that you&rsquo;re ever going to see "
            "watching this game.",

            "Now, I don&rsquo;t want to go too hard on any player or players in "
            "particular here, because I thought individually, we had some pretty "
            "stellar performances today. The highlight was obviously quarterback "
            "Jayden Daniels, who had one of his most dynamic games of his young "
            "career. He was effective throwing the football and moving the "
            "chains and scored on two electric long touchdown runs. The defense "
            "was all-world for the first three quarters, and I specifically want "
            "to call out cornerback Amik Robertson, who through five weeks is "
            "one of the most impactful coverage guys in the NFL. However, the "
            "Commanders snatched defeat from the jaws of victory today due to "
            "the complete and utter ineptitude of this kindergarten coaching "
            "staff.",

            "First off, Daronte Jones. What in the name of God are you doing out "
            "there? You called a great game defensively until it mattered. 10 "
            "total points allowed through 52 minutes. That&rsquo;s excellent. "
            "Then you called soft zone coverages, got too conservative with your "
            "blitz packages, and allowed JAMEIS WINSTON to go down the field and "
            "dice your defense apart three straight times for touchdowns to "
            "allow the Giants to rally back from down 27-13 with 8 minutes "
            "remaining. How the hell do you leave Isaiah Likely alone on "
            "seemingly every single play? He had a CAREER high in catches today. "
            "Also, Daronte, here&rsquo;s a fun stat for you. Mikey Sainristil is "
            "5&rsquo;9&rdquo;. Malik Nabers is 6&rsquo;0&rdquo;. I don&rsquo;t "
            "know if you&rsquo;re a big math guy, but that&rsquo;s a difference "
            "of three inches. That&rsquo;s a lot! Maybe don&rsquo;t line up our "
            "most beleaguered corner on one of the most dynamic young receivers "
            "in the game in a third and long (nice) situation in the red area. "
            "We looked completely lost out there defensively when it mattered, "
            "and that falls to you.",

            "Daronte, you&rsquo;re guilty, but you&rsquo;re not the only one. "
            "David Blough, are you listening? Let me tell you something about "
            "football, and offensive playcalling in general. When a defense is "
            "blitzing you (a blitz is where a defense sends more than three or "
            "four guys on a pass rush, in case you didn&rsquo;t know), you can "
            "still be effective in your air attack by calling quick passes. "
            "Think stuff that develops quickly, like screens or slants. What you "
            "don&rsquo;t want to do is call long developing play-action deep "
            "passes when the Giants are sending seven to eight guys on every "
            "passing down. What you REALLY don&rsquo;t want to do is continue to "
            "call those plays on five consecutive drives when you need to score "
            "points, even after those plays obviously continue to not work.",

            "OK, OK, so those are just the coordinators. What about the big "
            "boss? The head honcho? Mr. 28-3 himself? Dan Quinn, you must be "
            "fired immediately. Not tomorrow morning, not at the bye, not in the "
            "offseason. Tonight. Don&rsquo;t even let him leave the stadium with "
            "his job. Now we played poorly in the fourth quarter today, and we "
            "had a lot of opportunities to win and lose this game until the last "
            "fifty seconds. I have never seen a more idiotic sequence of events "
            "than what occurred at the end of this game, and the blame falls "
            "squarely with Mr. Quinn in that regard. You are the head coach. The "
            "buck stops with you. Yes, Jayden and the rest of the offense were "
            "sorely lacking situational awareness in the final minute. But we "
            "had the ball right outside the red area with a minute left to go, "
            "and we didn&rsquo;t win the football game. We didn&rsquo;t miss a "
            "kick to tie. We didn&rsquo;t even TRY. When you have the ball in a "
            "sudden death situation like that and the kick becomes a chip shot, "
            "YOU KICK THE FUCKING FIELD GOAL. You got too cute with it, and "
            "didn&rsquo;t communicate Pop Warner-level clock-management stuff to "
            "your players and assistants.",

            "Today is October 11, 2026. Dan Quinn was fired by the Atlanta "
            "Falcons on October 11, 2020. Do you remember any other poor clock "
            "management situations from his tenure in the big A? I do. Quinn has "
            "been saddled with a football curse since the comeback in the Super "
            "Bowl, and we will never achieve real success with him leading this "
            "team. I&rsquo;m sorry Dan, you really do seem like a nice guy. And "
            "2024 was awesome, but I give most of the credit to Jayden on that "
            "one. I cannot and will not put up with this week after week, we "
            "have been an absolute dumpster fire since the NFC Championship "
            "game, and you and the front office have seemingly done nothing to "
            "ameliorate the multiple problems on this roster.",

            "Daronte and David, I recognize that you two are in your first "
            "year calling plays, so I&rsquo;ll let you off the hook this time "
            "and give you time to develop. There are plenty of things I&rsquo;m "
            "seeing from both units that were really encouraging. I&rsquo;m just "
            "angry. You know, hurt people hurt people, and all that.",

            "Josh Harris. Make the call. Bring Sean McDermott in, and banish "
            "Quinn to the shadow realm.",
        ],
    ),
    dict(
        slug="rookie-radar-carnell-tate",
        kind="Rookie Radar",
        title="Carnell Tate, WR, Tennessee Titans",
        author="Noah Labao",
        date="Week 4",
        team="titans",
        body=[
            {"img": [("carnell-tate.jpg",
                      "Carnell Tate turns upfield after a catch in a Titans "
                      "road white")]},

            {"quote": "&ldquo;If we keepin it a buck right now, we ass&rdquo;",
             "cite": "Cam Ward"},

            "Three quiet weeks had the fourth overall pick looking like a slow "
            "burn. Then Baltimore showed up, and Carnell Tate turned the Titans "
            "loose. He torched the Ravens&rsquo; secondary for nine catches and "
            "145 yards on 12 targets, the most receiving yards by any rookie in "
            "a single game this season, and tied A.J. Brown&rsquo;s franchise "
            "record for a Titans rookie in the process. He drew a fistful of "
            "penalty flags on top of it, bullying defensive backs who had no "
            "answer for his athleticism and length (pause). It wasn&rsquo;t "
            "flawless, two fumbles, one lost, and he&rsquo;s still chasing his "
            "first NFL touchdown, but the breakout was undeniable. For an "
            "organization that has been in not only hell, but whatever is lower "
            "than hell, since coming one yard short of a Super Bowl "
            "championship 26 years ago, this is an overall win for the "
            "development of the Tennessee Titans.",

            "## College Bio: Ohio State Buckeyes (2023 to 2025)",

            "Tate&rsquo;s path in Columbus was a slow climb to stardom. Sitting "
            "fourth in a WR corps behind Marvin Harrison Jr., Emeka Egbuka and "
            "Julian Fleming (future trivia answer) is not the easiest ladder to "
            "climb for playing time in Columbus, Ohio. Across three seasons "
            "though he caught 121 passes for 1,872 yards and 14 touchdowns over "
            "39 games, saving the best for last. His 2025 campaign was the "
            "signature: 51 grabs for 875 yards and nine scores at better than "
            "17 yards a catch, powering a Buckeyes squad that reached the Big "
            "Ten title game and the College Football Playoff quarterfinals. He "
            "paired production with the polish of a technician, a crafty route "
            "runner with a catch radius and body control that make contested "
            "balls look routine, and he carried an OSU Scholar Athlete nod "
            "along the way.",

            "## High School Recruiting Profile: IMG Academy (Bradenton, FL)",

            "Tate arrived at the next level with the hype already blaring. A "
            "Chicago kid who began his prep career at Marist High School, he "
            "decamped to IMG Academy in Florida after COVID shut down his "
            "junior season in the city, and promptly turned himself into one of "
            "the most coveted recruits in the country. He finished as a "
            "five-star, the No. 22 overall prospect in the 2023 class and, by "
            "Rivals&rsquo; reckoning, the top wide receiver in it, collecting a "
            "reported 37 scholarship offers before picking Ohio State over the "
            "likes of Alabama, LSU, Tennessee, and Arizona following a "
            "half-dozen trips to Columbus.",

            "The frame fits the pedigree: a long 6-foot-2, 192 pounds with "
            "oversized 10-plus-inch hands, and a catch radius that lets him win "
            "above the rim on the boundary against modern 6&rsquo;0+ "
            "professional corners.",

            "## Scheme Fit: Why He Works in Tennessee",

            "Tennessee needed a true alpha on the outside, and Week 4 was the "
            "clearest glimpse yet of why they spent the No. 4 pick to get one. "
            "Tate stretches the field and expands the strike zone for his "
            "quarterback, the kind of big-bodied downfield winner who turns "
            "50-50 balls into completions and marginal throws into "
            "pass-interference flags. Offensive coordinator Brian Daboll has a "
            "receiver who can line up outside, high-point the football, and "
            "move the chains against single coverage, and the target volume (a "
            "dozen looks against Baltimore) says the staff already trusts him "
            "as the focal point. Cleaning up the ball security is the next box "
            "to check, but the role is his.",

            "## Similarity Comp: Calvin Ridley",

            "Think Calvin Ridley: a first-round technician out of a blue-blood "
            "program who made his living on route craft rather than raw size. "
            "Ridley arrived in the league with a near-identical frame, right "
            "around 6-foot-1 and 190 pounds, and quickly became the kind of "
            "receiver who manufactures separation with tempo, footwork, and "
            "sharp breaks, then stacks big games on top of each other once a "
            "quarterback trusts him. Tate plays from the same playbook. "
            "He&rsquo;s at his best setting up defensive backs at the stem and "
            "winning late, and his length gives him a little extra margin at "
            "the catch point. If he keeps cleaning up the ball security, a "
            "Ridley-style run of 1,000-yard seasons is a reasonable ceiling for "
            "Tennessee&rsquo;s new focal point.",

            "## On The Radar",

            "Three more rookies worth circling before this week&rsquo;s slate:",

            [
                "Arvell Reese, LB, New York Giants - Week 4: nine solo tackles, "
                "a tackle for loss, three pass breakups, and his first career "
                "interception against Arizona, a 90.5 PFF grade that led all "
                "rookies and earned the official Pepsi Rookie of the Week.",

                "Denzel Boston, WR, Cleveland Browns - Week 4: 4 catches for 89 "
                "yards including a 60-yard strike (Cleveland&rsquo;s longest "
                "play of the year), running his league-leading rookie total to "
                "284 receiving yards.",

                "Gabe Jacas, ED, New England Patriots - Week 4: three tackles "
                "and relentless pressure in the win over Buffalo, grading out "
                "as one of the top edge rushers of the week (behind only Abdul "
                "Carter and Dallas Turner) while bullying a Pro Bowl left "
                "tackle.",
            ],
        ],
    ),
    dict(
        slug="cam-ward-experience",
        kind="Column",
        title="The Cam Ward Experience",
        sub="Why We Should Stop Labeling Quarterbacks as Busts Until They "
            "Retire",
        author="Adam Long",
        date="Week 4",
        team="titans",
        body=[
            {"img": [("cam-ward.jpg",
                      "Cam Ward in a Titans road white, pointing skyward")]},

            "Picture this: your name is Josh Allen, and you&rsquo;ve just "
            "completed your rookie season as the starting quarterback of the "
            "Buffalo Bills. After completing barely over half your passes and "
            "throwing more interceptions than touchdowns, the NFL media and "
            "fans all over the country are quick to call you one simple word, "
            "one that has doomed so many careers over the years and consigned "
            "so many high draft picks to Tuesday night bar trivia answers. "
            "Bust. Teams and fans will always give some grace to rookie "
            "quarterbacks, and thankfully for you, you are rewarded for your "
            "flashes of true brilliance along with downright questionable play "
            "by a competent front office that builds a strong team around you. "
            "Fast forward six years, and you are an MVP-winner and one of the "
            "most dominant players at the position in the last few decades.",

            "Josh Allen is obviously an outlier in the landscape of football, a "
            "unicorn who only comes around once in a generation. For so many "
            "others though, this label has also been inappropriately applied "
            "before enough time has elapsed to really get an accurate view on "
            "who a player is. Sometimes a quarterback needs a new coaching "
            "staff, or a change of scenery before they can really blossom. "
            "Don&rsquo;t believe me? Who won the Super Bowl last year? Sam "
            "Darnold was labeled as a bust for years until he finally achieved "
            "success in Minnesota and parlayed that ridiculously efficient "
            "season into the starting job in Seattle, where he won the Super "
            "Bowl. Don&rsquo;t believe me? Look at Baker Mayfield. After "
            "experiencing more front office turmoil than any one player can "
            "reasonably expect in an entire career with Cleveland, Mayfield was "
            "shipped off for parts and was doomed to fade into obscurity in "
            "Carolina. Fast forward to today and Mayfield is one of the most "
            "electric signal callers in the game and just inked a 3-year, $165 "
            "million deal to lead the Buccaneers. (I know he&rsquo;s hurt and "
            "the Bucs suck right now but I&rsquo;m trying to make a point!). "
            "STILL don&rsquo;t believe me? Everyone called Trevor Lawrence a "
            "bust when he started his career 5-20 in Duval, with a true "
            "first-year dumpster fire under Urban Meyer. Terrible coaching can "
            "lead to terrible performances, but now that Lawrence has a great "
            "supporting cast and a great young head coach, he&rsquo;s playing "
            "the best football of his career and has gone 17-5 in his last 22 "
            "games.",

            "So what&rsquo;s the point of all this, and why is this article "
            "named after current second-year QB Cam Ward? It&rsquo;s because as "
            "of late, I&rsquo;ve seen too many talking heads disparaging Ward "
            "and writing him off after only 20 games, certainly not a fair "
            "shake, especially if you look at the career trajectories of the "
            "gentlemen I&rsquo;ve listed above. Now I&rsquo;ve been a Ward fan "
            "from the hop, his story has always resonated with me, so maybe "
            "I&rsquo;m biased. A guy with one offer coming out of Columbia High "
            "School, a basketball star who played in a Wing T offense and thus "
            "didn&rsquo;t get the national recruiting spotlight. He took his one "
            "offer (Incarnate Word, an FCS program), played extremely well and "
            "utilized the transfer spotlight to move to Pullman, Washington "
            "where he excelled for the Cougs over his two seasons on the "
            "Palouse. He then went across the country to Miami, where he "
            "finished his senior year as ACC Player of the Year and a Heisman "
            "Trophy finalist. Ward has always been written off, and every time "
            "he&rsquo;s been discounted by college scouts or the national media, "
            "he has excelled. Cam Ward is no stranger to doubters, he&rsquo;s "
            "faced them his whole life.",

            "So there&rsquo;s my bias. I&rsquo;m rooting for this guy. "
            "He&rsquo;s a Coug, for god&rsquo;s sake. How could I not! And "
            "although my glasses may be rose-tinted when I watch him play, "
            "I&rsquo;m not entirely ignorant of the stat sheet. Ward has a "
            "subpar output when it comes to raw statistics, and with a 3-17 "
            "record as a starting quarterback, you&rsquo;d like to at least see "
            "him completing more passes in garbage time when defenses are "
            "backing off. Ward&rsquo;s real problem is that Tennessee&rsquo;s "
            "roster has been a dumpster fire since he got to Nashville last "
            "spring. His top targets in his rookie season were Chig Okonkwo, a "
            "tight end who is now a non-factor in Washington after amassing an "
            "eye-popping 540 yards in 2025 (sarcasm), and wideout Elic "
            "Ayomanor, a fourth round rookie who was largely unheard of out of "
            "Stanford. Couple that with a defense that ranked 28th in total "
            "defense, and that is not a recipe for success for a green "
            "quarterback. Now that Ward has some real pass catchers around him "
            "(Enter Carnell Tate, a top overall pick and the best receiver in "
            "the 2026 draft, and Wan&rsquo;Dale Robinson, a sneaky good wideout "
            "from the Giants), he should be able to excel. So through four games "
            "in 2026, why does he look as bad as he did as a rookie, if not "
            "worse? The real problem is teams throwing first-year quarterbacks "
            "to the wolves in their initial "
            "season playing at the pro level, an absolute recipe for disaster. "
            "Letting your first round quarterback sit behind a veteran is the "
            "best way for a young guy to learn and actually succeed once he "
            "takes the reins (See Aaron Rodgers, Patrick Mahomes, Jalen Hurts, "
            "Philip Rivers etc). Unfortunately, the Titans cannot afford this "
            "luxury due to their front office&rsquo;s ineptitude. It seems as "
            "though the real problem in the Cam Ward Conundrum is a lack of "
            "foresight in the general manager&rsquo;s office when it comes to "
            "building a competitive roster that can actually help stabilize and "
            "nurture a young quarterback.",

            "For all you keeping score at home, that last sentence is the third "
            "time I&rsquo;ve referred to an issue that Ward is currently facing "
            "as &ldquo;the real problem,&rdquo; and none of them have to do with "
            "his actual stats or production. He has faced an uphill battle from "
            "the moment he got off the plane at Nashville International, and any "
            "semblance of success with this club would&rsquo;ve honestly been a "
            "miracle. Can he turn the ship around with a coaching change? Sure, "
            "look at Sunshine in Jacksonville. Could he do it with a change of "
            "scenery? Absolutely, look at Mayfield and Darnold, or even go a "
            "little deeper and look at Steve Young. That dude sucked major eggs "
            "in his first year in Tampa Bay. Could he do it by simply gaining "
            "more experience at the NFL level, and eventually rising to the "
            "ranks of the league&rsquo;s elite with his same club? Why not? Look "
            "at the current meteoric rise of former &ldquo;bust&rdquo; Bryce "
            "Young in Carolina, or Allen&rsquo;s evolution in Buffalo.",

            "An interesting wrinkle in this equation is the introduction of one "
            "man, the same man who helped Allen&rsquo;s career "
            "blossom&hellip;none other than Bald Vader himself, Brian Daboll. "
            "Daboll was Allen&rsquo;s playcaller in Buffalo before leaving for "
            "greener Meadow-lands (See what I did there? That&rsquo;s why they "
            "pay me the big bucks here at 3rd and Long) and making Daniel Jones "
            "actually look competent. Now that he&rsquo;s calling plays for "
            "Ward, Tennessee&rsquo;s offense looks as dismal as anyone in the "
            "league today, but when Daboll started with Allen, things looked "
            "equally impotent. Give the man a chance to cook with Ward and see "
            "how high he can fly.",

            "So for all you keyboard warriors out there throwing dirt on Cam "
            "Ward&rsquo;s name, I&rsquo;d invite you to not only look at his "
            "current situation, but look at history. And if you still want to "
            "count him out, good. That&rsquo;s when he thrives.",
        ],
    ),
    dict(
        slug="week-4-panthers-lions",
        kind="Game of the Week",
        title="Carolina 32, Detroit 26",
        author="Adam Long",
        date="Week 4",
        teams=("panthers", "lions"),
        records=("2-2", "2-2"),
        venue="Bank of America Stadium, Charlotte, North Carolina",
        body=[
            "I would like to take this opportunity to tell all Bryce Young "
            "haters, both past and present, to stay in your damn lane! The young "
            "man has been absolutely dealing this year, and as a certified "
            "BryceHead from the jump I am over the moon. Let&rsquo;s head to the "
            "Queen City to recap the Sunday Night Football matchup between the "
            "Carolina Panthers and the Detroit Lions.",

            "Both of these clubs have had a bit of a rollercoaster start to the "
            "season, with the Lions beating New Orleans in a shootout, losing in "
            "a shootout to Buffalo, then winning in a shootout against the Jets. "
            "This secondary&rsquo;s ineptitude is only equaled by their offense&rsquo;s ability to put points on the board (Detroit is "
            "currently last in the NFL in yards allowed/game, and is the only "
            "club to let opposing teams earn over 400 yards/game on average. "
            "Their offense is ranked 5th in points scored and 6th in total yards "
            "earned on offense). Pit these stats against the Panthers&rsquo; "
            "units, whose offense leads the league in passing yards/game and "
            "ranks 4th in scoring, and whose defense ranks 29th in total yards "
            "allowed. That is the exact recipe for an exciting primetime "
            "shootout, and that&rsquo;s exactly what we got!",

            "There weren&rsquo;t too many first-quarter fireworks in this one, "
            "Detroit drew first blood on a 54-yarder from K Jake Bates, and Young "
            "and the Panthers offense answered with a 72-yard scoring drive "
            "capped off with a RB Chuba Hubbard touchdown run. A smattering of "
            "field goals in the second quarter, two for Detroit, one for "
            "Carolina, along with an RB Jahmyr Gibbs touchdown run for the Lions "
            "and a deep strike score from Young to WR Tetairoa McMillan. The game "
            "went to halftime all knotted up at 16 points apiece.",

            "Carolina opened the second half scoring with a 15-play drive, which "
            "ended in seven points after McMillan&rsquo;s second touchdown grab "
            "of the contest. The Lions responded with another Bates field goal "
            "from 26 yards, and Young and the Panthers drove right back down the "
            "field and scored on an 85-yard drive with a second Chuba Hubbard "
            "touchdown scamper. In the fourth quarter, Carolina added a security "
            "field goal to increase their lead to 13 points, and just needed "
            "their beleaguered defense to hang on to secure the win. QB Jared "
            "Goff and the Lions had other plans, however, as they drove down the "
            "field and scored a touchdown on an eight-yard strike from Goff to TE "
            "Sam LaPorta. After a Carolina punt gave Detroit&rsquo;s offense one "
            "more chance to win the game, the Panthers&rsquo; defense pulled out "
            "a stop and turned the Lions over on downs. Young took a knee, won "
            "the game, and officially put the league on notice. Through four "
            "games, Bryce Young leads the NFL in total passing yards and Carolina "
            "is firmly in control of their destiny in a very soft NFC South.",
        ],
    ),
    dict(
        slug="nirv-column-jerseys",
        kind="The Nirv Column",
        title="Jerseys",
        author="Noah Irving",
        date="2026 Week 4",
        body=[
            "Hello familiar faces and new friends, and welcome back to the Nirv Column. Apologies to all the Nirverts out there who were waiting on something last week; it was my beautiful girlfriend&rsquo;s birthday so we had our plates full while celebrating. But I&rsquo;m happy to report we are back for another week of your favorite football breakdown. Shoutout Jessica, happy birthday babe!",

            "Now I&rsquo;ve been thinking, and it&rsquo;s about time we talk some damn ball in this column. I&rsquo;m not talking about rookies; we&rsquo;ll leave that to the professionals over at our Rookie Radar. And I&rsquo;m certainly not talking about any power rankings or game breakdowns; we&rsquo;ll let Mr. Long handle those. I&rsquo;m talking more something along the lines of mascots and nicknames.",

            "I&rsquo;m talking jerseys.",

            "Before we get into it, just a special shoutout to the crimson and gray over on the Palouse. Absolutely putrid product they have the audacity to call a &lsquo;football team&rsquo;. Matt Miller, you&rsquo;re lucky this is a family program. Blow the whole thing up and let&rsquo;s lean into being a women&rsquo;s soccer school.",

            "Anyways",

            "As the (once) great Deion Sanders said, look good play good. And I honestly believe that, that a jersey or uniform can absolutely play a role in a team&rsquo;s product on the field or court. And that goes both ways: I&rsquo;m a Seahawks guy through and through, but you knew that when they trotted us out in those highlighter, neon green uniforms for a Thursday night football game, you were in for it. But I want to focus on the good stuff, the big steppers, the swag surfers, the threads so damn nice you can&rsquo;t blink twice. Follow me through this wonderful rabbit hole of my personal favorite sports jerseys throughout the years.",

            "BEFORE WE REALLY START: I have to give a shoutout to the jerseys that saw the screen, but didn&rsquo;t really see that play. Space Jam isn&rsquo;t just my favorite all-time movie, it also produced some of the sweetest &lsquo;fake&rsquo; basketball jerseys these eyes have seen. You&rsquo;re gonna tell me a #1 Bugs jersey wouldn&rsquo;t go quadruple platinum today? Or a ! Taz jersey?? Don&rsquo;t even get me started on a Lola Bunny game worn&hellip;.",

            "And none of the new LeBron Space Jam crap. The &rsquo;96, original, MJ vs the MonStars stuff. Straight into my veins.",

            "And of course, these honorable mentions wouldn&rsquo;t be complete without the likes of the metallic yellow Average Joe&rsquo;s pinnies, the Flint Tropics threads, and we gotta give it up for the blue Sunnyvale hockey sweaters (shoutout Ricky). The Leafs need to figure out a way to incorporate that; or I guess make a run in the playoffs. That might be too far-fetched, though.",

            "Now, let&rsquo;s get into some actual jerseys that made it to the field.",

            "We&rsquo;ll start with an easy one: the OG Raptors jersey. Purple, with the #15 Carter on the back.",

            {"img": [("nirv4-01.jpg", "Purple Toronto Raptors number 15 Vince Carter jersey, front and back")]},

            "Now I may be a bit biased because I fucking love dinosaurs, but we&rsquo;ve got a raptor damn near high stepping his way through a fastbreak to start us off. Couple that with the deep purple jersey and bright red accents; there are some things so perfect that don&rsquo;t need to be altered, and it&rsquo;s a shame the folks up in Toronto felt like they needed a rebrand on something already this perfect. Sidebar for the people: they just retired Kyle Lowry&rsquo;s number, and honored him with a statue of himself&hellip;..as a raptor. Say what you want about Canada, but they know how to treat their stars.",

            {"img": [("nirv4-02.jpg", "Bronze statue of Kyle Lowry as a raptor outside Scotiabank Arena")]},

            "In a similar vein, quick shoutout to these other incredible NBA jerseys that hopefully get to see the light of day again:",

            "Jazz purple mountains (please disregard one of the two men in this photo)",

            {"img": [("nirv4-03.jpg", "Two Utah Jazz players in the purple mountain uniforms")]},

            "Nuggets rainbow skyline",

            {"img": [("nirv4-04.jpg", "Denver Nuggets rainbow skyline uniform")]},

            "Just about any Sonics jersey; though I do like the red accent more than the all greens",

            {"img": [("nirv4-05.jpg", "Seattle SuperSonics green Shawn Kemp number 40 jerseys")]},

            "Switching gears over to football, let&rsquo;s start with the NFL:",

            "Hate to say it, but the Patriots red jerseys are very clean. Anytime you can get Pat the Patriot on the helmet, you simply have to",

            {"img": [("nirv4-06.jpg", "New England Patriots red throwback uniforms with the Pat the Patriot helmet")]},

            "And this list would be null and void if we didn&rsquo;t include the powder blues&hellip;.",

            {"img": [("nirv4-07.jpg", "Los Angeles Chargers powder blue uniform, number 85")]},

            "&hellip;.But are those even the best powder blues&hellip;?",

            {"img": [("nirv4-08.jpg", "Houston Oilers powder blue uniform, number 1")]},

            "And NO, I did not forget about the creamsicles. These alone are worth at least another 5 points",

            {"img": [("nirv4-09.jpg", "Tampa Bay Buccaneers creamsicle orange uniform")]},

            "Sticking with football, the college world is no stranger to some insane uniform combos. Even the attention to detail with just some helmets, you really can see some beautiful art on that turf from a team that is 1-9 but just happy to be dressed out. Shoutout the fine people at Western Kentucky who seem to have leaned into Big Red quite a bit lately. No complaints here.",

            {"img": [("nirv4-10.jpg", "Western Kentucky red Big Red helmet"), ("nirv4-11.jpg", "Western Kentucky black helmet with the Big Red logo")]},

            "And as dogshit as they may be, anytime the Cougs don the cursive script, I&rsquo;ll be feeling something. Bonus points for the rose",

            {"img": [("nirv4-12.jpg", "Washington State silver helmet with the cursive Cougars script and a rose")]},

            "And honestly, this college football list could include only Oregon uniforms. I&rsquo;m not saying they hit every time, but just based on the sheer volume of combos they are pumping out, they have definitely had some bangers. Like when they dressed up as a duck",

            {"img": [("nirv4-13.jpg", "Oregon uniforms styled after the Duck mascot, with webbed feet")]},

            "Or when they dressed up like Baylor but slapped UO on their helmets",

            {"img": [("nirv4-14.jpg", "Oregon green and gold uniforms")]},

            "Or when they dressed up like WVU but called it the Webfoots",

            {"img": [("nirv4-15.jpg", "Oregon navy and gold Webfoots uniform, number 16")]},

            "A recent one, but gotta give it up to the Green Wave for their Mardi Gras threads",

            {"img": [("nirv4-16.jpg", "Tulane Green Wave Mardi Gras helmet")]},

            "And finally, let&rsquo;s jump into some baseball. Starting with YOUR Seattle Mariners and the sleeveless back to the future jerseys",

            {"img": [("nirv4-17.jpg", "Seattle Mariners sleeveless uniform, number 24")]},

            "I&rsquo;m also a sucker for some pinstripes, and I do not think it gets any better than the old Diamondbacks ones",

            {"img": [("nirv4-18.jpg", "Arizona Diamondbacks purple pinstripe uniforms")]},

            "And of course, have to give the Pirates a shout strictly for the hat alone",

            {"img": [("nirv4-19.jpg", "Pittsburgh Pirates gold and black uniforms and cap")]},

            "Hockey is wayyyyy too tough to choose. I like a lot of the modern jerseys we see today, but the classics will never be touched:",

            {"img": [("nirv4-20.jpg", "Mighty Ducks of Anaheim eggplant and jade jersey"), ("nirv4-21.jpg", "Phoenix Coyotes kachina jersey")]},

            {"img": [("nirv4-22.jpg", "Los Angeles Kings purple and gold uniforms"), ("nirv4-23.jpg", "Quebec Nordiques white uniform")]},

        ],
    ),
    dict(
        slug="rookie-radar-jeremiyah-love",
        kind="Rookie Radar",
        title="Jeremiyah Love, RB, Arizona Cardinals",
        author="Noah Labao",
        date="Week 3",
        team="cardinals",
        body=[
            {"quote": "&ldquo;All you need is love&rdquo;",
             "cite": "John Lennon"},

            "Three weeks in, the No. 3 overall pick finally got the keys, and he "
            "drove that offense like a Georgia player with a Hellcat on a Friday "
            "night. Handed the lead-back role for the first time against San "
            "Francisco, Jeremiyah Love answered with his best pro outing yet: 21 "
            "carries for 90 yards on the ground, five grabs for 19 more through "
            "the air, and a receiving touchdown, roughly 109 all-purpose yards on "
            "26 touches while veteran Tyler Allgeier saw just six. The final "
            "scoreboard didn&rsquo;t cooperate, a 36-30 Cardinals loss, but this "
            "is undoubtedly a win if you take a look at the larger picture for a "
            "perennial bottom-feeding Cardinals organization.",

            "## College Bio: Notre Dame Fighting Irish (2023 to 2025)",

            "Love was the best running back in college football when he left "
            "South Bend. As a 2025 junior he ran for 1,372 yards and 18 rushing "
            "scores, added a 27-catch, 280-yard, three-touchdown line as a "
            "receiver, took home the Doak Walker Award as the nation&rsquo;s top "
            "back, finished third in the Heisman voting, and earned unanimous "
            "first-team All-America honors. He was Notre Dame&rsquo;s first-ever "
            "Doak Walker winner. The 2024 season was nearly as loud: 1,125 "
            "rushing yards and 17 touchdowns as a centerpiece of the "
            "Irish&rsquo;s run to the national title game. Over his final two "
            "years he racked up 2,497 rushing yards and a nation-leading 40 total "
            "touchdowns, and his career totals reached 2,882 rushing yards on a "
            "6.7 average with 42 scores, plus another six touchdowns as a "
            "receiver.",

            "## High School Recruiting Profile: Christian Brothers College HS "
            "(St. Louis, MO)",

            "Unlike this column&rsquo;s usual under-the-radar fare, Love arrived "
            "on campus with a full spotlight already on him. A consensus "
            "four-star out of Christian Brothers College in St. Louis in the 2023 "
            "class, he ranked around the No. 59 prospect nationally and inside "
            "the top five running backs in his class on the major boards, a "
            "two-sport standout who also ran track. The blue bloods came calling "
            "in force: he held offers from essentially everyone and picked Notre "
            "Dame over the likes of Alabama, Michigan, Texas A&amp;M, and Oregon, "
            "with Irish running backs coach Deland McCullough&rsquo;s recruiting "
            "the deciding nudge.",

            "Physically, he checks every box teams want in a franchise back: "
            "about 6-foot, 212 pounds, with 4.36 speed and a wingspan that grades "
            "near the top of the position.",

            "## Scheme Fit: Why He Works in Arizona",

            "The early-season snap split masked what Love can be; Week 3 hinted "
            "at it. Once Arizona let him carry the load, the traits that made him "
            "a top-three pick showed up, the quick footwork, the contact balance "
            "that fueled 4.5 yards after contact per rush in college, and the "
            "natural receiving chops that let the Cardinals split him out or "
            "flare him into space. In an offense that wants to threaten defenses "
            "on the ground and out of the backfield alike, Love is the rare back "
            "who does both at a high level, and the touch count is only trending "
            "in one direction now that he&rsquo;s the clear lead man.",

            "## Similarity Comp: Marshall Faulk",

            "Reach for the ceiling and you land on Marshall Faulk. The Colts made "
            "Faulk the No. 2 overall pick in 1994, and he went on to redefine "
            "what a running back could be, one of only three players ever to "
            "clear 10,000 rushing and 5,000 receiving yards, an Offensive Rookie "
            "of the Year who was every bit as lethal split out as he was between "
            "the tackles. That dual-threat blueprint is exactly what Love "
            "profiles as: a top-three back with the speed to house any touch and "
            "the hands to function as a de facto slot receiver on passing downs. "
            "Faulk is a Hall-of-Fame bar, no question, but on pure profile, the "
            "size, the draft billing, the give-him-the-ball-any-way-you-like "
            "versatility, he&rsquo;s the truest template Love has.",

            "## On The Radar",

            "Three more rookies worth circling before this week&rsquo;s slate:",

            [
                "Kenyon Sadiq, TE, New York Jets - Week 3: 7 catches for 105 "
                "yards and his first career receiving touchdown on a diving grab "
                "against Detroit, the week&rsquo;s top-graded tight end and the "
                "first rookie TE since the 1970 merger with a rushing TD, a "
                "receiving TD, and a 100-yard game in his team&rsquo;s first "
                "three contests.",

                "Genesis Smith, S, Los Angeles Chargers - Week 3: two first-half "
                "interceptions off Josh Allen, the first picks of his career, on "
                "a 95.1 PFF grade in an otherwise rough day for the winless "
                "Bolts.",

                "Mike Washington Jr., RB, Las Vegas Raiders - Week 3: 5 carries "
                "for 54 yards and a 36-yard touchdown that sparked the "
                "Raiders&rsquo; comeback win over New Orleans, flashing the 4.33 "
                "speed that shows up on his breakaways.",
            ],
        ],
    ),
    dict(
        slug="week-3-ravens-cowboys",
        kind="Game of the Week",
        title="Baltimore 34, Dallas 31",
        author="Adam Long",
        date="Week 3",
        teams=("ravens", "cowboys"),
        records=("2-1", "1-2"),
        venue="Maracan&atilde; Stadium, Rio de Janeiro, Brazil",
        body=[
            "Seven seconds. Seven measly seconds is all that the transcendent "
            "Baltimore QB Lamar Jackson needed to give his team the shot they "
            "needed to beat the Cowboys as regulation expired on Sunday. On a "
            "rainy Rio de Janeiro afternoon, the Ravens pulled off one of the "
            "most awe-inspiring last-second victories of this young season in "
            "front of a fervent Brazilian crowd. Sunday&rsquo;s matchup will do "
            "a lot of heavy lifting for the game overseas and abroad, as this "
            "particular international matchup was probably the most exciting "
            "one ever featured outside of the United States.",

            "Dallas opened with a ten-point lead in the first quarter after a "
            "Brandon Aubrey chip shot from 28 yards and an RB Javonte Williams "
            "touchdown scamper. Baltimore retorted with two rushing touchdowns "
            "of their own from future Hall of Famer RB Derrick Henry (The King "
            "is now fourth in NFL history in multi-touchdown games), and tacked "
            "on another field goal from K Tyler Loop. Jackson added a touchdown "
            "pass to veteran WR Chris Moore to extend the Raven lead to 11 late "
            "in the third quarter. Prescott responded with two touchdown strikes "
            "of his own, one to TE Jake Ferguson and one to WR Kavontae Turpin. "
            "With a minute and a half left in regulation, Jackson found rookie "
            "TE Matthew Hibner for a two-yard score to go up by three. Without "
            "missing a beat, Prescott then drove down the field and commanded "
            "the Cowboy offense to set up a game-tying Aubrey field goal try "
            "with 0:07 left on the game clock. Aubrey of course made the kick "
            "from 23 yards out, and sent the game to extra time&hellip; oh wait, "
            "no, this game ended in regulation.",

            "In one of the most memorable drives of 2026 so far, Jackson and the "
            "Ravens ran two plays in seven seconds. On the first play, which took "
            "six seconds, Jackson hit superstar WR Zay Flowers deep down the "
            "middle for a gain of 27 yards and immediately burned "
            "Baltimore&rsquo;s final timeout. The first play set up Loop for a "
            "chance to win the game and bury the Cowboys and elevate Baltimore "
            "to South American superstardom. Loop nailed the 57-yarder, a "
            "perfect kick to put a thrilling endcap on the best game of the "
            "week.",
        ],
    ),
    dict(
        slug="nirv-column-nicknames",
        kind="The Nirv Column",
        title="Nicknames",
        author="Noah Irving",
        date="2026 Week 2",
        noindex=True,   # the piece ends with a real phone number
        airy=7,         # extra air under the acrostic lines so it reads
        body=[
            # DO NOT reflow, merge or reword the first seven paragraphs. Their
            # opening letters spell COUGS ML down the left edge, which is what
            # "take 'em straight up" is pointing at. One paragraph per line is
            # what makes it visible on the page.
            "Come one, come all! And welcome back to another installment of the "
            "Nirv column.",

            "Odds are you&rsquo;re here again due to our riveting breakdown of "
            "mascots last week&hellip;",

            "Unless you&rsquo;re a new visitor. In that case, welcome!",

            "Guys and gals, it is yet again an honor to be sharing this space "
            "with you to get my ideas out.",

            "Something tells me this column will be a bit different than last "
            "week&rsquo;s&hellip;",

            "More football focused, football heavy, and football directed.",

            "Let&rsquo;s jump into it.",

            "See what I did there? Don&rsquo;t be a coward taking the points, "
            "take &rsquo;em straight up.",

            "Now",

            "Week 2 proved to be pretty devastating for most. And I&rsquo;m not "
            "just talking Vandy x NC State&hellip;.prayers out to the Wolfpack. "
            "Ouch. I haven&rsquo;t been on the wrong side of a late finish like "
            "that since [REDACTED].",

            "I&rsquo;m talking the insane amount of injuries around the league. "
            "Caleb Williams, JD5, Jaxson Dart, the list goes on and on. And I get "
            "it, plenty of jokes to be made regarding the optics of the Caleb "
            "injury. But I&rsquo;ve never been one to root or joke about "
            "injuries, so it&rsquo;s all the same song to me. Injuries suck, "
            "derail the season, and a lot of the time have some pretty meaningful "
            "impact on the player moving forward. They just suuuuuuck.",

            "So today for you all, I&rsquo;d like to keep things lighthearted. "
            "You really thought I&rsquo;d be talking More football focused, "
            "football heavy, football directed? On the contrary, friends. Today "
            "we&rsquo;re gonna be talking about something to get our minds off a "
            "dislocated elbow, a blown out knee, or a booboo on Soldier Field.",

            "We&rsquo;re talkin&rsquo; sports nicknames.",

            "I get it, I get it- we play for the name on the front of the jersey, "
            "not on the back. Who cares about a name, let alone a nickname? I "
            "implore you to keep an open mind on this journey with me, because "
            "we&rsquo;ve seen some absolute haymakers when it comes to giving our "
            "guys a catchy name. And hell no, I&rsquo;m not just talkin&rsquo; "
            "football.",

            "Let&rsquo;s start with an easy one for the people: Charles Barkley. "
            "Goooooood ol&rsquo; Chuck. Menace on the court and just a liability "
            "on the mic with the NBA TNT crew (shoutout Ernie and those beaches "
            "in Galveston, TX). But we aren&rsquo;t talkin&rsquo; Charles or "
            "Chuck here, folks. We&rsquo;re talking the ROUND MOUND OF REBOUND.",

            "Not only does this get points for rhyming&hellip;.but there are 22 "
            "other players in the NBA that averaged more rebounds per game than "
            "him. Kinda funny to include rebounding in his nickname&hellip;..but "
            "that&rsquo;s only half of it.",

            "Chuck was a big boy. No secret there. Hence the &lsquo;Round "
            "Mound&rsquo; portion of the name. According to our stats department, "
            "Chuck played anywhere between 250 &ndash; 285 lbs during his NBA "
            "career. I know what you&rsquo;re thinking, that makes Zion look like "
            "Paris Hilton. But Chuck famously GAINED weight, about 50lbs, before "
            "the &rsquo;84 Draft to avoid being taken by the 76ers. They "
            "didn&rsquo;t care, more of him to love type situation and took him "
            "anyway. Got all big and fat for no reason; relatable Mr. Round "
            "Mound. And just one more shoutout to those women in San Antonio.",

            "We&rsquo;ll switch it up a bit and go with a football one: Chad "
            "Johnson. Ocho-Cinco. 85.",

            "Listen, I&rsquo;m biased but I am a massive fan of Ocho-Cinco. The "
            "player, the person, his love for Mickey D&rsquo;s, he&rsquo;s got it "
            "all. And the fact that this &lsquo;nickname&rsquo; was technically "
            "(legally) his real name for a bit there? Legendary stuff.",

            "A bit of background; in 2008 while he was on the Bengals, Chad "
            "(feels weird just saying his first name) tried to throw a temporary "
            "nameplate on the back of his jersey that said &lsquo;Ocho-Cinco"
            "&rsquo; in honor of Hispanic Heritage Month. Velcro and all. The No "
            "Fun League didn&rsquo;t like the gesture and fined Mr. Johnson / "
            "Cinco for the little stunt. And that is exactly where they lost the "
            "plot. Now I&rsquo;m not one to judge, but by all accounts, Chad was "
            "a&hellip;.petty person. So naturally, in response to the fine, he "
            "decided to legally change his last name to Ocho-Cinco. For those "
            "still wondering, he wore 85, Ocho-Cinco&hellip;.you get it.",

            "But yeah, legit legally changed his name and all. It kinda bummed me "
            "out to learn he changed it back to Johnson in 2012 when he was about "
            "to get married&hellip;.but don&rsquo;t you worry, he kept Ocho-Cinco "
            "as his middle name. And kinda like Kobe, he had a hell of a career "
            "both BNC (before name change) and ANC (after name change). Names may "
            "change but talent doesn&rsquo;t, and for that we salute you 85.",

            "Speaking of Kobe&hellip;.",

            "And now moving on to yet another beautiful sport, hockey. Before I "
            "get into this one, quick honorable mention for our guy &lsquo;WiFi"
            "&rsquo;, Arber Xhekaj. Last name looks like a default router "
            "password, gets me every time.",

            "But we&rsquo;re here to talk about The Great One, the honorable "
            "Wayne Gretzky. Now I feel like this one doesn&rsquo;t require too "
            "much &rsquo;splainin, so I&rsquo;m just gonna give you some of the "
            "craziest Wayno stats I&rsquo;ve come across:",

            [
                "If Gretzky never scored a goal, he still would&rsquo;ve recorded "
                "11 straight 100-point seasons and won four scoring titles",

                "If you chopped Gretzky&rsquo;s entire career numbers in half, "
                "he&rsquo;d still be 17th all-time in points",

                "Gretzky is the only player to record a 200-point season, and he "
                "did it four times",

                "Gretzky could&rsquo;ve ended his career with a 1,370-game "
                "pointless streak and still would&rsquo;ve been a point-per-game "
                "player",

                "If you only counted Gretzky&rsquo;s seasons after turning 30, "
                "he&rsquo;d still rank fourth all-time in points per game",
            ],

            "I could go on for hours about what this man accomplished on the ice. "
            "To be fair, I feel like The Great One is even underselling him a bit "
            "as a nickname.",

            "Now I know what you&rsquo;re thinking- Nirv, this is a FOOTBALL "
            "platform. Talk about FOOTBALL.",

            "Below is my list of current NFL players and their appropriate "
            "nickname(s). As always, thank you for giving me the time of day to "
            "get my thoughts out in this forum. And don&rsquo;t forget to leave "
            "us voicemails at (360) 340-1858. The meaner, the better!",

            [
                "Joe Burrow + Ja&rsquo;Marr Chase: literally translates to hide "
                "and seek. Burrow, Chase&hellip;.you get it",
                "DJ Moore: Nightclub",
                "Cam Skattebo: batshit psycho",
                "Chase Brown: literally translates to The Plunger",
                "David Montgomery: Mr. Burns",
                "George Pickens: batshit psycho (WR edition)",
                "Josh Downs: [REDACTED]",
                "Travis Hunter: literally translates to Taylor Swift",
                "Justin Herbert: The Side Piece",
                "DK Metcalf: literally translates to Donkey Kong at MooMoo "
                "Meadows",
                "Cooper Rush: Pooper Flush (shoutout Mr. Long for the "
                "contribution)",
            ],
        ],
    ),
    dict(
        slug="rookie-radar-hezekiah-masses",
        kind="Rookie Radar",
        title="Hezekiah Masses, CB, Las Vegas Raiders",
        author="Noah Labao",
        date="Week 2",
        team="raiders",
        body=[
            {"quote": "&ldquo;Liberation is seized by the masses with their own "
                      "hands&rdquo;",
             "cite": "Frantz Fanon, A Dying Colonialism (1959)"},

            "The Raiders have often been associated with an exclusive culture "
            "that only a few teams in the National Football League can trace "
            "their lineage to. Misfits. Renegades. Brash. A team of second "
            "chances. So when starting corner Darien Porter went down and the "
            "rookie was handed his first NFL start, Hezekiah &ldquo;Zeek&rdquo; "
            "Masses answered by turning the Chargers game into his personal "
            "audition. The more &ldquo;If&rdquo; Man/Captain Hypothetical (Justin "
            "Herbert for those not chronically online) kept coming after him, "
            "Zeek Masses kept answering back - two interceptions, five total "
            "tackles, two pass breakups, a tackle for loss, and a stingy 33.3 "
            "percent completion rate allowed when the ball came his direction. "
            "Across 50 of 68 defensive snaps in a 26-14 Raiders win, the only "
            "damage he surrendered was a single 13-yard catch. Add it up and you "
            "get a Pepsi NFL Rookie of the Week nomination, plus a name Raider "
            "Nation should probably learn to spell now.",

            "## College Bio: FIU (2022 to 2024), California (2025)",

            "Nobody handed Masses a shortcut. Three seasons at Florida "
            "International produced 105 tackles, 12 pass breakups, and two "
            "interceptions, solid work that convinced him he was worth a bigger "
            "stage, so he transferred to Cal for a final ride. That gamble turned "
            "into a coming-out party. Starting all 13 games as a 2025 senior, he "
            "paced the entire country with 18 passes defended, folding together "
            "13 breakups and five picks, and collected Second Team All-America "
            "nods from Walter Camp, the AP, and the AFCA on top of a First Team "
            "All-ACC selection. That 1.38 passes-defended-per-game clip tied for "
            "the FBS lead, and only one other FBS player joined him in the "
            "10-breakup, 5-interception club that year. Tally the whole college "
            "run and it comes to 152 tackles, seven interceptions (one taken to "
            "the house), and 25 passes defensed over 49 games.",

            "## High School Recruiting Profile: Deerfield Beach HS "
            "(Deerfield Beach, FL)",

            "If you love an overlooked-kid story, this one delivers, because the "
            "recruiting industry essentially ignored Masses. Rated a two-star in "
            "the 2022 class out of Deerfield Beach, he sat somewhere past No. "
            "2,000 in the 247Sports national rankings, nowhere near the blue "
            "bloods&rsquo; radar. For most of his prep days he lined up as a "
            "burner at receiver, only switching to defense as a senior, and he "
            "took to it instantly, pacing the team with four interceptions and "
            "steering Deerfield Beach to a 10-win campaign and a 2021 district "
            "crown. FIU was the school that actually came calling; everything "
            "after that he earned himself, culminating in a transfer to Cal to "
            "round out his collegiate career. The measurables tell the "
            "boundary-corner story: roughly 6-foot-1 and 179 pounds with 4.46 "
            "speed, the kind of length and range NFL staffs want on the outside.",

            "## Scheme Fit: Why He Works in Las Vegas",

            "Las Vegas was shopping for secondary help, and Masses landed as "
            "precisely the takeaway machine a ball-starved defense covets. His "
            "receiver background bleeds through on film, where he plays the ball "
            "in the air like a pass-catcher, breaks on routes with anticipation, "
            "and converts would-be completions into picks. Porter&rsquo;s injury "
            "cracks the door open for him to hang onto an outside role, and the "
            "playmaking he brings hands the Raiders the splash element their "
            "secondary has been missing. He&rsquo;s still proving it as a run "
            "defender, but the coverage tape already belongs.",

            "## Similarity Comp: Sam Shields",

            "The sharpest match isn&rsquo;t a current star, it&rsquo;s a name "
            "from 2010: Sam Shields. An undrafted corner out of Miami who&rsquo;d "
            "spent most of college at receiver and had barely a season on "
            "defense, Shields talked his way onto the Packers, seized the nickel "
            "job as a rookie, and parlayed pure ball skills into a Super Bowl ring "
            "and 19 career interceptions. Swap the names and the r&eacute;sum&eacute; "
            "is nearly identical, an under-recruited defensive back with wideout "
            "instincts, dismissed on draft weekend, thriving because he attacks "
            "the football rather than because anyone anointed him. Masses "
            "diagnoses routes with the eyes of the receiver he once was and "
            "cashes contested throws into takeaways, exactly Shields&rsquo;s "
            "calling card. Let those hands travel the way Shields&rsquo;s did and "
            "a fifth-round tag will read like grand theft.",

            "## On The Radar",

            "Three more rookies worth circling before this week&rsquo;s slate:",

            [
                "Josiah Trotter, LB, Tampa Bay Buccaneers - Week 2: paced Tampa "
                "Bay with 11-plus stops against Cleveland, following up a "
                "historic debut and looking every bit like a fixture at the "
                "center of the Bucs&rsquo; front seven.",

                "Jonah Coleman, RB, Denver Broncos - Week 2: 13 touches, 58 total "
                "yards (39 on 10 carries), and the first touchdown of his career, "
                "out-touching the veterans while Denver&rsquo;s backfield nursed "
                "injuries.",

                "Denzel Boston, WR, Cleveland Browns - Week 2: hauled in 5 balls "
                "for 95 yards with a 55-yard score, joining a club no Browns "
                "rookie had entered since 2002 by finding the end zone through "
                "the air in each of his first two games.",
            ],
        ],
    ),
    dict(
        slug="week-2-chiefs-colts",
        kind="Game of the Week",
        title="Kansas City 33, Indianapolis 30",
        author="Adam Long",
        date="Week 2",
        teams=("chiefs", "colts"),
        body=[
            "So, in the preseason, I wrote about how the NFL&rsquo;s latest "
            "dynastic reign had finally come to an end, and parity had finally "
            "returned to the game&rsquo;s biggest stage without the looming "
            "specter of doom that is Patrick Mahomes II and Andy Reid. Fast "
            "forward two weeks and this take is aging like milk. Sunday "
            "night&rsquo;s bout between the Colts and the Chiefs had all the "
            "classic hallmarks of an early 2020s Kansas City Devil Magic Bowl. "
            "After an early strike from QB Daniel Jones to second-year man TE "
            "Tyler Warren put Indy up a score, Mahomes and Co. answered back with "
            "a field goal and a touchdown to the ageless wonder TE Travis "
            "Swift-Kelce. The Colts responded with two field goals of their own "
            "before Mahomes again drove down the field and hit WR Xavier Worthy "
            "in the end zone to take the lead. Lead changes abounded in this "
            "contest, lending to the exciting nature of this primetime matchup, "
            "and All-Pro RB Jonathan Taylor scampered in on a 24-yard touchdown "
            "rush to put the Colts ahead just before the half. Kansas City tacked "
            "on a field goal and a score (to WR Jalen Royals) in the second half, "
            "which was matched by Taylor&rsquo;s second touchdown run of the game "
            "with five minutes remaining to even the score in regulation.",

            "Overtime starts, our first primetime matchup of the season to go to "
            "extra innings. Kansas City opened the period with a ho-hum field goal "
            "drive. Indy got the ball back, and QB Daniel Jones hit WR Laquon "
            "Treadwell on a deep bomb that the beleaguered wideout promptly "
            "fumbled. Wait, let&rsquo;s see that one again. Oh, he got touched by "
            "Chiefs&rsquo; DB L&rsquo;Jarius Sneed before getting up? Nice! The "
            "Colts were now in the red area, and after getting stopped behind the "
            "sticks by the Kansas City defense, they elected to kick a field goal. "
            "I think most Indianapolis fans would tell you, and most NFL fans in "
            "general, that if you give the football back to Mahomes in Arrowhead "
            "with only a field goal needed for the win and three minutes on the "
            "clock that the game is essentially already over. Colts&rsquo; HC "
            "Shane Steichen has to go for the score there. The Chiefs got the win "
            "at home on a Harrison Butker 40-yard field goal as time expired, "
            "because of course they did. P.S. Patrick Mahomes now holds the NFL "
            "record for regular season overtime winning streak with an 8-0 mark. "
            "This shit isn&rsquo;t ever going to end, is it.",
        ],
    ),
    dict(
        slug="rookie-radar-antonio-williams",
        kind="Rookie Radar",
        title="Antonio Williams, WR, Washington Commanders",
        author="Noah Labao",
        date="Week 1",
        team="commanders",
        body=[
            "Attentive eyes during the Commanders opener in Philly may have "
            "locked in on a wideout who may be on track to become one of "
            "5&rsquo;s go-to targets. In a role that Brandon Aiyuk was so sure he "
            "was going to get in the offseason, the third-round rookie caught all "
            "four of his targets for 64 yards and a touchdown, which was good "
            "enough to earn props with PFF. They graded him as the highest-graded "
            "rookie in all of football for Week 1 at 91.2, with 5.82 yards per "
            "route run. Among receivers with double-digit snaps, only Zay Flowers "
            "beat that number.",

            "## College Bio: Clemson Tigers (2022 to 2025)",

            "Williams was a four-year contributor at Clemson and left as a "
            "two-time All-ACC pick (first team in 2024, third team in 2025). He "
            "showed up ready to roll, leading the Tigers as a true freshman in "
            "2022 with 56 catches for 604 yards and four scores while earning "
            "Freshman All-America honors. He finished his college run with 208 "
            "catches, 2,336 receiving yards, and 21 touchdowns across 42 games, "
            "with his 2024 season (75 catches, 904 yards, 11 TDs) as the clear "
            "high point. Best part for a wideout: he barely put the ball on the "
            "ground, reportedly dropping under 2 percent of his targets in his "
            "final Clemson season.",

            "His year-by-year college line: 56 catches, 604 yards, and 4 TDs in "
            "2022; 22 catches, 224 yards, and 2 TDs in an injury-shortened 2023; "
            "a monster 75 catches, 904 yards, and 11 TDs in 2024; and 55 catches, "
            "604 yards, and 4 TDs in 2025.",

            "## High School Recruiting Profile: Dutch Fork HS (Irmo, SC)",

            "Williams was a stud, winning three state titles and losing just one "
            "game across his high-school career while piling up 137 catches for "
            "2,458 yards and 23 touchdowns. The consensus four-star and top-100 "
            "national prospect was a heavily recruited target, at one point "
            "ranking Georgia, Auburn, Florida State, Notre Dame, Ole Miss, and "
            "South Carolina in his top six. South Carolina was long viewed as the "
            "favorite until Clemson swept in with a late offer and landed his "
            "commitment.",

            "On the athletic side, he backed up the tape at his pre-draft workouts "
            "with a 4.41 forty, a 39.5-inch vertical, and a 10-foot-4 broad jump, "
            "all at 5-foot-11 and a half, 187 pounds, with a 6-foot-4 wingspan.",

            "## Scheme Fit: Why He Works in Washington",

            "Washington&rsquo;s offense runs on Jayden Daniels&rsquo; quick-game "
            "rhythm and a ton of motion, and that setup rewards receivers who can "
            "separate early and finish clean. That&rsquo;s Williams in a nutshell. "
            "Just look at how they used him in the opener: a 16-yard grab that set "
            "up the offense&rsquo;s first touchdown of the year, and a 33-yard "
            "pickup on third-and-14 where he simply ran away from the "
            "Eagles&rsquo; secondary. With Terry McLaurin pulling coverage and "
            "gadget looks flying around the formation, Williams fits as the "
            "efficient underneath-to-intermediate separator who makes defenses pay "
            "for single coverage on the back side. His target quality is already "
            "highly productive on one of the more impressive rookie WR debuts in "
            "recent history.",

            "## Similarity Comp: Darnell Mooney",

            "Picture Darnell Mooney: a compact, sub-4.45 separator who wins with "
            "clean routes and real vertical juice instead of size. Like Mooney, "
            "Williams isn&rsquo;t the biggest guy in the huddle, but he stacks "
            "defenders, tracks the deep ball, and gives his quarterback that "
            "reliable &ldquo;just find a way to get open&rdquo; option when it "
            "matters. If Washington keeps feeding him the way the arrow is "
            "pointing, the Mooney comp might end up underselling how high this "
            "ceiling really is.",

            "## On The Radar",

            "A few more rookies worth keeping an eye on in the coming weeks:",

            [
                "Caleb Douglas, WR, Miami Dolphins - 5 catches on 7 targets for "
                "94 yards (a franchise record for receiving yards in a Dolphins "
                "debut).",

                "Josiah Trotter, LB, Tampa Bay Buccaneers - 10 tackles (2 for "
                "loss), 1 sack, and a 38-yard pick-six (the first player in NFL "
                "history with a pick-six and a sack in his debut).",

                "Kaelon Black, RB, San Francisco 49ers - 65 yards on 14 carries, "
                "emerged as Christian McCaffrey&rsquo;s primary backup, chipping "
                "in on the ground in the Niners&rsquo; win.",
            ],
        ],
    ),
    dict(
        slug="nirv-column-mascots",
        kind="The Nirv Column",
        title="Mascots",
        author="Noah Irving",
        date="2026 Week 1",
        noindex=True,   # the piece ends with a real phone number
        body=[
            "Well well well, who do we have here! Some poor soul that stumbled "
            "upon the Nirv Column (title is a work in progress). It is both an "
            "honor and a privilege to be able to drive my words to you all, in "
            "the vehicle that is 3rd &amp; Long (title not a work in progress, it "
            "slaps). Without further ado, let&rsquo;s get into the fun stuff.",

            "If you&rsquo;re looking for my Super Mario World walkthrough, "
            "you&rsquo;ll wanna go <a href=\"/posts/nirv-super-mario-world\">here</a>.",

            "And if you&rsquo;re looking for my Washington State Cougar Football "
            "recap, you&rsquo;ll wanna go "
            "<a href=\"/posts/nirv-wsu-cougar-football\">here</a>.",

            "Now that that&rsquo;s out of the way&hellip;.",

            "Football. More than a word, more than a noun, more than a game. It "
            "means something to me, to you, to everyone. It means scouring the "
            "waiver wires for some 3rd string RB that you pray gets a chance to "
            "see the field. It means firing up the crockpot for a fresh batch of "
            "chili on a blustery, gloomy November Sunday. And if you&rsquo;re that "
            "one K-State fan, it means shoving a beefy 5-layer burrito up your "
            "south mouth because you lost to BYU.",

            "Football is fun. Football is exciting. Football is the church that I "
            "pray to every Monday, Thursday, and Sunday (and the occasional "
            "Wednesday, Saturday, I think a Tuesday during COVID). Football is life.",

            "And today, we&rsquo;ll be shedding some light on another aspect of "
            "this beautiful game: mascots.",

            "According to our lovely AI overlords, mascots are &lsquo;to serve as "
            "a living symbol of a team&rsquo;s identity while entertaining crowds "
            "and connecting the franchise to its local community.&rsquo;",

            "Booooooooorrrrrriiiiinnnnnggggg.",

            "If I wanted a symbol of team identity that connects the franchise to "
            "its community, I&rsquo;d start at Magic City (shoutout Lou Will Lemon "
            "Pepper) and skip the dumb red bird. But nuh uh, not with the likes of "
            "Sir Purr, Jaxson de Ville, hell even that big Blue thing in Indy that "
            "just hip thrusts. Mascots are more than just buzzwords to make the "
            "fans feel more connected. They are the cornerstone of the very game "
            "we love and root for.",

            "Steely McBeam, Viktor the Viking, even T.D. the weird Dolphins mascot "
            "(literally stands for The Dolphin. So dumb but I absolutely love it). "
            "These are the true heroes we see on our TVs, week in and week out. "
            "Doing it purely for the love of the game; not for money or publicity. "
            "Simply because the feel of that foam head restricting your breathing, "
            "it means something to them. And in turn, means something to me.",

            "And the saddest part: not even all NFL teams adopt these beautiful "
            "creatures. We have a staggering 4!!!!! teams that have nothing to "
            "represent them: the Chargers, Packers, Giants and Jets.",

            "Giant Jets?! Never mind&hellip;",

            "Anyways, crazy that these teams think they can skate away without "
            "something &lsquo;to serve as a living symbol of a team&rsquo;s "
            "identity while entertaining crowds and connecting the franchise to "
            "its local community.&rsquo; So with my time today, I&rsquo;d like to "
            "propose options for these four sorry franchises.",

            "<strong>The Chargers</strong>",

            "Boltman. How in the hell could you ever get rid of Boltman. Half "
            "bolt, half&hellip;.man. ALL PLEASURE. Partied hard but loved harder. "
            "And sadly, I don&rsquo;t think taking him out of retirement would be "
            "the correct answer. All good things come to an end; Boltman&rsquo;s "
            "was objectively too soon, but we can&rsquo;t dwell. That&rsquo;s why "
            "I&rsquo;d love to introduce: BoltWOman.",

            "I know, I know- in this economy?! And to that I say: yeah. Madison "
            "Beer as BoltWOman. Don&rsquo;t like it? Very fair. Find your own "
            "friends and write your own column. But I mean, c&rsquo;mon. "
            "We&rsquo;ve had our share of the Sweeney&rsquo;s and "
            "Carpenter&rsquo;s of the world, so it&rsquo;s about damn time we get "
            "some shine on Ms Beer. And what better way to do that, than turning "
            "her into a living lightning bolt with boo&hellip;.with a huge "
            "personality. Just the juice Joe Alt needs to chip and protect. We "
            "salute you, Ms Beer!",

            "<strong>The Packers</strong>",

            "Idk just give them like a big wheel of cheese or something. Call him "
            "Cheeseman Professor Cheese. Make him stinky. Other cheese-like "
            "attributes. Idk.",

            "In all seriousness, I did a little digging into Green Bay, WI. Did "
            "you know it is the oldest city in Wisconsin? Long short, back in the "
            "day it was a trade route for the French. Oui oui! Eventually the "
            "British came along, blah blah blah history stuff, and here we are "
            "today: where the drunken, cheese-curd-loving Wisconsinites (?) have "
            "sunk their teeth into the beautiful city known as Titletown.",

            "Old, French, cheese&hellip;. There&rsquo;s a joke in there somewhere. "
            "But my proposal, for the mascot of the Green Bay Packers, would be "
            "the Curd Crew. A bunch of short guys and gals, dressed as cheese "
            "curds, rocking berets and turning a blind eye to any off-field RB "
            "scandals (or on field terrible QB play). Either that, or just make "
            "Favre the face of the team. He&rsquo;s been a model citizen off the "
            "field and deeply cares about the welfare of the city. Or was that "
            "the one in Mississippi&hellip;",

            "<strong>The Giants</strong>",

            "The New York&hellip;.Football&hellip;GIANTS!!!! I mean, just a damn "
            "shame this team doesn&rsquo;t have a mascot to represent them. An odd "
            "franchise, filled with ups and downs. Eli Manning will forever be a "
            "legend, as will Plaxico Burress in his own right. OBJ, the infamous "
            "boat pic, it is a team that has seen the highest of highs and the "
            "lowest of lows. And don&rsquo;t get me wrong, they are in a great "
            "spot now! Young core, new but established head coach, and Cam Skat. "
            "Just a DOG. A face meant for radio but a game meant for television. "
            "I&rsquo;m high on the Giants this year (and that&rsquo;ll be the only "
            "football analysis you&rsquo;ll get from me).",

            "And it&rsquo;s NY! So many iconic things tied into that city. But "
            "when they zig, you gotta zag. My idea for the NY Football Giants "
            "mascot?",

            "Kelsey Plum.",

            "I mean, why not? To my (limited) knowledge, there has never been a "
            "living PERSON to represent a franchise as a mascot. And I can&rsquo;t "
            "think of a better person for the job than KP (5x All-Star, 2x "
            "Champion, 15.5pts / 2.5rbs / 4.3ast career split). She doesn&rsquo;t "
            "even have to wear blue, red, or anything Giants related. Just trot "
            "her out to the field for every game, and let ol Kels do the rest.",

            "For those counting at home, that is now TWO (2) female mascots. "
            "Champion of the people over here.",

            "<strong>The Jets</strong>",

            "Oh man. I have many thoughts. Many jokes. A second joke just hit, "
            "actually.",

            "I&rsquo;m gonna be honest, just give them an Airbus A380. Like a "
            "real, decommissioned (I don&rsquo;t think they fly them anymore), "
            "full on Airbus. Have it just hover over the field during the entire "
            "game. I&rsquo;m sure they could sell tickets for those seats. Lands "
            "for halftime, does the Dr. Pepper Tuition giveaway (cross platform, "
            "multi dimensional), then back up to hover she goes. Have some TSA "
            "agents making people take off their shoes in the stands. I want it "
            "all. But it starts with an Airbus. And ends with Geno hoisting the "
            "Lombardi.",

            "And there ya have it, the 2026 NFL Week 1 Recap as told by yours "
            "truly! We&rsquo;ll be responding to voicemails for our next column, "
            "so feel free to give us a call at (360) 340-1858. And really let us "
            "hear it!!",
        ],
    ),
    dict(
        slug="nirv-super-mario-world",
        unlisted=True,   # linked from the column, kept off the index
        kind="The Nirv Column",
        title="The Complete Guide to Super Mario World (SNES)",
        author="Noah Irving",
        date="Week 1",
        body=[
            "Alright you cool cats and kittens, welcome to your all-in-one Super "
            "Mario World walkthrough. Not to milk my own cow here, but I&rsquo;ve "
            "put in ungodly amounts of time into this game, so I&rsquo;d like to "
            "think I have some knowledge that I can share with the masses.",

            "TO START: tackle Yoshi&rsquo;s Island 1, and make your way up to the "
            "Yellow Switch Palace. This will just fill in some gaps of missing "
            "blocks you&rsquo;ll inevitably encounter on your journey to taking "
            "down Bowser.",

            "After that, continue through the game path as normal, and take down "
            "that first castle (shoutout Iggy). Keep it pushin until you get to "
            "Donut Plains 2. You&rsquo;ll see in the Donut Plains area, a lot of "
            "the levels are a red dot instead of yellow. This means there are "
            "actually 2 ways to beat the level; one that will progress you as "
            "normal, and another that will lead you to some sort of secret area. "
            "Donut Plains 2 will be the first secret area you really want to "
            "unlock; the Green Switch Palace. Same as the yellow, but if you "
            "encounter one in your journey, it&rsquo;ll give you a feather. Woo!",

            "IMMEDIATELY AFTER DONUT PLAINS 2, the Donut Ghost House. Arguably the "
            "most important level in the entire game. This one also has a secret "
            "way to beat the level. You&rsquo;ll need a cape; just fly up and to "
            "the left when you first start the level. Walk along the platform at "
            "the top of the screen, go through the ticker tape&hellip;.and "
            "you&rsquo;ve just unlocked the Top Secret Area. Free mushies, fire "
            "flowers, feathers, and Yoshi&rsquo;s. As much. As. You. Want.",

            "Alright&hellip;.now that that&rsquo;s done with, keep moving forward "
            "through the game. You&rsquo;ll eventually get inside the cave to "
            "Vanilla Dome 1. Beat it normal, then on Vanilla Dome 2, you&rsquo;ll "
            "want the secret beat to unlock the Red Switch Palace. Keep going "
            "through (the normal beat) of Vanilla Dome 2, all the way through "
            "castle #3. Go through Cheese Bridge and Cookie Mountain, slay the "
            "beast that is Ludwig in castle #4, and make your way "
            "to&hellip;..the Forest of Illusion&hellip;.",

            "Not gonna lie, y&rsquo;all are on your own in the forest. Just like "
            "how I had to suffer my way through it, you get to too. Just "
            "don&rsquo;t forget to grab the Blue Switch Palace ;)",

            "Now that you&rsquo;ve made it through, your reward is Chocolate "
            "Island. One of the better islands, especially considering the "
            "geopolitical climate&hellip;but it is not without its checkered past. "
            "Make your way through and conquer Wendy, and now the fun begins. The "
            "Valley of Bowser&hellip;",

            "We&rsquo;ll leave it at that for this week. Maybe next time I&rsquo;ll "
            "give you the rest of the walkthrough, maybe it&rsquo;ll be a different "
            "game. Maybe I won&rsquo;t be invited back as a guest writer. Life is a "
            "beautiful thing&hellip;.",
        ],
    ),
    dict(
        slug="nirv-wsu-cougar-football",
        unlisted=True,   # linked from the column, kept off the index
        kind="The Nirv Column",
        title="The Complete Guide to WSU Cougar Football",
        author="Noah Irving",
        date="Week 1",
        image=("nirv-wsu.png", "Kevin from The Office, captioned: IT'S BAD"),
        body=[],
    ),
    dict(
        slug="week-1-bills-texans",
        kind="Game of the Week",
        title="Buffalo 36, Houston 31",
        author="Adam Long",
        date="Week 1",
        teams=("bills", "texans"),
        body=[
            "After a heartbreaking loss in the divisional round last year, the "
            "Buffalo Bills start off 2026 with a chip on their shoulder and eyes "
            "for their franchise&rsquo;s first Lombardi Trophy. Storylines galore "
            "ahead of this one on whether or not QB Josh Allen could get it done "
            "against a Texans defense that has given him fits in recent years. We "
            "got a fairly resounding &ldquo;Yes&rdquo; in that regard, as the "
            "Bills&rsquo; signal caller, who accounted for 357 total yards to go "
            "along with four total touchdowns, led Buffalo to an electrifying win "
            "over one of the league&rsquo;s most vaunted defenses. After dealing "
            "with the lack of a true blue #1 target for Allen over the last few "
            "years, the Bills may have finally found their man in newcomer WR D.J. "
            "Moore, who came over from Chicago. Moore accounted for 100 yards on "
            "the nose to go along with a touchdown grab, and cemented himself as "
            "Buffalo&rsquo;s top receiving option alongside TE Dalton Kincaid. "
            "Kincaid, who excelled against the Texans&rsquo; staunch secondary in "
            "his own right, hauled in five passes to the tune of 130 yards. Allen "
            "has made a strong case for his second MVP season through one week of "
            "play. Buffalo&rsquo;s defense looked lost at times, but eventually "
            "played just well enough to secure the W against Houston QB C.J. "
            "Stroud, who showed shades of his excellent 2023 form in which he won "
            "Offensive Rookie of the Year. Stroud guided the Houston offense right "
            "down to the wire until their last-gasp opportunity was foiled by "
            "Stroud&rsquo;s second lost fumble of the contest. Turnovers have "
            "plagued Stroud in recent years, as the quarterback&rsquo;s pair of "
            "fumbles (including the one that lost the game) surely had Texans fans "
            "flashing back in horror to the absolute disasterclass that was their "
            "2025 divisional round matchup in New England. Houston&rsquo;s biggest "
            "bright spot on offense looks to be the addition of RB David "
            "Montgomery, who accounted for 79 total yards and three total "
            "touchdowns.",

            "The biggest surprise for me in this matchup was how outmatched "
            "Houston&rsquo;s defense looked against Allen and the Bills. Allen "
            "cemented himself and his squad as the apex of the AFC, and Houston "
            "now has a longer road ahead, especially if their calling card may not "
            "be as vicious as advertised.",
        ],
    ),
    dict(
        slug="week-1-texas-ohio-state",
        kind="Bonus",
        title="Texas 24, Ohio State 23",
        author="Adam Long",
        date="Week 1",
        body=[
            "The college football world&rsquo;s first marquee matchup of the "
            "season pitted the top-ranked Ohio State Buckeyes against the "
            "fourth-ranked Texas Longhorns. In what was certainly the best game of "
            "the day, and what will likely be one of the best games of the season, "
            "Texas rallied from a 20-point fourth-quarter deficit to upset the "
            "nation&rsquo;s #1 team in front of a packed home stadium in Austin.",

            "Saturday was a tale of two halves for both teams. The Buckeyes began "
            "the day firing on all cylinders both offensively and defensively, as "
            "Arthur Smith and Matt Patricia had their respective units rolling to "
            "the tune of a 20-3 lead going into halftime. Junior QB Julian Sayin "
            "reignited his connection with Heisman hopeful WR Jeremiah Smith, who "
            "had eight receptions for 164 yards and a score. Ohio State&rsquo;s "
            "defense locked up QB Arch Manning and Co. for the entire first three "
            "quarters, although the score could&rsquo;ve been much closer at the "
            "half if not for a few key drops by Longhorns receivers. Manning was "
            "much better than his statline indicated (23/37, 195 yd, 1 TD/1 INT), "
            "especially in the clutch when it mattered most. At the start of the "
            "fourth quarter, Manning was a man possessed, consistently escaping "
            "pressure and fitting balls into tight windows to move the chains. "
            "After a late Ohio State field goal miss from 45 yards out, Manning "
            "drove his offense down the length of the field and took the lead on a "
            "1-yard RB Hollywood Smothers touchdown with 25 seconds remaining.",

            "I&rsquo;ve had a lot of questions about this Texas Longhorns team "
            "under the guidance of HC Steve Sarkisian, and with Manning at the "
            "helm. But consider this win above everything else when it comes to "
            "the newly crowned #1-ranked team. Manning and Texas, at least through "
            "one week, absolutely deserve their ranking and as of today are the "
            "best, most complete team in college football.",
        ],
    ),
]
