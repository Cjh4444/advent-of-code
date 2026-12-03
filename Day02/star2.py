from itertools import pairwise

source_str = "roygbv"
letter_dict = {letter : idx for idx, letter in enumerate(source_str)}

def dist (letter1 : str, letter2 : str) -> int:
    raw = letter_dict[letter2] - letter_dict[letter1]
    val = raw if raw > 0 else 6 + raw
    return val

def optimize(s : str) -> int:
    num_steps = len(s)

    for letter in source_str:
        if letter in s:
            num_steps -= 1

    optimized = "r" + "".join((x if x in s else "") for x in source_str[:0:-1])
    return calc_dist(optimized) + num_steps * 6


def calc_dist(s : str) -> int:
    return dist("r", s[0]) + sum([dist(x, y) for x, y in pairwise(s)])


with open("data.txt") as f:
    for line in f:
        print(optimize(line.strip()))
