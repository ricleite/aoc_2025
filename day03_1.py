#!/usr/bin/python

# https://adventofcode.com/2025/day/3

import sys

total_jolts = 0
# format: lines, each contains a "battery bank"
for bank in sys.stdin.readlines():
    bank = bank.strip()
    # format: bunch of digits
    bank = [int(b) for b in bank]

    # pretty trivial - find the largest digit, then the second largest after it
    m = max(bank[:-1])
    pos = bank.index(m)
    n = max(bank[pos + 1:])

    print(f"m {m}, n {n}")

    total_jolts += int(str(m) + str(n))

print(total_jolts)

