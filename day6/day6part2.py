import fileinput
import numpy as np
import sympy as sp

lightConns = [line.replace("\n", "").split("-") for line in fileinput.input('day6/input.txt')]
lightConns = [(int(l1), list(map(int, cons.split(",")))) for l1, cons in lightConns]

numLights = max(map(lambda x: max(x[0], max(x[1])), lightConns))
conSet = {}
for light in range(numLights):
    conSet[light] = set()

for light, cons in lightConns:
    for con in cons:
        conSet[light - 1].add(con - 1)
        conSet[con - 1].add(light - 1)


maxDist = [[numLights + 1 for _ in range(numLights)] for _ in range(numLights)]
for i in range(numLights):
    maxDist[i][i] = 0
for light, cons in lightConns:
    for con in cons:
        maxDist[light - 1][con - 1] = 1
        maxDist[con - 1][light - 1] = 1

corners = [i for i in range(numLights) if sum([1 for val in maxDist[i] if val == 1]) == 2]

def bfsPair(a, b):
    print("bfsPair", a, b)
    seen = set()
    seen.add(a)
    dist = -1
    nodes = [a]

    while len(seen) < numLights:
        dist += 1
        nextSet = []
        for node in nodes:
            if node == b:
                return dist
            for con in conSet[node]:
                if con not in seen:
                    nextSet.append(con)
                    seen.add(con)
        nodes = nextSet
    return dist + 1


cornerDistances = [(corners[1], bfsPair(corners[0], corners[1])), (corners[2], bfsPair(corners[0], corners[2])),(corners[3], bfsPair(corners[0], corners[3]))]

cornerDistances.sort(key=lambda x: x[1])
middleDist = cornerDistances[0][1] // 2 + cornerDistances[1][1] // 2
print("middleDist", middleDist)

def bfs(a):
    seen = set()
    seen.add(a)
    dist = -1
    nodes = [a]

    while len(seen) < numLights:
        dist += 1
        if dist == middleDist:
            return set(nodes)
        nextSet = []
        for node in nodes:
            for con in conSet[node]:
                if con not in seen:
                    nextSet.append(con)
                    seen.add(con)
        nodes = nextSet

print(corners)
print(cornerDistances)
distList1 = bfs(corners[0])
distList2 = bfs(cornerDistances[0][0])
print(distList1)
print(distList2)

middleInd = 2025

positions = [(47,30), (29,59), (56,35)]

def bfsWithChoose(a, b):
    print("bfsWithChoose", a, b)
    seen = set()
    seen.add(a)
    dist = -1
    nodes = {a: 1}

    while len(nodes) > 0:
        dist += 1
        nextSet = {}
        for node in nodes.keys():
            amt = nodes[node]
            if node == b:
                choose = 1
                numerator = dist
                while amt != numerator:
                    numerator *= dist - choose
                    numerator //= choose + 1
                    choose += 1
                return (dist, choose)
            print(node)
            for con in conSet[node]:
                if con not in seen:
                    nextSet[con] = 0
                    seen.add(con)
                if con in nextSet:
                    nextSet[con] += amt
        nodes = nextSet

distances = [bfsWithChoose(middleInd, 0), bfsWithChoose(middleInd, 1), bfsWithChoose(middleInd, 2)]
# arb def middleInd as 0,0 in grid coords, gives linear system to solve to get back transform
options = [[choose, dist - choose] for dist, choose in distances]
currOptionSet = [0,0,0]

distancesFromOneAnother = [[choose, dist - choose] for dist, choose in [bfsWithChoose(0, 1), bfsWithChoose(0, 2), bfsWithChoose(1,2)]]

def resolveOptions(ind):
    if ind == 3:
        checkConsistentcy()
        return

    for i in range(8):
        if (i % 4) >= 2:
            options[ind][0] *= -1
        if i > 4:
            options[ind][1] *= -1
        

        if i % 2 == 0:
            currOptionSet[ind] = (options[ind][0], options[ind][1])
        else:
            currOptionSet[ind] = (options[ind][1], options[ind][0])

        resolveOptions(ind + 1)
        if (i % 4) >= 2:
            options[ind][0] *= -1
        if i > 4:
            options[ind][1] *= -1

def checkConsistentcy():
    for i in range(2):
        for j in range(i + 1, 3):
            if max(abs(currOptionSet[i][0] - currOptionSet[j][0]), abs(currOptionSet[i][1] - currOptionSet[j][1])) != max(distancesFromOneAnother[i + j - 1]):
                    return
            if min(abs(currOptionSet[i][0] - currOptionSet[j][0]), abs(currOptionSet[i][1] - currOptionSet[j][1])) != min(distancesFromOneAnother[i + j - 1]):
                return

    xPos = np.array([[currOptionSet[i][0], currOptionSet[i][1], 1, positions[i][0]] for i in range(3)])
    yPos = np.array([[currOptionSet[i][0], currOptionSet[i][1], 1, positions[i][1]] for i in range(3)])
    # Convert to SymPy Matrix and compute RREF
    rrefX, xCols = sp.Matrix(xPos).rref()
    rrefY, yCols = sp.Matrix(yPos).rref()
    if xCols == (0, 1, 2) and yCols == (0, 1, 2):
        print("Consistent solution found:", currOptionSet)
        print("Pos: ", rrefX[2,3], rrefY[2,3])

resolveOptions(0)