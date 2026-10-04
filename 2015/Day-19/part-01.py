# Solution: 576

from collections import defaultdict

with open("input.txt", "r") as f:
    data, formula = f.read().strip().split("\n\n")

subs = defaultdict(list)
for line in data.splitlines():
    start, end = line.split()
    subs[start] += [end]

formulas = set()
for start, ends in subs.items():
    index = 0
    while index < len(formula) - len(start) + 1:
        if formula[index : index + len(start)] == start:
            for end in ends:
                formulas.add(f"{formula[:index]}{end}{formula[index + len(start) :]}")

        index += 1

print(len(formulas))
