from collections import Counter

TARGET = "rvbgyo"

def optimise(path):
    c = Counter(path)
    print(c)
    new_path = ""
    for ch in TARGET:
        new_path += ch * c[ch]

    return new_path

with open("day2/input.txt") as f:
    path = optimise(f.read().strip())

COLOURS = "roygbv" # boards of canada?!
distance = 0
curr = "r"

def step(a, b):
    return (COLOURS.index(b) - COLOURS.index(a) - 1) % 6 + 1

for i in range(len(path)):
    distance += step(curr,path[i])
    curr = path[i]

print(distance)