import fileinput
import heapq

class Node:
    def __init__(self, node, val):
        self.node = node
        self.val = val

    def __lt__(self, other):
        return self.val < other.val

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

def dij(a, b):
    h = [Node(i, val) for i, val in enumerate(maxDist[a])]
    heapq.heapify(h)

    while len(h) > 0:
        currNode = heapq.heappop(h)
        if currNode.node == b:
            return currNode.val

        for i in range(len(h)):
            h[i].val = min(h[i].val, currNode.val + maxDist[currNode.node][h[i].node])

        heapq.heapify(h)

    print("Error")
    return -1


cornerDistances = [dij(corners[0], corners[1]),dij(corners[0], corners[2]),dij(corners[0], corners[3])]
cornerDistances.sort()
middleDist = cornerDistances[0] // 2 + cornerDistances[1] // 2

remaining = list(range(numLights))
for corner in corners:
    temp = []
    for light in remaining:
        if dij(light, corner) == middleDist:
            temp.append(light)

    if len(temp) == 1:
        print(temp[0] + 1)
        break

    remaining = temp