"""LeetCode 1122 - Relative Sort Array (Easy).

Conteo de enteros en [0, 1000] y reconstrucción según el orden de arr2.
Tiempo O(n + m + K); espacio auxiliar O(K), sin contar la salida; K = 1001.
"""


class Solution:
    def relativeSortArray(self, arr1: list[int], arr2: list[int]) -> list[int]:
        """Ordena con frecuencias. Tiempo O(n + m + K); espacio O(K)."""
        counts = [0] * 1001
        for value in arr1:
            if not 0 <= value <= 1000:
                raise ValueError("Los valores deben estar entre 0 y 1000.")
            counts[value] += 1
        result: list[int] = []
        for value in arr2:
            if not 0 <= value <= 1000 or counts[value] == 0:
                raise ValueError("arr2 debe contener valores únicos presentes en arr1.")
            for _ in range(counts[value]):
                result.append(value)
            counts[value] = 0
        for value, count in enumerate(counts):
            for _ in range(count):
                result.append(value)
        return result


if __name__ == "__main__":
    assert Solution().relativeSortArray(
        [2, 3, 1, 3, 2, 4, 6, 7, 9, 2, 19], [2, 1, 4, 3, 9, 6]
    ) == [2, 2, 2, 1, 4, 3, 3, 9, 6, 7, 19]
