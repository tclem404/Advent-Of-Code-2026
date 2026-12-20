import fileinput

lightConns = [line.replace("\n", "").split("-") for line in fileinput.input('day6/input.txt')]
lightConns = [(int(l1), list(map(int, cons.split(",")))) for l1, cons in lightConns]

numLights = max(map(lambda x: max(x[0], max(x[1])), lightConns))


maxDist = [[numLights + 1 for _ in range(numLights)] for _ in range(numLights)]
for i in range(numLights):
    maxDist[i][i] = 0
for light, cons in lightConns:
    for con in cons:
        maxDist[light - 1][con - 1] = 1
        maxDist[con - 1][light - 1] = 1

corners = [i for i in range(numLights) if sum([1 for val in maxDist[i] if val == 1]) == 2]

for i in range(numLights):
    for j in range(numLights):
        for k in range(numLights):
            maxDist[i][j] = min(maxDist[i][j], maxDist[i][k] + maxDist[k][j])

for i in range(numLights):
    if maxDist[i][corners[0]] == maxDist[i][corners[1]] and maxDist[i][corners[0]] == maxDist[i][corners[2]] and maxDist[i][corners[0]] == maxDist[i][corners[3]]:
        print(i + 1)
        break