from itertools import cycle

weights = {"r": 6, "v": 5, "b": 4, "g": 3, "y": 2, "o": 1}


def part1(inx: list[str]) -> int:
    waypoints = cycle("roygbv")
    total_distance = 0
    next(waypoints)
    for i in inx:
        local_distance = 0
        while w := next(waypoints):
            local_distance += 1
            if i == w:
                break
        total_distance += local_distance

    return total_distance


def get_longest_distance(inx: list) -> list:
    new_inx: list[str] = []

    waypoints = cycle("roygbv")

    while w := next(waypoints):
        if len(inx) == 0:
            break
        d_max: tuple[str, int] = ("a", 0)
        for i in inx:
            if w == i:
                d_max = (i, 6)
                break
            d = abs(6 - (weights[w] - weights[i]))
            if d >= d_max[1]:
                d_max = (i, d)
        new_inx.append(d_max[0])
        inx.remove(d_max[0])

        for i in range(d_max[1] - 1):
            next(waypoints)

    return new_inx


def test_part1():
    test1 = list("roygbv")
    test2 = list("vbgyor")
    test3 = list("vvvvvv")

    result1 = part1(test1)
    assert result1 == 11, "Result is not 11 as expected"

    result2 = part1(test2)
    assert result2 == 30, "Result is not 30 as expected"

    result3 = part1(test3)
    assert result3 == 35, "Result is not 35 as expected"


def test_part2():
    test1 = list("vrvbvg")
    test2 = list("groovyyoyo")
    test3 = list("roygbvroygbvroygbv")

    dist1 = get_longest_distance(test1)
    assert dist1 == list("rvvvbg")

    dist2 = get_longest_distance(test2)

    dist3 = get_longest_distance(test3)

    result1 = part1(dist1)
    assert result1 == 33, "Result is not 33 as expected"

    result2 = part1(dist2)
    assert result2 == 55, "Result is not 55 as expected"

    result3 = part1(dist3)
    assert result3 == 103, "Result is not 103 as expected"


def main():
    test_part1()
    test_part2()

    with open("input.txt", "r") as ins:
        instructions = ins.read()

    inx = list(instructions)
    result1 = part1(inx)

    inx2 = get_longest_distance(inx)
    result2 = part1(inx2)

    print(f"Result 1: {result1}\nResult 2: {result2}")

    return 0


if __name__ == "__main__":
    main()
