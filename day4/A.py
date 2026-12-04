with open("day4/input.txt") as f:
    lines = f.read().splitlines()

instructions = 0

def try_k(k, line):
    groups = {g:"" for g in range(k)}

    for i in range(len(line)):
        group = i % k
        groups[group] += str(line[i])

    for v in groups.values():
        v = v.replace("?","")
        if len(set(v)) > 1:
            return False

    return True

def solve(line):
    k = 0
    solved = False

    while not solved:
        k += 1
        solved = try_k(k, line)

    return k

for line in lines:
    instructions += solve(line)
print(instructions)