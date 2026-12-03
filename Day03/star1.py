def check_square(coord_set, coord, size):
    bot_right = (coord[0] + size, coord[1] + size)
    top_right = (coord[0], coord[1] + size)
    bot_left = (coord[0] + size, coord[1])

    return bot_right in coord_set and top_right in coord_set and bot_left in coord_set

def solve(file):
    data = []
    coords_set = set()
    coords_list = []

    with open(file) as f:
        data = [line.strip() for line in f]

    square_size = len(data[0])

    for x in range(square_size):
        for y in range(square_size):
            if data[x][y] == "#":
                coords_list.append((x,y))
                coords_set.add((x,y))

    square_count = 0
    while coords_list:
        curr_coord = coords_list.pop()
        for i in range(1, square_size - curr_coord[0]):
            if check_square(coords_set, curr_coord, i):
                square_count += 1

    print(square_count)
    return square_count

assert solve("tests/star1/test1.txt") == 1
assert solve("tests/star1/test2.txt") == 1
assert solve("tests/star1/test3.txt") == 1
assert solve("tests/star1/test4.txt") == 1
assert solve("tests/star1/test5.txt") == 2
assert solve("tests/star1/test6.txt") == 2
assert solve("tests/star1/test7.txt") == 2
assert solve("tests/star1/test8.txt") == 2
assert solve("tests/star1/test9.txt") == 5
assert solve("tests/star1/test10.txt") == 30
solve("data.txt")





