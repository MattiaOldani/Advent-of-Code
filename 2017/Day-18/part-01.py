# Solution: 9423

from collections import defaultdict

with open("input.txt", "r") as f:
    program = [x.strip().split() for x in f]

registers = defaultdict(lambda: 0)

sounds_played = []

pc = 0
while pc < len(program):
    current_instruction = program[pc]

    def convert(parameter):
        try:
            return int(parameter)
        except Exception:
            return parameter

    parameters = list(map(convert, current_instruction[1:]))

    match current_instruction[0]:
        case "snd":
            if isinstance(parameters[0], int):
                sounds_played += [parameters[0]]
            else:
                sounds_played += [registers[parameters[0]]]
            pc += 1
        case "set":
            if isinstance(parameters[1], int):
                registers[parameters[0]] = parameters[1]
            else:
                registers[parameters[0]] = registers[parameters[1]]
            pc += 1
        case "add":
            if isinstance(parameters[1], int):
                registers[parameters[0]] += parameters[1]
            else:
                registers[parameters[0]] += registers[parameters[1]]
            pc += 1
        case "mul":
            if isinstance(parameters[1], int):
                registers[parameters[0]] *= parameters[1]
            else:
                registers[parameters[0]] *= registers[parameters[1]]
            pc += 1
        case "mod":
            if isinstance(parameters[1], int):
                registers[parameters[0]] %= parameters[1]
            else:
                registers[parameters[0]] %= registers[parameters[1]]
            pc += 1
        case "rcv":
            break
        case "jgz":
            if isinstance(parameters[0], int):
                jump = parameters[0] > 0
            else:
                jump = registers[parameters[0]] > 0

            if jump:
                if isinstance(parameters[1], int):
                    pc += parameters[1]
                else:
                    pc += registers[parameters[1]]
            else:
                pc += 1

print(sounds_played[-1])
