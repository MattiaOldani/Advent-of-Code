# Solution: 3579328

with open("input.txt", "r") as f:
    seq = list(f.read().strip())

for _ in range(50):
    new_seq = ""

    index = 1
    cc = seq[0]
    counter = 1
    while index < len(seq):
        if seq[index] == cc:
            counter += 1
        else:
            new_seq = f"{new_seq}{counter}{cc}"
            counter = 1
            cc = seq[index]

        index += 1

    seq = list(f"{new_seq}{counter}{cc}")

print(len(seq))
