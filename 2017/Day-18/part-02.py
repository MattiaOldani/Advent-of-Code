# Solution: 7620

from collections import defaultdict


def execute(
    program,
    current_registers,
    current_pc,
    current_queue,
    other_queue,
):
    current_instruction = program[current_pc]

    def convert(parameter):
        try:
            return int(parameter)
        except Exception:
            return parameter

    parameters = list(map(convert, current_instruction[1:]))

    pc = 1
    send = 0
    block_iteration = False

    match current_instruction[0]:
        case "snd":
            if isinstance(parameters[0], int):
                other_queue += [parameters[0]]
            else:
                other_queue += [current_registers[parameters[0]]]
            send = 1
        case "set":
            if isinstance(parameters[1], int):
                current_registers[parameters[0]] = parameters[1]
            else:
                current_registers[parameters[0]] = current_registers[parameters[1]]
        case "add":
            if isinstance(parameters[1], int):
                current_registers[parameters[0]] += parameters[1]
            else:
                current_registers[parameters[0]] += current_registers[parameters[1]]
        case "mul":
            if isinstance(parameters[1], int):
                current_registers[parameters[0]] *= parameters[1]
            else:
                current_registers[parameters[0]] *= current_registers[parameters[1]]
        case "mod":
            if isinstance(parameters[1], int):
                current_registers[parameters[0]] %= parameters[1]
            else:
                current_registers[parameters[0]] %= current_registers[parameters[1]]
        case "rcv":
            if len(current_queue) == 0:
                pc = 0
                block_iteration = True
            else:
                current_registers[parameters[0]] = current_queue.pop(0)
        case "jgz":
            jump = None
            if isinstance(parameters[0], int):
                jump = parameters[0] > 0
            else:
                jump = current_registers[parameters[0]] > 0

            if jump:
                if isinstance(parameters[1], int):
                    pc = parameters[1]
                else:
                    pc = current_registers[parameters[1]]

    return pc, send, block_iteration


with open("input.txt", "r") as f:
    program = [x.strip().split() for x in f]


registers_0 = defaultdict(lambda: 0)
registers_1 = defaultdict(lambda: 0)
registers_1["p"] = 1

queue_0 = []
queue_1 = []

pc_0 = 0
pc_1 = 0

count = 0

is_executing_0 = True
is_executing_1 = True

while is_executing_0 or is_executing_1:
    if (is_executing_0 or len(queue_0) > 0) and pc_0 < len(program):
        pc_add, _, block_iteration = execute(
            program, registers_0, pc_0, queue_0, queue_1
        )
        pc_0 += pc_add
        is_executing_0 = not block_iteration

    if (is_executing_1 or len(queue_1) > 0) and pc_1 < len(program):
        pc_add, send, block_iteration = execute(
            program, registers_1, pc_1, queue_1, queue_0
        )
        pc_1 += pc_add
        count += send
        is_executing_1 = not block_iteration

print(count)
