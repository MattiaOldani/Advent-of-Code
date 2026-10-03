# Solution: 1799


def create_bridge(start: tuple, couples: list) -> tuple[int, int]:
    value = start[0] + start[1]

    max_length = 0
    best_bridge = 0
    for i, (c1, c2) in enumerate(couples):
        if start[1] not in [c1, c2]:
            continue

        new_start = (c1, c2) if c1 == start[1] else (c2, c1)
        others = couples[:i].copy() + couples[i + 1 :].copy()

        bridge_value, bridge_length = create_bridge(new_start, others)
        if bridge_length == max_length:
            best_bridge = max(best_bridge, bridge_value)
        elif bridge_length > max_length:
            max_length = bridge_length
            best_bridge = bridge_value

    return value + best_bridge, max_length + 1


with open("input.txt", "r") as f:
    couples = sorted([list(map(int, x.strip().split("/"))) for x in f])

max_length = 0
best_bridge = 0
for i, (c1, c2) in enumerate(couples):
    if c1 > 0 and c2 > 0:
        continue

    start = (c1, c2) if c1 == 0 else (c2, c1)
    others = couples[:i].copy() + couples[i + 1 :].copy()

    bridge_value, bridge_length = create_bridge(start, others)
    if bridge_length == max_length:
        best_bridge = max(best_bridge, bridge_value)
    elif bridge_length > max_length:
        max_length = bridge_length
        best_bridge = bridge_value

print(best_bridge)
