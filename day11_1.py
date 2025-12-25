#!/usr/bin/python

# https://adventofcode.com/2025/day/11

import sys

# format: "aaa: you hhh"

graph = {}
for line in sys.stdin.readlines():
    ls = line.strip().split(": ")
    graph[ls[0]] = ls[1].split()


start = "you"
end = "out"

# go for bfs
paths = 0
curr = [ start ]
while len(curr) > 0:
    next = []
    for n in curr:
        if n in graph:
            for neigh in graph[n]:
                if neigh == end:
                    paths += 1
                else:
                    next.append(neigh)

    print(len(next))
    curr = next

print(paths)
        