import fileinput
from collections import Counter

inputLine = 'r' + fileinput.input('day2/input.txt').readline().replace('\n', '')

def toInt(pos):
    if pos == 'r':
        return 6
    elif pos == 'o':
        return 1
    elif pos == 'y':
        return 2
    elif pos == 'g':
        return 3
    elif pos == 'b':
        return 4
    elif pos == 'v':
        return 5

posMap = Counter([toInt(char) for char in inputLine])
currKey = 6

totalDist = 0
while currKey > 0:
    totalDist += 6 * (posMap[currKey] - 1)
    nextKey = currKey - 1
    while nextKey > 0 and nextKey not in posMap:
        nextKey -= 1

    if nextKey > 0:
        totalDist += 6 + nextKey - currKey
    currKey = nextKey


print(totalDist)