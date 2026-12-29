# Staff picks for the primetime games, the fourth weekly update alongside
# standings.py, power.py and leaders.py. One card is rendered per game.
#
# TITLE is the headline on every card. WEEK is the small line bottom left.
# Blank either one, or empty GAMES, and no cards are made at all, so a stale
# board can never go out.
#
# Each game takes three things:
#
#   slot   the line top right, which also names the file it renders to
#   game   away team, away record, "at", home team, home record
#   picks  one person per line, "Name, Winner, Score"
#
# Winner is whichever club they took, and it sets the colour of that cell's
# bar. Score is written winner-first, exactly as it should print. Six picks
# fill the grid at three rows of two; four and eight also sit evenly. Keep the
# names in the same order across games so the cards read as a set.
#
# Add result="Club 24-17" once a game is played and the next build folds it
# into the pick record.

TITLE = "Staff Primetime Predictions"
WEEK = "Week 16"

GAMES = [
    dict(
        slot="Thursday Night Football",
        game="Texans 5-9 at Eagles 4-10",
        result="Texans 17-13",
        picks="""
        Chase Mooney, Texans, 20-17
        Noah Irving, Texans, 20-13
        Daniel Brents, Texans, 17-10
        Noah Labao, Texans, 23-13
        Henry Houghton, Texans, 23-16
        Nate Kjormoe, Eagles, 23-14
        Adam Long, Texans, 27-17
        """,
    ),
    dict(
        slot="Christmas Night Football",
        game="Rams 8-6 at Seahawks 9-5",
        result="Seahawks 20-13",
        picks="""
        Chase Mooney, Seahawks, 17-14
        Noah Irving, Seahawks, 23-17
        Daniel Brents, Seahawks, 30-24
        Noah Labao, Seahawks, 27-20
        Henry Houghton, Rams, 25-19
        Nate Kjormoe, Seahawks, 28-13
        Adam Long, Seahawks, 29-20
        """,
    ),
]
