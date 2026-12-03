import copy
quest_no = "03"


def part_1(input):
    volume = 0
    while "".join(["".join(l) for l in input]).count("#") > 0:
        volume += "".join(["".join(l) for l in input]).count("#")
        new_input = copy.deepcopy(input)
        for y, row in enumerate(input[1:-1]):
            for x, i in enumerate(row[1:-1]):
                adj = [input[y][x+1], input[y+2][x+1], input[y+1][x], input[y+1][x+2]]
                if i == "#" and "." in adj:
                    new_input[y+1][x+1] = "."
        input = copy.deepcopy(new_input)
    return volume

def part_2(input):
    return part_1(input)

def part_3(input):
    # pad input
    input = [["."] * len(input[0])] + input + [["."] * len(input[0])]
    input = [["."] + l + ["."] for l in input]

    # same as part 1 but include diagonals in adjacent
    volume = 0
    while "".join(["".join(l) for l in input]).count("#") > 0:
        volume += "".join(["".join(l) for l in input]).count("#")
        new_input = copy.deepcopy(input)
        for y, row in enumerate(input[1:-1]):
            for x, i in enumerate(row[1:-1]):
                adj = [input[y][x+1], 
                       input[y][x],
                       input[y+1][x],
                       input[y+2][x],
                       input[y+2][x+1],
                       input[y+2][x+2], 
                       input[y+1][x+2],
                       input[y][x+2],]
                if i == "#" and "." in adj:
                    new_input[y+1][x+1] = "."
        input = copy.deepcopy(new_input)
    return volume


prefix = f'inputs/everybody_codes_e2024_q{quest_no}_p'

with open(f'{prefix}1.txt') as f:
    input = [list(l) for l in f.read().splitlines()]
    print(part_1(input))

with open(f'{prefix}2.txt') as f:
    input = [list(l) for l in f.read().splitlines()]
    print(part_2(input))

with open(f'{prefix}3.txt') as f:
    input = [list(l) for l in f.read().splitlines()]
    print(part_3(input))
