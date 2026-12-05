# Solution: 22644

from itertools import product


def solve(moves) -> set[int]:
    start = 0
    finals = set()

    for move in moves:
        match move[0]:
            case "b":
                start //= 10
            case "o":
                start = int(format(start, "o"))
            case "/":
                start //= int(move[1:])
            case "*":
                start *= int(move[1:])
            case _:
                if "->" in move:
                    src, dst = move.split("->")
                    start = int(str(start).replace(src, dst))
                else:
                    start = start * 10 + int(move)

        finals.add(start)

    return finals


with open("input.txt", "r") as f:
    moves = f.read().strip().split()

finals = set()
for dcr in product(moves, repeat=3):
    finals = finals.union(solve(dcr))

print(sum(finals))
