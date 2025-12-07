#!/usr/bin/python

# https://adventofcode.com/2025/day/2

import sys

invalid = 0
# it is all in a single line, but still
for line in sys.stdin.readlines():
    # format: 11-22,95-115,998-1012,..
    for pair in line.split(sep=','):
        values = pair.split(sep="-")
        if len(values) != 2:
            continue

        (n1, n2) = values
        (n1, n2) = (int(n1), int(n2))
        assert(n1 < n2)

        print(f"n1 {n1}, n2 {n2}")
        for i in range(n1, n2 + 1):
            s = str(i)
            # cannot be an invalid number if it has an odd number of digits
            # (since it cannot repeat itself)
            l = len(s)
            if l % 2 != 0:
                continue

            s1 = s[0 : int(l/2)]
            s2 = s[int(l/2) : l]
            if s1 == s2:
                print(f"Adding {i}")
                invalid += i

print(invalid)
