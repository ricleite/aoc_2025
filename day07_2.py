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
beams = { lines[0].index("S") : 1 }
for i in range(1, max_x):
    new_beams = {}
    for beam in beams.keys():
        if lines[i][beam] == '^':
            if beam - 1 >= 0:
                if beam - 1 not in new_beams:
                    new_beams[beam - 1] = 0

                new_beams[beam - 1] += beams[beam]
            if beam + 1 < max_y:
                if beam + 1 not in new_beams:
                    new_beams[beam + 1] = 0

                new_beams[beam + 1] += beams[beam]
        else:
            if beam not in new_beams:
                new_beams[beam] = 0

            new_beams[beam] += beams[beam] # beam continues

    beams = new_beams

print(beams)
timelines = sum([val for val in beams.values()])
print(timelines)
