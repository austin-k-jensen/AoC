from aocd import get_data

YEAR, DAY = 2026, 2
puzzle = get_data(day=DAY, year=YEAR)

TEST_1 = "obbvb"
TEST_2 = "roygbv"
TEST_3 = "vbgyor"
TEST_4 = "vvvvvv"
TEST_5 = "rybryb"
TEST_6 = "vrvbvg"
TEST_7 = "groovyyoyo"
TEST_8 = "roygbvroygbvroygbv"


def parse(data: str):
    return data


def calc_dist(loc, inst):
    wpts = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
    if loc == inst:
        dist = 6
    else:
        dist = wpts[inst] - wpts[loc]
        if dist < 0:
            dist = 6 + dist

    return dist


def part_1(data: str):

    loc = "r"
    tot = 0

    for inst in data:
        dist = calc_dist(loc, inst)
        loc = inst
        tot += dist

    return tot


def part_2(data: str):

    loops = 0
    loc = "r"
    new_insts = ""

    while data and loops < 15:
        if loc in data:
            loc_cnt = data.count(loc)
            new_insts += loc * loc_cnt
            data = data.replace(loc, "")
        else:
            max_dist = 0
            new_loc = loc
            for inst in set(data):
                dist = calc_dist(loc, inst)
                if dist > max_dist:
                    max_dist = dist
                    new_loc = inst
            loc = new_loc

        loops += 1
    return part_1(new_insts)


# data = parse(TEST_8)
data = parse(puzzle)
print("Part 1: ", part_1(data))
print("Part 2: ", part_2(data))
