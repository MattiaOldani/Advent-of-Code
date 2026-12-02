# Solution: 3485

with open("input.txt", "r") as f:
    program = f.read().strip()

WAYPOINTS = "roygbv"

steps = 0
start = "r"
for move in program:
    si = WAYPOINTS.index(start)
    fi = WAYPOINTS.index(move)
    steps += fi - si if fi > si else 6 - (si - fi)
    start = move

print(steps)
