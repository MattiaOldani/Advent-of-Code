# Solution: 6013

from collections import Counter

with open("input.txt", "r") as f:
    program = Counter(f.read().strip())

WAYPOINTS = "roygbv"

steps = 0
start = "r"
while program:
    step = 6
    while True:
        if start in program:
            steps += step
            program[start] -= 1
            if program[start] == 0:
                del program[start]
            break
        else:
            step -= 1
            start = WAYPOINTS[(6 + WAYPOINTS.index(start) - 1) % 6]

print(steps)
