"""Sumas prefijas y arreglos de diferencia para secuencias y matrices."""

from collections.abc import Sequence


def build_prefix_sum(values: Sequence[int]) -> list[int]:
    """Construye prefijos con cero inicial. Tiempo y espacio: O(n)."""
    prefix = [0]
    for value in values:
        prefix.append(prefix[-1] + value)
    return prefix


def range_sum(prefix: Sequence[int], left: int, right: int) -> int:
    """Suma el rango inclusivo. Tiempo: O(1); espacio auxiliar: O(1)."""
    if left > right:
        raise ValueError("El inicio del rango debe ser menor o igual al final.")
    if left < 0 or right + 1 >= len(prefix):
        raise IndexError("El rango está fuera de los límites del prefijo.")
    return prefix[right + 1] - prefix[left]


def count_subarrays_with_sum(values: Sequence[int], target: int) -> int:
    """Cuenta subarreglos de suma objetivo. Tiempo esperado y espacio: O(n)."""
    frequencies = {0: 1}
    prefix = 0
    count = 0
    for value in values:
        prefix += value
        count += frequencies.get(prefix - target, 0)
        frequencies[prefix] = frequencies.get(prefix, 0) + 1
    return count


def apply_range_updates(
    length: int, updates: Sequence[tuple[int, int, int]]
) -> list[int]:
    """Aplica incrementos inclusivos desde cero. Tiempo: O(n + u); espacio: O(n)."""
    if length < 0:
        raise ValueError("La longitud no puede ser negativa.")
    difference = [0] * (length + 1)
    for left, right, delta in updates:
        if left > right:
            raise ValueError("El inicio del rango debe ser menor o igual al final.")
        if left < 0 or right >= length:
            raise IndexError("La actualización está fuera de los límites.")
        difference[left] += delta
        difference[right + 1] -= delta

    result: list[int] = []
    current = 0
    for change in difference[:-1]:
        current += change
        result.append(current)
    return result


def build_2d_prefix_sum(matrix: Sequence[Sequence[int]]) -> list[list[int]]:
    """Construye una matriz de prefijos 2D. Tiempo y espacio: O(filas * columnas)."""
    columns = len(matrix[0]) if matrix else 0
    if any(len(row) != columns for row in matrix):
        raise ValueError("La matriz debe ser rectangular.")

    prefix = [[0] * (columns + 1) for _ in range(len(matrix) + 1)]
    for row in range(len(matrix)):
        for column in range(columns):
            prefix[row + 1][column + 1] = (
                matrix[row][column]
                + prefix[row][column + 1]
                + prefix[row + 1][column]
                - prefix[row][column]
            )
    return prefix


def range_sum_2d(
    prefix: Sequence[Sequence[int]],
    top: int,
    left: int,
    bottom: int,
    right: int,
) -> int:
    """Suma un rectángulo inclusivo. Tiempo y espacio auxiliar: O(1)."""
    if top > bottom or left > right:
        raise ValueError("Los límites del rectángulo están invertidos.")
    rows = len(prefix) - 1
    columns = len(prefix[0]) - 1 if prefix else 0
    if any(len(row) != columns + 1 for row in prefix):
        raise ValueError("La matriz de prefijos debe ser rectangular.")
    if top < 0 or left < 0 or bottom >= rows or right >= columns:
        raise IndexError("El rectángulo está fuera de los límites.")
    return (
        prefix[bottom + 1][right + 1]
        - prefix[top][right + 1]
        - prefix[bottom + 1][left]
        + prefix[top][left]
    )


if __name__ == "__main__":
    assert build_prefix_sum([2, 4, 1, 3]) == [0, 2, 6, 7, 10]
    assert range_sum(build_prefix_sum([2, 4, 1, 3]), 1, 3) == 8
    assert count_subarrays_with_sum([1, 1, 1], 2) == 2
    assert apply_range_updates(5, [(1, 3, 5)]) == [0, 5, 5, 5, 0]
    matrix_prefix = build_2d_prefix_sum([[1, 2], [3, 4]])
    assert range_sum_2d(matrix_prefix, 0, 1, 1, 1) == 6
    print("Prefix Sum y arreglos de diferencia: OK")
