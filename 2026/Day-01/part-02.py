# Solution: 506810304

from collections import Counter
from functools import reduce

print(
    reduce(
        lambda x, y: x * y[0],
        sorted(
            Counter(int(x.strip()) for x in open("input.txt", "r")).items(),
            key=lambda x: x[1],
        )[:3],
        1,
    )
)
