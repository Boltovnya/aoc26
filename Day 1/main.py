from functools import reduce
from math import prod


def part1(v: str, reverse: bool = False):
    l = v.split("\n")
    d = {k: 0 for k in l}
    for n in l:
        d[n] += 1
    s = sorted(d.items(), key=lambda i: i[1], reverse=reverse)
    r = [int(k[0]) for k in s][:3]
    return prod(r)


def test():
    with open("./test.txt", "r") as v:
        t = v.read()

    result = part1(t, reverse=True)
    assert result == 186276, "Result does not match expected output"

    result = part1(t)
    assert result == 193050, "Result does not match expected output"


def main():
    test()

    with open("./input.txt", "r") as d1p1:
        x = d1p1.read()

    p1 = part1(x, reverse=True)
    print(p1)

    p2 = part1(x)
    print(p2)
    return 0


if __name__ == "__main__":
    main()
