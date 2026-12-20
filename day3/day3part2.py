import fileinput

inputText = [line.replace('\n', '') for line in fileinput.input('day3/input.txt')]

positions = {(i, j) for i, row in enumerate(inputText) for j, char in enumerate(row) if char == '#'}
print(positions)

rows = len(inputText)
cols = len(inputText[0])

squares = 0
for i in range(rows - 1):
    for j in range(cols - 1):
        if (i, j) not in positions:
            continue
        for size in range(1, min(rows, cols)):
            for rot in range(0, size):
                pos1 = (i + rot, j + size - rot)
                pos2 = (pos1[0] + size - rot, pos1[1] - rot)
                pos3 = (pos2[0] - rot, pos2[1] + rot - size)
                if pos1 in positions and pos2 in positions and pos3 in positions:
                    squares += 1

print(squares)