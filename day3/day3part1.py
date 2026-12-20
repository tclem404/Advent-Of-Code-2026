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
        for size in range(1, min(rows - i, cols - j)):
            if (i + size, j) in positions and (i, j + size) in positions and (i + size, j + size) in positions:
                squares += 1

print(squares)