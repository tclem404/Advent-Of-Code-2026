import fileinput

inputFile = fileinput.input('day8/input.txt')
seed = inputFile.readline().replace("Seed: ", "").replace('\n', '')
startInd = int(inputFile.readline().replace("Password start: ", "").replace('\n', '')) - 1
pwLen = int(inputFile.readline().replace("Password length: ", "").replace('\n', ''))

seed = seed + seed[0]
step = 2
while len(seed) < startInd + pwLen + 1:
    seed = seed + seed[2 * step - 2: step - 2 : -1]
    step += 1

print(seed[startInd : startInd + pwLen])