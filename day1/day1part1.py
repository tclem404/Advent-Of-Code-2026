import fileinput

inputArr = [int(line.replace('\n', '')) for line in fileinput.input('day1/input.txt')]

idsSeen = {}
for id in inputArr:
    if id not in idsSeen:
        idsSeen[id] = 0
    idsSeen[id] += 1

sortedIds = list(idsSeen.items())
sortedIds.sort(key=lambda x: x[1], reverse=True)
print(sortedIds[0][0] * sortedIds[1][0] * sortedIds[2][0])