"""Pilas y colas monótonas para consultas de vecinos y ventanas."""

from collections import deque
from collections.abc import Sequence


def next_greater_values(values: Sequence[int]) -> list[int | None]:
    """Siguiente valor estrictamente mayor. Tiempo O(n); espacio O(n)."""
    result: list[int | None] = [None] * len(values)
    pending: list[int] = []
    for index, value in enumerate(values):
        while pending and values[pending[-1]] < value:
            result[pending.pop()] = value
        pending.append(index)
    return result


def daily_temperatures(temperatures: Sequence[int]) -> list[int]:
    """Días hasta una temperatura mayor. Tiempo O(n); espacio O(n)."""
    result = [0] * len(temperatures)
    pending: list[int] = []
    for index, temperature in enumerate(temperatures):
        while pending and temperatures[pending[-1]] < temperature:
            previous = pending.pop()
            result[previous] = index - previous
        pending.append(index)
    return result


def sliding_window_max(values: Sequence[int], k: int) -> list[int]:
    """Máximos de ventanas de tamaño k. Tiempo O(n); espacio auxiliar O(k)."""
    if k <= 0 or k > len(values):
        raise ValueError("k debe estar entre 1 y la longitud de la entrada.")
    candidates: deque[int] = deque()
    result: list[int] = []
    for index, value in enumerate(values):
        while candidates and candidates[0] <= index - k:
            candidates.popleft()
        while candidates and values[candidates[-1]] <= value:
            candidates.pop()
        candidates.append(index)
        if index >= k - 1:
            result.append(values[candidates[0]])
    return result


if __name__ == "__main__":
    assert next_greater_values([2, 1, 3, 3]) == [3, 3, None, None]
    assert daily_temperatures([73, 74, 75, 71, 69, 72, 76, 73]) == [
        1, 1, 4, 2, 1, 1, 0, 0
    ]
    assert sliding_window_max([1, 3, -1, -3, 5, 3, 6, 7], 3) == [
        3, 3, 5, 5, 6, 7
    ]
    print("Pila y cola monótonas: OK")
