#!/usr/bin/python

# https://adventofcode.com/2025/day/11

import sys

# format: "aaa: you hhh"

graph = {}
for line in sys.stdin.readlines():
    ls = line.strip().split(": ")
    graph[ls[0]] = ls[1].split()

interesting = ["svr", "out", "dac", "fft"]

start = "svr"
end = "fft"

# idea: "colapse" all of the nodes that do not matter

weights = {}
for n in graph:
    weights[n] = {}
    for neigh in graph[n]:
        weights[n][neigh] = 1

while True:
    dirty = False
    for n1 in weights:
        if n1 in interesting:
            continue

        for n2 in weights:
            if n1 not in weights[n2]:
                continue

            mul = weights[n2][n1]
            del weights[n2][n1]
            for n in weights[n1]:
                if n in weights[n2]:
                    weights[n2][n] += mul * weights[n1][n]
                else:
                    weights[n2][n] = mul * weights[n1][n]

        del weights[n1]
        dirty = True
        break
        
    if dirty == False:
        break

# gives something along the lines of:
# {'svr': {'fft': 1, 'dac': 1, 'out': 2}, 'fft': {'dac': 1, 'out': 2}, 'dac': {'out': 2}}
print(weights)

for (n1, n2) in [("svr", "dac"), ("svr", "fft"), ("dac", "fft"), ("fft", "dac"), ("dac", "out"), ("fft", "out")]:
    if n2 not in weights[n1]:
        weights[n1][n2] = 0

res = (weights["svr"]["dac"] * weights["dac"]["fft"] * weights["fft"]["out"]) + (weights["svr"]["fft"] * weights["fft"]["dac"] * weights["dac"]["out"])
print(res)
