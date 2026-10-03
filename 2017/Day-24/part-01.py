# Solution: 1859


def create_bridge(start: tuple, couples: list) -> int:
    value = start[0] + start[1]

    next_bridge = 0
    for i, (c1, c2) in enumerate(couples):
        if start[1] not in [c1, c2]:
            continue

        new_start = (c1, c2) if c1 == start[1] else (c2, c1)
        others = couples[:i].copy() + couples[i + 1 :].copy()
        next_bridge = max(next_bridge, create_bridge(new_start, others))

    return value + next_bridge


with open("input.txt", "r") as f:
    couples = sorted([list(map(int, x.strip().split("/"))) for x in f])

best_bridge = 0
for i, (c1, c2) in enumerate(couples):
    if c1 > 0 and c2 > 0:
        continue

    start = (c1, c2) if c1 == 0 else (c2, c1)
    others = couples[:i].copy() + couples[i + 1 :].copy()
    best_bridge = max(best_bridge, create_bridge(start, others))

print(best_bridge)
