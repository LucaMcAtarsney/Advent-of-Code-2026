# maybe school maths was important... / god bless sets / hated this problems
with open("day3/input.txt") as f:
    grid = f.read().splitlines()

trees = [(r,c) for r, row in enumerate(grid) for c, ch in enumerate(row) if ch == "#"]
squares = set()
tree_set = set(trees)

for i, tree1 in enumerate(trees):
    r1, c1 = tree1
    for j, tree2 in enumerate(trees):
        if i == j:
            continue

        r2, c2 = tree2
        dr = r2 - r1
        dc = c2 - c1

        for r3, c3 in [(-dc,dr), (dc,-dr)]:
            C = (r1 + r3, c1 + c3)
            D = (r2 + r3, c2 + c3)

            if C in tree_set and D in tree_set:
                squares.add(tuple(sorted((tree1, tree2, C, D))))

print(len(squares))