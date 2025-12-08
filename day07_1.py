#!/usr/bin/python

# https://adventofcode.com/2025/day/7

import sys

# format: grid, with
# starting position, on the top, marked as "S"
# splitters marked as "^"
# otherwise only "."

lines = [line.strip() for line in sys.stdin.readlines()]

max_x = len(lines)
max_y = len(lines[0])

total_split = 0

# do it line-sweep style
beams = set([lines[0].index("S")])
for i in range(1, max_x):
    new_beams = set([])
    for beam in beams:
        if lines[i][beam] == '^':
            if beam - 1 >= 0:
                new_beams.add(beam - 1)
            if beam + 1 < max_y:
                new_beams.add(beam + 1)

            total_split += 1
        else:
            new_beams.add(beam) # beam continues

    beams = new_beams

print(total_split)
