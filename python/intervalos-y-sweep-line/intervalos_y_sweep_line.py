"""Algoritmos clásicos para rangos cerrados e intervalos."""

from collections.abc import Sequence

Interval = Sequence[int]


def _validate_interval(interval: Interval) -> tuple[int, int]:
    """Valida y normaliza un intervalo. Tiempo y espacio O(1)."""
    if len(interval) != 2:
        raise ValueError("Cada intervalo debe contener exactamente dos extremos.")
    start, end = interval
    if start > end:
        raise ValueError("El inicio del intervalo no puede superar su final.")
    return start, end


def merge_intervals(intervals: Sequence[Interval]) -> list[list[int]]:
    """Fusiona rangos cerrados solapados o contiguos. O(n log n) tiempo, O(n) espacio."""
    ordered = sorted(_validate_interval(interval) for interval in intervals)
    merged: list[list[int]] = []
    for start, end in ordered:
        if merged and start <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], end)
        else:
            merged.append([start, end])
    return merged


def insert_interval(
    intervals: Sequence[Interval], new_interval: Interval
) -> list[list[int]]:
    """Inserta en rangos ordenados, disjuntos y cerrados. Tiempo y espacio O(n)."""
    normalized = [_validate_interval(interval) for interval in intervals]
    for index in range(1, len(normalized)):
        if normalized[index - 1][0] > normalized[index][0]:
            raise ValueError("Los intervalos deben estar ordenados por inicio.")
        if normalized[index][0] <= normalized[index - 1][1]:
            raise ValueError("Los intervalos existentes no deben solaparse.")

    start, end = _validate_interval(new_interval)
    result: list[list[int]] = []
    index = 0
    while index < len(normalized) and normalized[index][1] < start:
        result.append(list(normalized[index]))
        index += 1
    while index < len(normalized) and normalized[index][0] <= end:
        start = min(start, normalized[index][0])
        end = max(end, normalized[index][1])
        index += 1
    result.append([start, end])
    result.extend([list(interval) for interval in normalized[index:]])
    return result


def min_intervals_to_remove(intervals: Sequence[Interval]) -> int:
    """Minimiza solapamientos; tocar extremos es compatible. O(n log n), O(n)."""
    ordered = sorted(_validate_interval(interval) for interval in intervals)
    if not ordered:
        return 0
    removals = 0
    previous_end = ordered[0][1]
    for start, end in ordered[1:]:
        if start < previous_end:
            removals += 1
            previous_end = min(previous_end, end)
        else:
            previous_end = end
    return removals


def interval_intersections(
    first: Sequence[Interval], second: Sequence[Interval]
) -> list[list[int]]:
    """Cruza listas cerradas ordenadas y disjuntas. O(a + b) tiempo, O(1) auxiliar."""
    left = [_validate_interval(interval) for interval in first]
    right = [_validate_interval(interval) for interval in second]
    for intervals in (left, right):
        for index in range(1, len(intervals)):
            if intervals[index - 1][0] > intervals[index][0]:
                raise ValueError("Cada lista debe estar ordenada por inicio.")
            if intervals[index][0] <= intervals[index - 1][1]:
                raise ValueError("Cada lista debe contener intervalos disjuntos.")

    intersections: list[list[int]] = []
    i = j = 0
    while i < len(left) and j < len(right):
        start = max(left[i][0], right[j][0])
        end = min(left[i][1], right[j][1])
        if start <= end:
            intersections.append([start, end])
        if left[i][1] <= right[j][1]:
            i += 1
        else:
            j += 1
    return intersections


def max_concurrent_intervals(intervals: Sequence[Interval]) -> int:
    """Máximo solapamiento de intervalos cerrados. O(n log n) tiempo, O(n) espacio."""
    events: list[tuple[int, int]] = []
    for interval in intervals:
        start, end = _validate_interval(interval)
        events.append((start, 1))
        events.append((end, -1))
    active = maximum = 0
    for _, delta in sorted(events, key=lambda event: (event[0], -event[1])):
        active += delta
        maximum = max(maximum, active)
    return maximum


if __name__ == "__main__":
    assert merge_intervals([[1, 3], [2, 6], [8, 10], [10, 12]]) == [
        [1, 6], [8, 12]
    ]
    assert insert_interval([[1, 2], [6, 9]], [2, 7]) == [[1, 9]]
    assert min_intervals_to_remove([[1, 2], [2, 3], [1, 3]]) == 1
    assert interval_intersections([[0, 2], [5, 10]], [[1, 5], [8, 12]]) == [
        [1, 2], [5, 5], [8, 10]
    ]
    assert max_concurrent_intervals([[1, 3], [3, 5], [2, 4]]) == 3
    print("Intervalos y Sweep Line: OK")
