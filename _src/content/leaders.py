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

WEEK = "After Week 16"

LEADERS = """

Passing Yards
1. Jordan Love (GB), 4,147
2. Joe Burrow (CIN), 4,133
3. Kirk Cousins (MIN), 4,109

Passing TDs
1. Joe Burrow (CIN), 36
2. Brock Purdy (SF), 32
T-3. Bryce Young (CAR), Dak Prescott (DAL), Jordan Love (GB), 31

Rushing Yards
1. Jahmyr Gibbs (DET), 1,564
2. James Cook (BUF), 1,497
3. Chuba Hubbard (CAR), 1,478

Rushing TDs
1. Jahmyr Gibbs (DET), 20
2. Chuba Hubbard (CAR), 18
3. D&rsquo;Andre Swift (CHI), 14

Receiving Yards
1. Jaxon Smith-Njigba (SEA), 1,734
2. CeeDee Lamb (DAL), 1,434
3. Chris Olave (NO), 1,333

Receiving TDs
1. Jaxon Smith-Njigba (SEA), 16
T-2. George Kittle (SF), Christian Watson (GB), 11
4. CeeDee Lamb (DAL), 10

Team DVOA
1. San Francisco 49ers, 32.6%
2. Seattle Seahawks, 25.2%
3. Buffalo Bills, 21.3%

Sacks
T-1. Boye Mafe (CIN), TJ Watt (PIT), 13.5
3. David Bailey (NYJ), 13.0
4. Will Anderson Jr. (HOU), 12.5
"""
