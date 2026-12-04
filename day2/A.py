with open("day2/input.txt") as f:
    path = f.read().strip()

COLOURS = "roygbv"
distance = 0
curr = "r"

def step(a, b):
    return (COLOURS.index(b) - COLOURS.index(a) - 1) % 6 + 1 # python modulo acts differently to every programming langiage ever

for i in range(len(path)):
    distance += step(curr,path[i])
    curr = path[i]
print(distance)
