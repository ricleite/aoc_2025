#!/usr/bin/python

# https://adventofcode.com/2025/day/12

import sys
import copy

lines = sys.stdin.readlines()
idx = 0
shape = []
shapes = []
while idx < len(lines):
    line = lines[idx].strip()
    if 'x' in line:
        break # next parsing section
    elif ":" in line:
        idx += 1
        continue
    elif len(line) == 0:
        shapes.append(shape)
        shape = []
        idx += 1
        continue

    shape.append(list(line))
    idx += 1

sizes = []
required_shapes = []

# format: "4x4: 0 0 0 0 2 0"
for line in lines[idx:]:
    ls = line.strip().split(":")
    sizes.append([int(s) for s in ls[0].split("x")])
    required_shapes.append([int(s) for s in ls[1].split()])

def print_grid(grid):
    for l in grid:
        print("".join(l))
    print("\n")

rotate_cache = {}
def rotate(shape, r):
    if (shape, r) in rotate_cache:
        return rotate_cache[(shape, r)]

    new_shape = copy.deepcopy(shapes[shape])
    max_x = len(new_shape)
    max_y = len(new_shape[0])

    for i in range(r):
        # assumption: shape is a square
        # (x, 0) => (0, x)
        # (x, y) => (max_y - y, x)
        old_shape = copy.deepcopy(new_shape)
        for x in range(max_x):
            for y in range(max_y):
                new_shape[max_y - 1 - y][x] = old_shape[x][y]

    rotate_cache[(shape, r)] = new_shape
    return rotate_cache[(shape, r)]

ops = 0
def apply(grid, required):
    global ops
    ops += 1
    if ops % 1024 == 0:
        print_grid(grid)
        print(required)
        print(ops)

    if len(required) == 0:
        return True

    max_x = len(grid)
    max_y = len(grid[0])

    shape = required[0]
    shape_x = len(shapes[shape])
    shape_y = len(shapes[shape][0])
    for x in range(max_x - shape_x + 1):
        for y in range(max_y - shape_y + 1):
            for r in range(4):
                new_shape = rotate(shape, r)
                collision = False
                for dx in range(shape_x):
                    for dy in range(shape_y):
                        if new_shape[dx][dy] == '#' and grid[x+dx][y+dy] == '#':
                            collision = True
                            break

                if collision == False:
                    new_grid = copy.deepcopy(grid)
                    for dx in range(shape_x):
                        for dy in range(shape_y):
                            new_grid[x+dx][y+dy] = new_shape[dx][dy]

                    if apply(new_grid, required[1:]):
                        return True

    return False

compatible = 0
for i in range(len(sizes)):
    (max_x, max_y) = tuple(sizes[i])
    required = []
    required_n = 0
    for j in range(len(required_shapes[i])):
        for k in range(required_shapes[i][j]):
            required.append(j)
            shape = shapes[j]
            shape_x = len(shape)
            shape_y = len(shape[0])
            for x in range(shape_x):
                for y in range(shape_y):
                    if shape[x][y] == '#':
                        required_n += 1


    grid = [['.'] * max_y for x in range(max_x)]

    print((max_x * max_y, required_n, max_x * max_y - required_n))
    if max_x * max_y > required_n:
        compatible += 1

print(len(sizes))
print(compatible)
