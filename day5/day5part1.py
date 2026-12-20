import fileinput
from functools import cache

actions = [action.replace('\n', '').replace('[', '').replace(']', '') for action in fileinput.input('day5/input.txt').readline().split(" ")]

reachableNums = set()
@cache
def evalOptions(currNum, steps):
    if steps == 0:
        return
    
    for action in actions:
        nextNum = evalAction(currNum, action)
        reachableNums.add(nextNum)
        evalOptions(nextNum, steps - 1)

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

evalOptions(0, 3)
print(sum(reachableNums))