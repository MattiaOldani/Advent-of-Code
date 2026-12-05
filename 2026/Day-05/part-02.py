# Solution: 39659180


def check_move(start: int, move: str) -> tuple[int, bool]:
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

    return (start, True) if start <= 9999 else (-1, False)


with open("input.txt", "r") as f:
    moves = f.read().strip().split()

finals = set()

starters = {0}
while starters:
    new_starters = set()

    for start in starters:
        for move in moves:
            result, is_possible = check_move(start, move)
            if is_possible and result not in finals:
                finals.add(result)
                new_starters.add(result)

    starters = new_starters

print(sum(finals))
