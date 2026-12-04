from collections import Counter
from math import prod

# actually learnt to use counter

with open("day1/input.txt") as f:
    c = Counter(f.read().splitlines())

mult_top3 = prod(int(k) for k, _ in c.most_common(3))
print(mult_top3)
