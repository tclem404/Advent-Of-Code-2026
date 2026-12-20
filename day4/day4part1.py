import fileinput

inputLines = [line.replace('\n', '') for line in fileinput.input('day4/input.txt')]

instructions = 0
for line in inputLines:
    
    for subStrLen in range(1, len(line) + 1):
        if subStrLen == len(line):
            instructions += subStrLen
            break
        currIns = ['' for _ in range(subStrLen)]
        valid = True
        for subStr in [line[x: min(x + subStrLen, len(line))] for x in range(0, len(line) + subStrLen, subStrLen)]:
            for i in range(len(subStr)):
                char = subStr[i]
                if char == '?':
                    continue
                elif currIns[i] == '':
                    currIns[i] = char
                elif currIns[i] != char:
                    valid = False
                    break

            if not valid:
                break

        if valid:
            instructions += subStrLen
            break
    
print(instructions)