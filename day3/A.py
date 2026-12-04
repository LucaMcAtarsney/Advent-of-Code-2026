with open("day3/input.txt") as f:
    grid = f.read().splitlines()

trees = [(r,c) for r, row in enumerate(grid) for c, ch in enumerate(row) if ch == "#"]
squares = 0

for tree in trees:
    r, c  = tree
    max_d = min(len(grid) - r - 1, len(grid) - c - 1)
    for d in range(1, max_d + 1):
        if (r + d, c) in trees and (r, c+d) in trees and (r + d, c + d) in trees:
            squares +=1

print(squares)