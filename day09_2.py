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

dirs = {
    # curr, tan, next => tan, spikes
    # spikes are extra points that are "outside", to avoid matches
    ((1, 0), (0, 1), (0, 1)): ((-1, 0), [(-1, 1)]),
    ((1, 0), (0, 1), (0, -1)): ((1, 0), [(1, 1), (1, -1), (-1, 1)]),
    ((1, 0), (0, -1), (0, -1)): ((-1, 0), [(-1, -1)]),
    ((1, 0), (0, -1), (0, 1)): ((1, 0), [(1, 1), (1, -1), (-1, -1)]),

    ((-1, 0), (0, 1), (0, 1)): ((1, 0), [(1, 1)]),
    ((-1, 0), (0, 1), (0, -1)): ((-1, 0), [(1, 1), (-1, 1), (-1, -1)]),
    ((-1, 0), (0, -1), (0, -1)): ((1, 0), [(1, -1)]),
    ((-1, 0), (0, -1), (0, 1)): ((-1, 0), [(1, -1), (-1, 1), (-1, -1)]),

    ((0, 1), (1, 0), (1, 0)): ((0, -1), [(1, -1)]),
    ((0, 1), (1, 0), (-1, 0)): ((0, 1), [(1, -1), (-1, 1), (1, 1)]),
    ((0, 1), (-1, 0), (1, 0)): ((0, 1), [(-1, -1), (-1, 1), (1, 1)]),
    ((0, 1), (-1, 0), (-1, 0)): ((0, -1), [(-1, -1)]),

    ((0, -1), (1, 0), (1, 0)): ((0, 1), [(1, 1)]),
    ((0, -1), (1, 0), (-1, 0)): ((0, -1), [(1, -1), (1, 1), (-1, -1)]),
    ((0, -1), (-1, 0), (1, 0)): ((0, -1), [(1, -1), (-1, 1), (-1, -1)]),
    ((0, -1), (-1, 0), (-1, 0)): ((0, 1), [(-1, 1)]),
}

def vec(v1, v2):
    (x1, y1) = v1
    (x2, y2) = v2
    (dx, dy) = (x2 - x1, y2 - y1)
    dx = max(-1, min(1, dx))
    dy = max(-1, min(1, dy))
    return (dx, dy)

(ox, oy) = vec(tiles[-1], tiles[0])
# NOTE: hardcoded and and could color the "wrong" side - to color the other side
# need to multiply these values by -1
(tx, ty) = (-oy, -ox)
fakes = []
for i in range(len(lines)):
    (dx, dy) = vec(tiles[i], tiles[(i+1) % len(tiles)])
    ((tx, ty), spikes) = dirs[((ox, oy), (tx, ty), (dx, dy))]
    (ox, oy) = (dx, dy)
    # add spikes that "block" outside matches
    for (x, y) in spikes:
        fakes.append((tiles[i][0] + x, tiles[i][1] + y))
    # add also inside points for really segments
    (x1, y1) = tiles[i]
    (x2, y2) = tiles[(i+1) % len(tiles)]
    (dx, dy) = (x2 - x1, y2 - y1)
    while abs(dx) > 100:
        dx = (dx - 100) if dx > 0 else (dx + 100)
        fakes.append((tiles[i][0] + dx, tiles[i][1]))
    while abs(dy) > 100:
        dy = (dy - 100) if dy > 0 else (dy + 100)
        fakes.append((tiles[i][0], tiles[i][1] + dy))

for fake in fakes:
    tiles.append(fake)

for (x1, y1, x2, y2) in corners:
    intercept = False
    for (x, y) in tiles:
        if (x1 > x > x2 or x2 > x > x1) and (y1 > y > y2 or y2 > y > y1):
            intercept = True
            break

    if intercept == False:
        print(cache[(x1, y1, x2, y2)], (x1, y1, x2, y2))
        break
