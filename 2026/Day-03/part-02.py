# Solution: 2675

with open("input.txt", "r") as f:
    data = [x.strip() for x in f]

grid = []
for i, line in enumerate(data):
    for j, cell in enumerate(line):
        if cell == "#":
            grid += [(i, j)]

squares = 0
for i, (si, sj) in enumerate(grid):
    for ri, rj in grid[i + 1 :]:
        if rj <= sj:
            continue

        delta_row = ri - si
        delta_column = rj - sj

        other_1 = (ri + delta_column, rj - delta_row)
        other_2 = (other_1[0] - delta_row, other_1[1] - delta_column)

        if other_1 in grid and other_2 in grid:
            squares += 1

print(squares)
