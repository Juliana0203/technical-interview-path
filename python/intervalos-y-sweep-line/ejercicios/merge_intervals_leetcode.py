"""LeetCode 56 - Merge Intervals (Medium).

Ordena por inicio y fusiona rangos cerrados que se solapan.
Tiempo O(n log n); espacio auxiliar O(n), sin contar la salida.
"""


class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        """Fusiona solapamientos. Tiempo O(n log n); espacio O(n)."""
        if not intervals:
            return []
        ordered = sorted(intervals)
        result = [ordered[0].copy()]
        for start, end in ordered[1:]:
            if start <= result[-1][1]:
                result[-1][1] = max(result[-1][1], end)
            else:
                result.append([start, end])
        return result


if __name__ == "__main__":
    assert Solution().merge([[1, 3], [2, 6], [8, 10], [15, 18]]) == [
        [1, 6], [8, 10], [15, 18]
    ]
