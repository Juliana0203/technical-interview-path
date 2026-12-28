"""Merge Sort, Quick Sort aleatorizado y Counting Sort para enteros."""

from collections.abc import Sequence
from random import randrange


def merge_sort(values: Sequence[int]) -> list[int]:
    """Ordena sin mutar; tiempo O(n log n), espacio auxiliar O(n)."""
    result = list(values)
    n = len(result)
    auxiliary = result.copy()
    width = 1
    while width < n:
        for start in range(0, n, 2 * width):
            middle = min(start + width, n)
            end = min(start + 2 * width, n)
            left, right = start, middle
            for dest in range(start, end):
                if left < middle and (right >= end or result[left] <= result[right]):
                    auxiliary[dest] = result[left]
                    left += 1
                else:
                    auxiliary[dest] = result[right]
                    right += 1
        result, auxiliary = auxiliary, result
        width *= 2
    return result


def quick_sort(values: Sequence[int]) -> list[int]:
    """Ordena sin mutar; tiempo esperado O(n log n), peor O(n²), pila O(log n)."""
    result = list(values)
    stack = [(0, len(result))]
    while stack:
        start, end = stack.pop()
        while end - start > 1:
            pivot = result[randrange(start, end)]
            low, current, high = start, start, end
            while current < high:
                if result[current] < pivot:
                    result[low], result[current] = result[current], result[low]
                    low += 1
                    current += 1
                elif result[current] > pivot:
                    high -= 1
                    result[current], result[high] = result[high], result[current]
                else:
                    current += 1
            if low - start < end - high:
                if end - high > 1:
                    stack.append((high, end))
                end = low
            else:
                if low - start > 1:
                    stack.append((start, low))
                start = high
    return result


def counting_sort(values: Sequence[int]) -> list[int]:
    """Ordena enteros sin mutar; tiempo O(n + R), espacio auxiliar O(R)."""
    if not values:
        return []
    minimum = min(values)
    maximum = max(values)
    counts = [0] * (maximum - minimum + 1)
    for value in values:
        counts[value - minimum] += 1
    result: list[int] = []
    for offset, count in enumerate(counts):
        for _ in range(count):
            result.append(minimum + offset)
    return result


if __name__ == "__main__":
    for sort in (merge_sort, quick_sort, counting_sort):
        original = [4, -1, 2, 2, 0]
        assert sort(original) == [-1, 0, 2, 2, 4]
        assert original == [4, -1, 2, 2, 0]
        assert sort([]) == []
        assert sort([3]) == [3]
    print("Ordenamiento clásico: OK")
