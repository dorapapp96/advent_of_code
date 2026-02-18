import numpy as np

# Todo: add doc, add first part
def read_file(file_path):
    with open(file_path) as f:
        ids = f.read()

    ids_list = ids.split(',')
    ids_list = [[int(i.split('-')[0]), int(i.split('-')[1])] for i in ids_list]
    return ids_list

def get_repeated_ids(ids_list):
    selected_numbers = []
    for id in ids_list:
        for i in range(id[0], id[1] + 1, 1):
            length = len(str(i))
            if length % 2 == 0:
                half_len = int(length / 2)
                if str(i)[:half_len] == str(i)[half_len:]:
                    selected_numbers.append(i)
    return selected_numbers


def get_specific_ids(ids_list):
    max_len = np.max(np.array([len(str(i[1])) for i in ids_list]))
    selected_numbers = []
    for id in ids_list:
        for i in range(id[0], id[1] + 1, 1):
            if all(c == str(i)[0] for c in str(i)) and len(str(i)) > 1:
                selected_numbers.append(i)
            for j in range(2, int(max_len / 2) + 1):
                if len(str(i)) % j == 0:
                    num = int(len(str(i)) / j)
                    numbers = [str(i)[:j]]
                    for k in range(1, num):
                        numbers.append(str(i)[k * j: (k * j) + j])
                    numbers_set = set(numbers)
                    if len(numbers_set) == 1 and len(numbers) > 1:
                        selected_numbers.append(i)
    return selected_numbers

def main():
    ids_list = read_file("input/day2_input.txt")
    selected_numbers = get_repeated_ids(ids_list)
    print(f"The sum of the first part is: {np.sum(np.array(selected_numbers))}")
    start_time = np.datetime64('now')
    selected_numbers = get_specific_ids(ids_list)
    end_time = np.datetime64('now')
    print(f"The sum of the second part is: {np.sum(np.array(selected_numbers))}")
    running_time = (end_time - start_time).astype('timedelta64[s]')
    print(f"Running time: {running_time}s")
    if running_time > 1:
        print("Too slow!")
    else:
        print("OK!")


if __name__ == "__main__":
    main()