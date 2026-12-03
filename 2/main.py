from collections import defaultdict

WAYPOINT_SEQUENCE = "roygbv"
WAYPOINT_INDEX = {WAYPOINT_SEQUENCE[i]: i for i in range(len(WAYPOINT_SEQUENCE))}


def get_distance(a: chr, b: chr) -> int:
    prev_index = WAYPOINT_INDEX[a]
    next_index = WAYPOINT_INDEX[b]
    if next_index == prev_index:
        return len(WAYPOINT_SEQUENCE)
    return (next_index - prev_index) % len(WAYPOINT_SEQUENCE)


WAYPOINT_SORTED_DISTANCES = {
    a: sorted([
        (get_distance(a, b), b)
        for b in WAYPOINT_SEQUENCE
    ], reverse=True)
    for a in WAYPOINT_SEQUENCE
}


def read_program(path: str) -> str:
    with open(path, "r") as f:
        return f.read().strip()


def execute_program(program: str) -> int:
    distance = 0
    prev_index = 0
    prev_c = WAYPOINT_SEQUENCE[0]
    for c in program:
        distance += get_distance(prev_c, c)
        prev_c = c
    return distance


def get_program_histogram(program: str) -> dict[str, int]:
    h = defaultdict(lambda: 0)
    for c in program:
        h[c] += 1
    return h


def rearrange_program(program: str) -> str:
    new_program = ""
    histogram = get_program_histogram(program)
    prev_c = WAYPOINT_SEQUENCE[0]
    for _ in histogram:
        for (distance, next_c) in WAYPOINT_SORTED_DISTANCES[prev_c]:
            if next_c in histogram and histogram[next_c] > 0:
                new_program += next_c * histogram[next_c]
                histogram[next_c] = 0
                break
        prev_c = next_c
    return new_program


# part 1
print("part 1")

test_cases = [
    ("roygbv", 11),
    ("vbgyor", 30),
    ("vvvvvv", 35),
]

for i, (program, expected_distance) in enumerate(test_cases):
    result = execute_program(program)
    assert result == expected_distance, f"[{i}] {program} {result} != {expected_distance}"

program = read_program("input.txt")
distance = execute_program(program)
print(distance)


# part 2
print("part 2")

test_cases = [
    ("vrvbvg", 33),
    ("groovyyoyo", 55),
    ("roygbvroygbvroygbv", 103),
]

for i, (program, expected_distance) in enumerate(test_cases):
    new_program = rearrange_program(program)
    distance = execute_program(new_program)
    assert distance == expected_distance, f"[{i}] {program} {result} != {expected_distance}"

program = read_program("input.txt")
new_program = rearrange_program(program)
print(new_program)
distance = execute_program(new_program)
print(execute_program(new_program))
