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

def find_biggest2(line):
    array = np.array([int(c) for c in line if c.isdigit()])
    length = len(array)
    is_bigger = np.diff(array) > 0
    where_is_smaller = np.where(is_bigger == False)
    num_of_items_to_remove = length - 12
    if len(where_is_smaller[0]) >=num_of_items_to_remove:
        ids_to_remove = where_is_smaller[num_of_items_to_remove:-1]

    #is_bigger_back = np.flip(is_bigger)
    #indexes = np.where(is_bigger==False)
    return is_bigger

def find_joltage_2(code_list):
    return list(map(find_biggest2, code_list))


def main():
    code_list = read_file("input/day3_input.txt")
    print("The solution is:", find_joltage(code_list))

    print("The solution is:", find_joltage_2(code_list))

if __name__ == "__main__":
    main()