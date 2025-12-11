#!/usr/bin/python

# https://adventofcode.com/2025/day/9

import sys

# format: list of 2 digits, comma,separated

lines = [line.strip() for line in sys.stdin.readlines()]
tiles = [tuple(line.split(',')) for line in lines]
tiles = [(int(x), int(y)) for (x, y) in tiles]

# shamelessly copied from day 8
cache = {}
def dist(v):
    (x1, y1, x2, y2) = v
    if (x1, y1, x2, y2) in cache:
        return cache[(x1, y1, x2, y2)]
    elif (x2, y2, x1, y1) in cache:
        return cache[(x2, y2, x1, y1)]

    res = (abs(x2 - x1) + 1) * (abs(y2 - y1) + 1)
    cache[(x1, y1, x2, y2)] = res
    return res

corners = []
for i in range(len(tiles) - 1):
    for j in range(i + 1, len(tiles)):
        (x1, y1) = tiles[i]
        (x2, y2) = tiles[j]
        corners.append((x1, y1, x2, y2))

corners.sort(key=dist, reverse = True)

print(cache[corners[0]])
