#!/usr/bin/python

# https://adventofcode.com/2025/day/10

import sys

# format: "[.##.] (3) (1,3) (2) (2,3) (0,2) (0,1) {3,5,4,7}"

buttons_for_joltage = []
joltages = []
for line in sys.stdin.readlines():
    ls = line.strip().split(" ")
    # ignore first section, not necessary
    bs = [s.replace("(", "").replace(")", "") for s in ls[1:-1]]
    buttons_for_joltage.append([[int(x) for x in s] for s in [b.split(",") for b in bs]])
    joltages.append(int(j) for j in ls[-1].replace("{", "").replace("}", "").split(","))

presses = 0

# quite a complex one
# do bfs to find the fewest presses
for i in range(len(joltages)):
    joltage = tuple(joltages[i])
    buttons = buttons_for_joltage[i]

    cache = {}
    curr = [(0, tuple([0] * len(joltage)))]
    while len(curr) > 0:
        next = []
        for (number_of_presses, state) in curr:
            if state in cache and cache[state] <= number_of_presses:
                continue

            cache[state] = number_of_presses
            if state == joltage:
                print(f"For '{joltage}': {number_of_presses}")
                presses += number_of_presses
                next = []
                break

            for button in buttons:
                new_state = list(state)
                for b in button:
                    new_state[b] += 1

                if all([new_state[i] <= joltage[i] for i in range(len(joltage))]):
                    next.append((number_of_presses + 1, tuple(new_state)))

        print(len(next))
        curr = next

print(presses)