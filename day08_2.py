#!/usr/bin/python

# https://adventofcode.com/2025/day/8

import sys
import math

# format: list of 3 digits, comma,separated

lines = [line.strip() for line in sys.stdin.readlines()]
boxes = [tuple(line.split(',')) for line in lines]
boxes = [(float(x), float(y), float(z)) for (x, y, z) in boxes]

cache = {}
def dist(v):
    (x1, y1, z1, x2, y2, z2) = v
    if (x1, y1, z1, x2, y2, z2) in cache:
        return cache[(x1, y1, z1, x2, y2, z2)]
    elif (x2, y2, z2, x1, y1, z1) in cache:
        return cache[(x2, y2, z2, x1, y1, z1)]

    res = math.sqrt((x2 - x1)**2 + (y2 - y1)**2 + (z2 - z1)**2)
    cache[(x1, y1, z1, x2, y2, z2)] = res
    return res

links = []
for i in range(len(boxes) - 1):
    for j in range(i + 1, len(boxes)):
        (x1, y1, z1) = boxes[i]
        (x2, y2, z2) = boxes[j]
        links.append((x1, y1, z1, x2, y2, z2))

# obviously catastrophically inefficient
# but trivial
links.sort(key=dist)

circuits = {}
for i in range(len(links)):
    (x1, y1, z1, x2, y2, z2) = links[i]
    print((x1, y1, z1, x2, y2, z2))
    if (x1, y1, z1) not in circuits:
        circuits[(x1, y1, z1)] = [(x1, y1, z1)]
    if (x2, y2, z2) not in circuits:
        circuits[(x2, y2, z2)] = [(x2, y2, z2)]

    # already in same circuit
    if circuits[(x1, y1, z1)] == circuits[(x2, y2, z2)]:
        continue

    for (x, y, z) in circuits[(x2, y2, z2)]:
        circuits[(x1, y1, z1)].append((x, y, z))
        circuits[(x, y, z)] = circuits[(x1, y1, z1)]

    circuits[(x2, y2, z2)] = circuits[(x1, y1, z1)]

    # => we're joining everything into a single circuit
    if len(circuits[(x1, y1, z1)]) == len(boxes):
        print(x1 * x2)
        break
