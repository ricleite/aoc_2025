#/usr/bin/python

# https://adventofcode.com/2025/day/5

import sys

lines = [line.strip() for line in sys.stdin.readlines()]

# format:
# "n1-n2" for the first few lines
# empty lines
# "n" in the last few lines

idx = lines.index("")
ranges = lines[:idx]

ranges = [tuple(r.split("-")) for r in ranges]
ranges = [(int(n1), int(n2)) for (n1, n2) in ranges]

# a bit complex, but "reduce" ranges to eliminate overlapping regions
while True:
    changes = False
    ranges.sort(key = lambda ns: ns[0])
    for i in range(0, len(ranges) - 1):
        (n1, n2) = ranges[i]
        (n3, n4) = ranges[i+1]
        assert(n1 <= n3)

        if n3 <= n2 + 1:
            changes = True
            print(n1, n2, n3, n4)
            ranges.remove((n1, n2))
            ranges.remove((n3, n4))
            ranges.append((min(n1, n3), max(n2, n4)))
            break

    if changes == False:
        break

total = 0
for (n1, n2) in ranges:
    print(n1, n2)
    total += (n2 - n1) + 1

print(total)
