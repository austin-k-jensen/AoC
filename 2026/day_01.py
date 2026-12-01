from aocd import get_data
from collections import defaultdict
import math

YEAR, DAY = 2026, 1
puzzle = get_data(day=DAY, year=YEAR)

TEST_1 = """
57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76
"""


def parse(data):
    ids = [int(x) for x in data.strip().split()]
    return ids


def day_1(ids):
    counts = defaultdict(int)

    for id in ids:
        counts[id]+=1

    sort_counts = sorted(counts, key=counts.get)
    most_freq = sort_counts[-3:]
    least_freq = sort_counts[:3]

    p1 = math.prod(most_freq)
    p2 = math.prod(least_freq)

    return p1, p2



ids = parse(puzzle)
p1,p2=day_1(ids)
print("part 1: ", p1)
print("part 2: ", p2)