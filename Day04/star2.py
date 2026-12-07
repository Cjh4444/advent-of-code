import itertools

letters = "roygbv"

def compare(source : str, gen : str) -> bool:

    for x, y in zip(list(source), list(gen)):
        if x == "?":
            continue
        if x != "?" and x != y:
            return False
    return True

def generate(sub : str, source_len : int) -> str:
    div, mod = divmod(source_len, len(sub))
    return sub * div + sub[:mod]

def solve(data : str) -> int:
    print(f"solving {data=}")
    possible_strings = set("roygbv")
    for i in range(1, len(data)):
        print(i)
        # print(f"{possible_strings=}")

        temp_strings = set()
        if len(possible_strings) == 1:
            curr_string = possible_strings.pop()

            gen_string = generate(curr_string, len(data))
            if compare(data, gen_string):
                print(curr_string)
                return len(curr_string)

            for letter in letters:
                new_string = curr_string + letter
                gen_string = generate(new_string, i+1)
                if compare(data[:i+1], gen_string):
                    temp_strings.add(new_string)
            if temp_strings:
                possible_strings = temp_strings.copy()
                continue
            # print(curr_string)
            return len(curr_string)

        while possible_strings:
            curr_string = possible_strings.pop()
            full_gen_string = generate(curr_string, len(data))
            if compare(data, full_gen_string):
                # print(curr_string)
                return len(curr_string)
            for letter in letters:
                new_string = curr_string + letter
                gen_string = generate(new_string, i+1)
                # print(f"{gen_string=}")
                if compare(data[:i+1], gen_string):
                    # print(f"potential answer {new_string}")
                    temp_strings.add(new_string)
        possible_strings = temp_strings

    if possible_strings:
        ans = possible_strings.pop()
        # print(ans)
        return len(ans)
    raise Exception("no possible string?")

assert compare("roygbv", "roygbv")
assert compare("r?yg?v", "roygbv")
assert generate("roy", 7) == "royroyr"
assert generate("r", 7) == "rrrrrrr"
with open("test.txt") as f:
    print(len("rro???g?g?????r???????g???yy?v?o???vb?g???y??v?or????r?o????????r??v?r"))
    print(solve("".join([line.strip() for line in f])))
