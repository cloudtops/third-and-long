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
WEEK = "Week 14"

GAMES = [
    dict(
        slot="Thursday Night Football",
        game="Vikings 9-3 at Patriots 7-5",
        result="Vikings 10-9",
        picks="""
        Chase Mooney, Vikings, 27-23
        Noah Irving, Patriots, 23-20
        Daniel Brents, Vikings, 17-14
        Noah Labao, Vikings, 16-13
        Henry Houghton, Vikings, 23-16
        Nate Kjormoe, Vikings, 23-20
        Adam Long, Vikings, 23-10
        """,
    ),
    dict(
        slot="Sunday Night Football",
        game="Bills 10-2 at Packers 7-5",
        result="Bills 40-37",
        picks="""
        Chase Mooney, Bills, 26-24
        Noah Irving, Bills, 30-20
        Daniel Brents, Bills, 33-30
        Noah Labao, Bills, 33-24
        Henry Houghton, Bills, 30-23
        Nate Kjormoe, Bills, 27-20
        Adam Long, Bills, 35-33
        """,
    ),
    dict(
        slot="Monday Night Football",
        game="Steelers 8-4 at Jaguars 8-4",
        result="Jaguars 27-9",
        picks="""
        Chase Mooney, Jaguars, 28-16
        Noah Irving, Jaguars, 27-13
        Daniel Brents, Jaguars, 24-17
        Noah Labao, Jaguars, 21-16
        Henry Houghton, Jaguars, 24-20
        Nate Kjormoe, Steelers, 23-17
        Adam Long, Steelers, 26-20
        """,
    ),
]
