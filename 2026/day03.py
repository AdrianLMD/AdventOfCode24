data = open("day03_input.txt").read().strip().split("\n")
#data = open("day03_input_test.txt").read().strip().split("\n")

def check_square(i: int, j: int) -> int:
    count = 0
    for k in range(len(data) - i):
        if j + k < len(data[0]) and data[i+k][j] == "#" and data[i+k][j+k] == "#" and data[i][j+k] == "#" and i + k != i:
            count += 1

    return count


def find_any_square(i: int, j: int) -> int:
    count = 0
    for y in range(i, len(data)):
        for x in range(j + 1, len(data[y])):
            if data[y][x] == "#":
                vec = ((x - j)), ((y - i) * (-1))
                if 0 <= y + vec[0] < len(data) and 0 <= x + vec[1] < len(data[y]) and 0 <= i + vec[0] < len(data) and 0 <= j + vec[1] < len(data[i]):
                    if data[i + vec[0]][j + vec[1]] == "#" and data[y + vec[0]][x + vec[1]] == "#":
                        count += 1
                        #print(f"Square @ ({i}, {j}), ({y}, {x}), ({i + vec[0]}, {j + vec[1]}), ({y + vec[0]}, {x + vec[1]})")
    return count

def traverse_forest(slanted : bool) -> int:
    counter = 0
    for i in range(len(data)):
        for j in range(len(data[i])):
            if data[i][j] == "#":
                #print(f"found tree at: {i}, {j}")
                if slanted:
                    counter += find_any_square(i, j)
                else:
                    counter += check_square(i, j)
    return counter

print(f"Day03 Part1: {traverse_forest(False)}")
print(f"Day03 Part2: {traverse_forest(True)}")