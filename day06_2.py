#!/usr/bin/python

# https://adventofcode.com/2025/day/6

import sys

# format: n numbers, space seperated
# last line has n operations
lines = [line for line in sys.stdin.readlines()]

num = lines[:-1]
ops = lines[-1].split()

max_x = len(num)
max_y = len(num[0])

# break by column
columns = []
last_y = 0
for y in range(0, max_y):
    if all([line[y] == ' ' for line in num]) or y == max_y - 1:
        columns.append([line[last_y:y] for line in num])
        last_y = y + 1

print(len(columns), len(ops))
assert(len(columns) == len(ops))

total = 0

for i in range(0, len(ops)):
    max_c_y = len(columns[i][0])
    res = 0 if ops[i] == '+' else 1
    for y in range(0, max_c_y):
        n = "".join([columns[i][x][y] for x in range(0, max_x)])
        n = int(n)
        print(f"n {n}")
        if ops[i] == '+':
            res += n
        else:
            res *= n

    print(f"res {res}")
    total += res

print(total)
