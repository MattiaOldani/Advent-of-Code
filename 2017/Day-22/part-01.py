# Solution: 5348

with open("input.txt", "r") as f:
    data = [list(x.strip()) for x in f]

grid = set()
for i, line in enumerate(data):
    for j, cell in enumerate(line):
        if cell == "#":
            grid.add((i, j))

DIRECTIONS_ORDER = ["U", "R", "D", "L"]
DIRECTIONS = {"D": (1, 0), "U": (-1, 0), "R": (0, 1), "L": (0, -1)}

direction = "U"
ci, cj = len(data) // 2, len(data[0]) // 2

count = 0
for _ in range(10000):
    if (ci, cj) in grid:
        grid.remove((ci, cj))
        direction = DIRECTIONS_ORDER[(DIRECTIONS_ORDER.index(direction) + 1) % 4]
    else:
        count += 1
        grid.add((ci, cj))
        direction = DIRECTIONS_ORDER[(DIRECTIONS_ORDER.index(direction) + 3) % 4]

    mi, mj = DIRECTIONS[direction]
    ci, cj = ci + mi, cj + mj

print(count)
