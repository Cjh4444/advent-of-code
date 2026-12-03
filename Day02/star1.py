from itertools import pairwise

source_str = "roygbv"
letter_dict = {letter : idx for idx, letter in enumerate(source_str)}

def dist (letter1 : str, letter2 : str) -> int:
    raw = letter_dict[letter2] - letter_dict[letter1]
    val = raw if raw > 0 else 6 + raw
    return val

def process(s : str) -> int:
    return dist("r", s[0]) + sum([dist(x, y) for x, y in pairwise(s)])

with open("data.txt") as f:
    for line in f:
        print(process(line.strip()))
