import fileinput
import numpy as np
import sympy as sp

uniqueKeys = {}
currInd = 0
def getKeysFromLine(l):
    global currInd
    l = l.replace('\n', '')
    if "is at" in l:
        key, pos = l.split(" is at ")
        if key not in uniqueKeys.keys():
            uniqueKeys[key] = currInd
            currInd += 1
    elif "is between" in l:
        key, pos = l.split(" is between ")
        if key not in uniqueKeys.keys():
            uniqueKeys[key] = currInd
            currInd += 1
        extra1, extra2 =  pos.split(" and ")
        if extra1 not in uniqueKeys.keys():
            uniqueKeys[extra1] = currInd
            currInd += 1
        if extra2 not in uniqueKeys.keys():
            uniqueKeys[extra2] = currInd
            currInd += 1
    else:
        l = l.replace("+", "")
        key, second = l.split(" is ")
        if key not in uniqueKeys.keys():
            uniqueKeys[key] = currInd
            currInd += 1
        _, relativeTo = second.split(" from ")
        if relativeTo not in uniqueKeys.keys():
            uniqueKeys[relativeTo] = currInd
            currInd += 1


input = fileinput.input('day7/input.txt')
for line in input:
    getKeysFromLine(line)
input.close()
print(currInd)

bigMatrix = []
def convertLineToVector(l):
    l = l.replace('\n', '')
    global currInd
    returnVector = [0] * (currInd + 2)
    if "is at" in l:
        key, pos = l.split(" is at ")
        returnVector[uniqueKeys[key]] = 1
        returnVector[currInd] = int(pos.split(",")[0])
        returnVector[currInd + 1] = int(pos.split(",")[1])
    elif "is between" in l:
        key, pos = l.split(" is between ")
        returnVector[uniqueKeys[key]] = 2
        returnVector[uniqueKeys[pos.split(" and ")[0]]] = -1
        returnVector[uniqueKeys[pos.split(" and ")[1]]] = -1
    else:
        l = l.replace("+", "")
        key, second = l.split(" is ")
        pos, relativeTo = second.split(" from ")
        returnVector[uniqueKeys[key]] = 1
        returnVector[uniqueKeys[relativeTo]] = -1
        returnVector[currInd] = int(pos.split(",")[0])
        returnVector[currInd + 1] = int(pos.split(",")[1])
    return returnVector

input = fileinput.input('day7/input.txt')
for line in input:
    bigMatrix.append(convertLineToVector(line))
input.close()

linearSystem = np.array(bigMatrix)
rref, pivots = sp.Matrix(linearSystem).rref()
if (uniqueKeys["X"] not in pivots):
    print("We've got issues Boss")
print(rref[pivots.index(uniqueKeys["X"]), currInd], rref[pivots.index(uniqueKeys["X"]), currInd + 1])