# Solution: 207

with open("input.txt", "r") as f:
    _, formula = f.read().strip().split("\n\n")

print(
    len(list(filter(lambda x: x.isupper(), formula)))
    - formula.count("Rn")
    - formula.count("Ar")
    - 2 * formula.count("Y")
    - 1
)
