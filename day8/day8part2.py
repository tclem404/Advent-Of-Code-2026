import fileinput
import math

# should take sqrt(n) steps from startInd, so 
inputFile = fileinput.input('day8/input.txt')
seed = inputFile.readline().replace("Seed: ", "").replace('\n', '')
startInd = int(inputFile.readline().replace("Password start: ", "").replace('\n', '')) + 100000000000000 - 1
pwLen = int(inputFile.readline().replace("Password length: ", "").replace('\n', ''))
startLen = len(seed)

# do not have scratch paper so now we get to use comments as scratch
# len after n steps is 1/2 * n^2 + 1/2 * n + startLen
# want to find min n st f(n) > currInd -> 
# n^2 + n + 2 * (startLen - currInd - 1) = 0 -> ceil of quad form with addition
def getStepFromInd(currInd):
    c = 2 * (startLen - currInd - 1)
    return math.ceil((-1 + math.sqrt(1 - 4 * c)) / 2)

def lenAfterStep(stepNum):
    return (stepNum * (stepNum + 1)) // 2 + startLen

def backTrace(currInd):
    stepNum = getStepFromInd(currInd)
    nextInd = 2 * stepNum - 2 - (currInd - lenAfterStep(stepNum - 1))
    if nextInd < startLen:
        return seed[nextInd]
    return backTrace(nextInd)

password = ""
for ind in range(startInd, startInd + pwLen):
    password += backTrace(ind)
print(password)