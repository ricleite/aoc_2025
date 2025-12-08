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
ingredients = lines[idx+1:]

ranges = [tuple(r.split("-")) for r in ranges]
ranges = [(int(n1), int(n2)) for (n1, n2) in ranges]
ingredients = [int(i) for i in ingredients]

total = 0
for i in ingredients:
    for (n1, n2) in ranges:
        if i >= n1 and i <= n2:
            total += 1
            break

print(total)
