#!/usr/bin/python

# https://adventofcode.com/2025/day/10

import sys
# to use an integer programming solver
import numpy as np
from scipy.optimize import linprog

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

    # https://docs.scipy.org/doc/scipy/tutorial/optimize.html#tutorial-optimize-milp
    c = np.array([1] * len(buttons))

    A_eq = np.array([[ 1 if i in button else 0 for button in buttons] for i in range(len(joltage))])
    b_eq = np.array(joltage)
    # not sure what else to fill it with
    A_ub = A_eq
    b_ub = b_eq

    bounds = [(0, None)] * len(buttons)
    # NOTE: only supported with scipy >= 1.9
    integrality = [1] * len(buttons)
    result = linprog(c, A_ub=A_ub, b_ub=b_ub, A_eq=A_eq, b_eq=b_eq, bounds=bounds, integrality=integrality)

    print(result.message)
    print(int(result.fun))
    presses += int(result.fun)

print(presses)
