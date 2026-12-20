import fileinput

inputLine = 'r' + fileinput.input('day2/input.txt').readline().replace('\n', '')

def toInt(pos):
    if pos == 'r':
        return 0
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

posList = [toInt(char) for char in inputLine]

dist = 0
for i in range(len(posList) - 1):
    addedDist = posList[i + 1] - posList[i]
    if addedDist <= 0:
        addedDist += 6
    print(addedDist)
    dist += addedDist

print(dist)