"""LeetCode 435 - Non-overlapping Intervals (Medium).

Greedy por final más temprano; intervalos que se tocan no se solapan.
Tiempo O(n log n); espacio auxiliar O(n), sin contar la entrada.
"""


class Solution:
    def eraseOverlapIntervals(self, intervals: list[list[int]]) -> int:
        """Devuelve el mínimo de eliminaciones. Tiempo O(n log n); espacio O(n)."""
        ordered = sorted(intervals, key=lambda interval: interval[1])
        removals = 0
        previous_end: int | None = None
        for start, end in ordered:
            if previous_end is not None and start < previous_end:
                removals += 1
            else:
                previous_end = end
        return removals


if __name__ == "__main__":
    assert Solution().eraseOverlapIntervals([[1, 2], [2, 3], [3, 4], [1, 3]]) == 1
