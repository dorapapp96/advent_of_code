import numpy as np


def read_file(file_path):
    lines = []
    with open(file_path) as f:
        for line in f:
            lines.append(line)
    return lines
def find_biggest(line):
    array = np.array([int(c) for c in line if c.isdigit()])
    max_first_value = np.argmax(array[:-1])
    second_max_value = np.argmax(array[max_first_value+1:]) + max_first_value + 1
    return array[max_first_value] * 10 + array[second_max_value]

def find_joltage(code_list):
    return np.sum(list(map(find_biggest, code_list)))

def main():
    code_list = read_file("input/day3_input.txt")
    print("The solution is:", find_joltage(code_list))

if __name__ == "__main__":
    main()