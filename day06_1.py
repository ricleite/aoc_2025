#!/usr/bin/python

# https://adventofcode.com/2025/day/6

import sys

# format: n numbers, space seperated
# last line has n operations
lines = [line.strip().split() for line in sys.stdin.readlines()]

num = [[int(n) for n in line] for line in lines[:-1]]
ops = lines[-1]

total = 0
for i in range(0, len(ops)):
    if ops[i] == '+':
        total += sum([n[i] for n in num])
    elif ops[i] == '*':
        res = 1
        for n in num:
            res *= n[i]

        total += res
    else:
        assert(False and f"ops {ops[i]}")

print(total)
