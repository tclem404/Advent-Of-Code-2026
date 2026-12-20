import fileinput
import sys

sys.setrecursionlimit(5000)

actions = [action.replace('\n', '').replace('[', '').replace(']', '') for action in fileinput.input('day5/input.txt').readline().split(" ")]

reachableNums = set()
def evalOptions(currNum):
    for action in actions:
        nextNum = evalAction(currNum, action)
        if nextNum >= 10000 or nextNum in reachableNums:
            continue
        reachableNums.add(nextNum)
        evalOptions(nextNum)

def evalAction(num, action):
    if action == "bksp":
        return int(("0" + str(num))[:-1])
    elif action == "oct":
        return int(format(num, 'o'))
    elif action.find("->") != -1:
        a, b = action.split("->")
        return int(str(num).replace(a, b))
    elif action[0] == '/':
        return num // int(action[1:])
    elif action[0] == "*":
        return num * int(action[1:])
    else:
        return int(str(num) + action)

evalOptions(0)
print(sum(reachableNums))