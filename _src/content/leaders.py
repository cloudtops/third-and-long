# Stat leaders — the second weekly update, alongside standings.py and power.py.
#
# WEEK is the dateline. Blank = the whole section is hidden, so the site never
# shows stale leaders.
#
# LEADERS: blocks separated by a blank line. The first line of a block is the
# category heading — you pick the categories, they aren't fixed. Every line
# after it is a leader:
#
#     Player, Team, Value
#     Player, Value
#
# Team is optional and colors the row. It can be a nickname or the full club
# name. If the whole row IS a club — "San Francisco 49ers, 70.3%" — it gets that
# club's color too, no second name needed.
#
# Rank is optional. Start a line with "1." or "T-1." and it prints exactly that;
# leave it off and the build numbers down the list for you:
#
#     Passing Yards
#     1. Sam Darnold, Seahawks, 253
#     2. Drake Maye, Patriots, 241
#
# Ties: list the names on one line, separated by commas, with the value last.
#
#     T-1. Derrick Henry, D&rsquo;Andre Swift, 3
#
# Order is preserved exactly as you type it — nothing gets re-sorted, so "4.5",
# "1,204" and "12 (T-1st)" all work as values. List as many or as few per
# category as you like. A misspelled team stops the build and names it.

WEEK = "After Week 14"

LEADERS = """

Passing Yards
1. Joe Burrow (CIN), 3,759
2. Jordan Love (GB), 3,662
3. Kirk Cousins (MIN), 3,616

Passing TDs
1. Joe Burrow (CIN), 30
2. Brock Purdy (SF), 29
3. Dak Prescott (DAL), 28

Rushing Yards
1. Jahmyr Gibbs (DET), 1,337
2. James Cook (BUF), 1,326
3. Chuba Hubbard (CAR), 1,254

Rushing TDs
1. Jahmyr Gibbs (DET), 17
2. Chuba Hubbard (CAR), 15
3. James Cook (BUF), 13

Receiving Yards
1. Jaxon Smith-Njigba (SEA), 1,548
2. CeeDee Lamb (DAL), 1,341
3. Ja&rsquo;Marr Chase (CIN), 1,176

Receiving TDs
1. Jaxon Smith-Njigba (SEA), 14
T-2. CeeDee Lamb (DAL), George Kittle (SF), Christian Watson (GB), 10
T-5. Isaiah Likely (NYG), Amon-Ra St. Brown (DET), 9

Team DVOA
1. San Francisco 49ers, 38.8%
2. Buffalo Bills, 25.2%
3. Seattle Seahawks, 22.4%

Sacks
1. Boye Mafe (CIN), 13.5
2. David Bailey (NYJ), 12.5
3. Greg Rousseau (BUF), 12.0
"""
