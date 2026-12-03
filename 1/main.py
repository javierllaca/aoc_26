from collections import defaultdict
from heapq import heappush, heappop
from functools import reduce
import operator


def get_input_ids(path: str) -> list[int]:
    ids = []
    with open(path, "r") as f:
        for line in f:
            s = line.strip()
            if not s:
                continue
            ids.append(int(s))
    return ids


def get_frequency(ids: list[int]) -> list[tuple[int, int]]:
    freqs = defaultdict(lambda: 0)
    for id in ids:
        freqs[id] += 1
    return freqs.items()


def get_top_k(
        freqs: list[tuple[int, int]],
        k: int,
        reverse: bool = False) -> list[tuple[int, int]]:
    heap = []
    for id, freq in freqs:
        if reverse:
            freq *= -1
        if len(heap) < k:
            heappush(heap, (freq, id))
        elif freq > heap[0][0]:
            heappop(heap)
            heappush(heap, (freq, id))
    return [(id, freq * (-1 if reverse else 1)) for freq, id in heap]


def get_freq_id_product(freqs: list[tuple[int, int]]) -> int:
    return reduce(operator.mul, [id for id, _ in freqs])


def analyze_ids(ids: list[int], reverse: bool = False) -> int:
    freqs = get_frequency(ids)
    top_k = get_top_k(freqs, 3, reverse=reverse)
    return get_freq_id_product(top_k)


test_cases = [
    (
        [
            57,
            57,
            55,
            57,
            76,
            78,
            57,
            45,
            43,
            78,
            43,
            76,
            43,
            78,
            57,
            45,
            57,
            76,
            43,
            43,
            76,
        ],
        186276,
        193050,
    )
]

# part 1
for i, (ids, expected_product, _) in enumerate(test_cases):
    product = analyze_ids(ids)
    assert product == expected_product, f"[{i}] {product} != {expected_product}"

print("part 1")
ids = get_input_ids("input.txt")
print(analyze_ids(ids))

# part 2
print("-" * 10)
print("part 2")

for i, (ids, _, expected_product) in enumerate(test_cases):
    product = analyze_ids(ids, reverse=True)
    assert product == expected_product, f"[{i}] {product} != {expected_product}"

print(analyze_ids(ids, reverse=True))
