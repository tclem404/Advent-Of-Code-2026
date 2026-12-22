import fileinput

locations = {}
input = fileinput.input('day7/input.txt')
duplicates = set()
def resolveLine(l):
    l = l.replace('\n', '')
    if "is at" in l:
        key, pos = l.split(" is at ")
        if key in locations.keys():
            duplicates.add(key)
        if len(pos.split(",")) != 2:
            print("Error, position too long?", key)
        locations[key] = [0, int(pos.split(",")[0]), int(pos.split(",")[1])]
    elif "is between" in l:
        key, pos = l.split(" is between ")
        if key in locations.keys():
            duplicates.add(key)
        if len(pos.split(" and ")) != 2:
            print("Error, position too long?", key)
        locations[key] = [1, pos.split(" and ")[0], pos.split(" and ")[1]]
    else:
        l = l.replace("+", "")
        key, second = l.split(" is ")
        if key in locations.keys():
            duplicates.add(key)
        pos, relativeTo = second.split(" from ")
        if len(pos.split(",")) != 2:
            print("Error, position too long?")
        locations[key] = [2, (int(pos.split(",")[0]), int(pos.split(",")[1])), relativeTo]

def reconstructLine(key):
    if locations[key][0] == 0:
        return f"{key} is at {locations[key][1]},{locations[key][2]}"
    elif locations[key][0] == 1:
        return f"{key} is between {locations[key][1]} and {locations[key][2]}"
    else:
        xSign = "+" if locations[key][1][0] >= 0 else ""
        ySign = "+" if locations[key][1][1] >= 0 else ""
        return f"{key} is {xSign}{locations[key][1][0]},{ySign}{locations[key][1][1]} from {locations[key][2]}"

def checkLine(key):
    input = fileinput.input('day7/input.txt')
    for line in input:
        if str(reconstructLine(key)) == str(line).replace('\n', ''):
            input.close()
            return True
    input.close()
    return False

def resolveKey(key):
    if key in duplicates:
        print("duplicate in Shovel path?")
    if locations[key][0] != -1 and not checkLine(key):
        print("Check Line: ", key, locations[key], reconstructLine(key))
    if key not in locations:
        print(f"Key {key} not found in locations")
        return 0, 0
    if locations[key][0] == 0 or locations[key][0] == -1:
        return locations[key][1], locations[key][2]
    elif locations[key][0] == 1:
        x1, y1 = resolveKey(locations[key][1])
        x2, y2 = resolveKey(locations[key][2])
        locations[key] = [-1, (x1 + x2) / 2.0, (y1 + y2) / 2.0]
        return (x1 + x2) / 2.0, (y1 + y2) / 2.0
    else:
        if locations[key][0] != 2:
            print("Err: Invalid Key")
        pos, relativeTo = locations[key][1], locations[key][2]
        relPos = resolveKey(relativeTo)
        locations[key] = [-1, relPos[0] + pos[0], relPos[1] + pos[1]]
        return relPos[0] + pos[0], relPos[1] + pos[1]

for line in input:
    resolveLine(str(line))
input.close()

#print(locations)

#for key in locations.keys():
#    print(f"{key} is at {resolveKey(key)}")
print(resolveKey("SHOVEL"))