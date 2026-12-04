# Solution: 7954

from math import ceil

with open("input.txt", "r") as f:
    barcodes = [x.strip() for x in f]

moves = 0
for barcode in barcodes:
    for i in range(1, len(barcode) + 1):
        groups = list(
            filter(
                lambda x: len(x) > 0,
                [
                    "".join(
                        barcode[g + i * s]
                        for s in range(ceil(len(barcode) / i))
                        if g + i * s < len(barcode)
                    ).replace("?", "")
                    for g in range(i)
                ],
            )
        )

        if all(len(set(g)) == 1 for g in groups):
            moves += i
            break

print(moves)
