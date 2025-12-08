#!/usr/bin/python

# https://adventofcode.com/2025/day/4

import sys

# format: 2d grid with '.' and '@'
lines = [ [c for c in line.strip()] for line in sys.stdin.readlines()]

max_x = len(lines)
max_y = len(lines[0])

total = 0
removeable = []
while True:
    for x in range(0, max_x):
        for y in range(0, max_y):
            if lines[x][y] != '@':
                continue

            neigh = 0
            for (dx, dy) in [(0, 1), (1, 0), (0, -1), (-1, 0), (1, 1), (-1, -1), (1, -1), (-1, 1)]:
                nx = x + dx
                ny = y + dy
                if nx >= 0 and nx < max_x and ny >= 0 and ny < max_y and lines[nx][ny] == '@':
                    neigh += 1

            if neigh < 4:
                removeable.append((x, y))

    total += len(removeable)
    if len(removeable) == 0:
        break

    for (x, y) in removeable:
        lines[x][y] = 'x';

    removeable = []

print(total) 
