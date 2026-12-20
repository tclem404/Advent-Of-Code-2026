import fileinput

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
    seen = set()
    seen.add(a)
    dist = 0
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


cornerDistances = [(corners[1], bfsPair(corners[0], corners[1])),(corners[2], bfsPair(corners[0], corners[2])),(corners[3], bfsPair(corners[0], corners[3]))]

cornerDistances.sort(key=lambda x: x[1])
middleDist = cornerDistances[0][1] // 2 + cornerDistances[1][1] // 2

def bfs(a):
    seen = set()
    seen.add(a)
    dist = 0
    nodes = [a]

    while len(seen) < numLights:
        dist += 1
        if dist > middleDist:
            return set(nodes)
        nextSet = []
        for node in nodes:
            for con in conSet[node]:
                if con not in seen:
                    nextSet.append(con)
                    seen.add(con)
        nodes = nextSet

distList1 = bfs(corners[0])
distList2 = bfs(cornerDistances[0][0])

for i in distList1:
    if i in distList2:
        print(i + 1)