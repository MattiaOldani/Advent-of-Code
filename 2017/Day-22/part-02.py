# Solution: 2512225

from collections import defaultdict

with open("input.txt", "r") as f:
    data = [list(x.strip()) for x in f]

grid = defaultdict(lambda: ".")
for i, line in enumerate(data):
    for j, cell in enumerate(line):
        if cell == "#":
            grid[(i, j)] = "#"

STATUS_ORDER = [".", "W", "#", "F"]
STATUS = {".": 3, "W": 0, "#": 1, "F": 2}

DIRECTIONS_ORDER = ["U", "R", "D", "L"]
DIRECTIONS = {"D": (1, 0), "U": (-1, 0), "R": (0, 1), "L": (0, -1)}

direction = "U"
ci, cj = len(data) // 2, len(data[0]) // 2

count = 0
for k in range(10000000):
    direction = DIRECTIONS_ORDER[
        (DIRECTIONS_ORDER.index(direction) + STATUS[grid[(ci, cj)]]) % 4
    ]

    grid[(ci, cj)] = STATUS_ORDER[(STATUS_ORDER.index(grid[(ci, cj)]) + 1) % 4]
    if grid[(ci, cj)] == "#":
        count += 1

    mi, mj = DIRECTIONS[direction]
    ci, cj = ci + mi, cj + mj

print(count)
