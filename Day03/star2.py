"rot < size"
def check_square(coord_set, coord, size, rot):
    if rot >= size:
        raise Exception("rot >= size")

    change = size - rot

    top_right = (coord[0] + rot, coord[1] + change)
    bot_right = (top_right[0] + change, top_right[1] - rot)
    bot_left = (bot_right[0] - rot, bot_right[1] - change)
    origin = (bot_left[0] - change, bot_left[1] + rot)

    # print(coord)
    # print(top_right)
    # print(bot_right)
    # print(bot_left)
    # print(origin)

    assert coord == origin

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
        for size in range(1, square_size - curr_coord[0]):
            for rot in range(size):
                if check_square(coords_set, curr_coord, size, rot):
                    square_count += 1

    print(square_count)
    return square_count

assert solve("tests/star2/test1.txt") == 1
assert solve("tests/star2/test2.txt") == 1
assert solve("tests/star2/test3.txt") == 1
assert solve("tests/star2/testsize4rot3.txt") == 1
assert solve("tests/star2/test4.txt") == 1
assert solve("tests/star2/test5.txt") == 6
assert solve("tests/star2/test6.txt") == 6
assert solve("tests/star2/test7.txt") == 5
assert solve("tests/star2/test8.txt") == 196
solve("data.txt")





