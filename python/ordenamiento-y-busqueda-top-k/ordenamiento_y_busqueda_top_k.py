"""Quickselect aleatorizado y selección Top-K con heap."""

import heapq
from collections.abc import Sequence
from random import randrange


def _select(values: Sequence[int], target: int) -> int:
    """Selecciona un índice válido; O(n) esperado, peor O(n²), espacio O(n)."""
    data = list(values)
    start, end = 0, len(data)
    while True:
        pivot = data[randrange(start, end)]
        low, current, high = start, start, end
        while current < high:
            if data[current] < pivot:
                data[low], data[current] = data[current], data[low]
                low += 1
                current += 1
            elif data[current] > pivot:
                high -= 1
                data[current], data[high] = data[high], data[current]
            else:
                current += 1
        if target < low:
            end = low
        elif target >= high:
            start = high
        else:
            return pivot


def kth_smallest(values: Sequence[int], k: int) -> int:
    """Devuelve el k-ésimo menor; O(n) esperado, peor O(n²), espacio O(n)."""
    if not 1 <= k <= len(values):
        raise ValueError("k debe estar entre 1 y la longitud de la entrada.")
    return _select(values, k - 1)


def kth_largest(values: Sequence[int], k: int) -> int:
    """Devuelve el k-ésimo mayor; O(n) esperado, peor O(n²), espacio O(n)."""
    if not 1 <= k <= len(values):
        raise ValueError("k debe estar entre 1 y la longitud de la entrada.")
    return _select(values, len(values) - k)


def top_k_largest(values: Sequence[int], k: int) -> list[int]:
    """Devuelve k mayores descendentes; tiempo O(n log(k + 1)), espacio O(k)."""
    if not 0 <= k <= len(values):
        raise ValueError("k debe estar entre 0 y la longitud de la entrada.")
    if k == 0:
        return []
    heap: list[int] = []
    for value in values:
        if len(heap) < k:
            heapq.heappush(heap, value)
        elif value > heap[0]:
            heapq.heapreplace(heap, value)
    return sorted(heap, reverse=True)


if __name__ == "__main__":
    data = [7, 2, 5, 2, 9]
    assert kth_smallest(data, 3) == 5
    assert kth_largest(data, 2) == 7
    assert top_k_largest(data, 3) == [9, 7, 5]
    assert top_k_largest([], 0) == []
    assert data == [7, 2, 5, 2, 9]
    print("Quickselect y Top-K: OK")
