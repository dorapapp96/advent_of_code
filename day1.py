import numpy as np

# TODO: add doc
def read_file(file_path):
    instructions = []
    with open(file_path) as f:
        for x in f:
            instructions.append(x)
    return instructions

def get_states(instructions):
    state = 50
    states = []
    for i in instructions:
        i = str(i)
        direction = i[0]
        step = int(i[1:])
        if direction == 'L':
            step = -step

        state = state + step
        states.append(str(state))
    return states

def count_specific_states(states):
    count = 0
    for ind, s in enumerate(states):
        if int(s) % 100 == 0 or int(s) == 0:
            count = count + 1
    return count

def count_specific_states_2(instructions):
    state = 50
    count = 0

    for inst in instructions:
        direction = inst[0]
        steps = int(inst[1:])

        if direction == 'L':
            delta = -1
        else:
            delta = 1

        for _ in range(steps):
            state = (state + delta) % 100
            if state == 0:
                count += 1
    return count

def main():
    instructions = read_file("input/day1_input.txt")
    states = get_states(instructions)
    print(f"The code is: {count_specific_states(states)}")
    print(f"The second code is: {count_specific_states_2(instructions)}")

if __name__ == "__main__":
    main()