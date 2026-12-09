"""byte counts -> huffman tree -> code lengths"""

import heapq
from collections import Counter
from itertools import count

# leaf = byte value, otherwise (left, right)
Node = int | tuple["Node", "Node"]


def code_lengths(data: bytes) -> dict[int, int]:
    """get the code length for every byte in data"""
    frequencies = Counter(data)
    if not frequencies:
        return {}

    # tie-breaker so heapq never compares nodes
    order = count()
    heap: list[tuple[int, int, Node]] = [(weight, next(order), symbol) for symbol, weight in frequencies.items()]
    heapq.heapify(heap)

    while len(heap) > 1:
        left_weight, _, left = heapq.heappop(heap)
        right_weight, _, right = heapq.heappop(heap)
        heapq.heappush(heap, (left_weight + right_weight, next(order), (left, right)))

    root = heap[0][2]

    # only one unique byte, still needs 1 bit
    if isinstance(root, int):
        return {root: 1}

    lengths = {}
    stack: list[tuple[Node, int]] = [(root, 0)]
    while stack:
        node, depth = stack.pop()
        if isinstance(node, int):
            lengths[node] = depth
        else:
            left, right = node
            stack.append((left, depth + 1))
            stack.append((right, depth + 1))
    return lengths