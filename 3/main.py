def parse_map(s: str) -> list[list[bool]]:
    m = []
    for line in s.strip().split("\n"):
        m.append([c == "#" for c in line])
    return m


def load_map(path: str) -> list[list[bool]]:
    with open(path, "r") as f:
        return parse_map(f.read())


def count_squares(
        m: list[list[bool]],
        allow_rotations: bool = False,
    ) -> int:
    num_squares = 0
    # assume map is m square grid
    n = len(m)
    for shift in range(1, n):
        # distribute shift along dimensions (no rotations -> single variant)
        for shift_a in range(1 if allow_rotations else shift, shift + 1):
            shift_b = shift - shift_a
            for i in range(n - shift):
                for j in range(shift_a, n - shift_b):
                    if (m[i][j] and
                        m[i + shift_a][j + shift_b] and
                        m[i + shift_b][j - shift_a] and
                        m[i + shift][j - shift_a + shift_b]):
                        num_squares += 1
    return num_squares


# part 1
print("part 1")

test_cases = [
    (
        """
#...#
.....
.....
.....
#...#""",
        1,
    ),
    (
        """
.#..#
.....
.....
.#..#
.....""",
        1,
    ),
    (
        """
.....
.....
.##..
.##..
.....""",
        1,
    ),
    (
        """
#.###
.##.#
##.##
.#.#.
.##.#""",
        1,
    ),
    (
        """
#..#
.##.
.##.
#..#""",
        2,
    ),
    (
        """
#...#
.....
..#.#
.....
#.#.#""",
        2,
    ),
    (
        """
#...#..
.......
..#...#
.......
#...#..
.......
..#...#""",
        2,
    ),
    (
        """
.##..
.##.#
.....
#.##.
..##.""",
        2,
    ),
    (
        """
#.#.#
.....
#.#.#
.....
#.#.#""",
        5,
    ),
    (
        """
#####
#####
#####
#####
#####""",
        30,
    ),
]

for i, (s, expected_squares) in enumerate(test_cases):
    m = parse_map(s)
    actual_squares = count_squares(m, allow_rotations=False)
    assert expected_squares == actual_squares, (
            f"[{i}] {expected_squares} != {actual_squares}")

print(count_squares(load_map("input.txt")))

# part 2
print("part 2")

test_cases = [
    (
        """
#...#
.....
.....
.....
#...#""",
        1,
    ),
    (
        """
.#...
....#
.....
#....
...#.""",
        1,
    ),
    (
        """
..#..
.....
#...#
.....
..#..""",
        1,
    ),
    (
        """
....#..
.......
#......
.......
......#
.......
..#....""",
        1,
    ),
    (
        """
#..#..#
.......
.......
#..#..#
.......
.......
#..#..#""",
        6,
    ),
    (
        """
..#....
....#..
.#....#
...#...
#....#.
..#....
....#..""",
        6,
    ),
    (
        """
#.###
.##.#
##.##
.#.#.
.##.#""",
        5,
    ),
    (
        """
#######
#######
#######
#######
#######
#######
#######""",
        196,
    ),
]

for i, (s, expected_squares) in enumerate(test_cases):
    m = parse_map(s)
    actual_squares = count_squares(m, allow_rotations=True)
    assert expected_squares == actual_squares, (
            f"[{i}] {expected_squares} != {actual_squares}")

print(count_squares(load_map("input.txt"), allow_rotations=True))
