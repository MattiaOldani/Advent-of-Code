# Solution: FEZDNIVJWT

with open("input.txt", "r") as f:
    grid = [list(x.removesuffix("\n")) for x in f]

DIRECTIONS = {"D": (1, 0), "U": (-1, 0), "R": (0, 1), "L": (0, -1)}

letters = ""

direction = "D"
si, sj = 0, grid[0].index("|")
while grid[si][sj] != " ":
    mi, mj = DIRECTIONS[direction]

    while 0 <= si < len(grid) and 0 <= sj < len(grid[0]):
        si, sj = si + mi, sj + mj

        if grid[si][sj] in {" ", "+"}:
            break

        if grid[si][sj] in {"|", "-"}:
            continue

        letters = letters + grid[si][sj]

    if not (0 <= si < len(grid) and 0 <= sj < len(grid[0])):
        break

    if grid[si][sj] == "+":
        match direction:
            case "D" | "U":
                if sj == 0:
                    direction = "R"
                elif sj == len(grid[0]) - 1:
                    direction = "L"
                else:
                    direction = "R" if grid[si][sj - 1] == " " else "L"
            case "R" | "L":
                if si == 0:
                    direction = "D"
                elif si == len(grid) - 1:
                    direction = "U"
                else:
                    direction = "U" if grid[si + 1][sj] == " " else "D"

print(letters)
