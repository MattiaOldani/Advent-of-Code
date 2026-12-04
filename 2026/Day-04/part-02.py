# Solution: 1755

from math import ceil

with open("input.txt", "r") as f:
    barcode = f.read().replace("\n", "").strip()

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
        print(i)
        break
