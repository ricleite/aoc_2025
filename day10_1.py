#!/usr/bin/python

# https://adventofcode.com/2025/day/10

import sys

# format: "[.##.] (3) (1,3) (2) (2,3) (0,2) (0,1) {3,5,4,7}"

diagrams = []
buttons_for_diagram = []
for line in sys.stdin.readlines():
    ls = line.strip().split(" ")
    diagrams.append(ls[0].replace("[", "").replace("]", ""))
    bs = [s.replace("(", "").replace(")", "") for s in ls[1:-1]]
    buttons_for_diagram.append([[int(x) for x in s] for s in [b.split(",") for b in bs]])
    # and ignore last section, not necessary

presses = 0

# quite a complex one
# do bfs to find the fewest presses
for i in range(len(diagrams)):
    diagram = diagrams[i]
    buttons = buttons_for_diagram[i]

    cache = {}
    curr = [(0, "." * len(diagram))]
    while len(curr) > 0:
        next = []
        for (number_of_presses, state) in curr:
            if state in cache and cache[state] <= number_of_presses:
                continue

            cache[state] = number_of_presses
            if state == diagram:
                print(f"For '{diagram}': {number_of_presses}")
                presses += number_of_presses
                next = []
                break

            for button in buttons:
                new_state = list(state)
                for b in button:
                    new_state[b] = '.' if state[b] == '#' else '#'

                next.append((number_of_presses + 1, "".join(new_state)))

        print(len(next))
        curr = next

print(presses)