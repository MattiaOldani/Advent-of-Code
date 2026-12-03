# Solution: 427

with open("input.txt", "r") as f:
    data = [x.strip() for x in f]

grid = []
for i, line in enumerate(data):
    for j, cell in enumerate(line):
        if cell == "#":
            grid += [(i, j)]

squares = 0
for si, sj in grid:
    same_row = list(filter(lambda x: x[0] == si and x[1] > sj, grid))
    same_column = list(filter(lambda x: x[0] > si and x[1] == sj, grid))

    for _, rj in same_row:
        for ci, _ in same_column:
            if abs(si - ci) == abs(sj - rj) and (ci, rj) in grid:
                squares += 1

print(squares)
