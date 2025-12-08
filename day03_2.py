#!/usr/bin/python

# https://adventofcode.com/2025/day/3

import sys

total_jolts = 0
# format: lines, each contains a "battery bank"
for bank in sys.stdin.readlines():
    bank = bank.strip()
    # format: bunch of digits
    bank = [int(b) for b in bank]

    found = ""
    digits = 12
    pos = 0
    # keep finding the largest digits
    while (digits > 0):
        digits -= 1
        if digits > 0:
            m = max(bank[pos:-(digits)])
        else:
            m = max(bank[pos:])

        pos = bank.index(m, pos) + 1
        found += str(m)
        print(f"m {m}, pos {pos}, found {found}")

    total_jolts += int(found)

print(total_jolts)

