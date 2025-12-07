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
            # cannot be an invalid number if not divisible
            # (since it cannot repeat itself)
            l = len(s)
            for div in range(2, l + 1):
                if l % div != 0:
                    continue

                add = True
                step = int(l/div)
                for idx in range(0, div - 1):
                    s1 = s[step * idx : step * (idx + 1)]
                    s2 = s[step * (idx + 1) : step * (idx + 2)]
                    if s1 != s2:
                        add = False

                if add:
                    print(f"Adding {i}")
                    invalid += i
                    break # so that we do not repeat the same number multiple times

print(invalid)
