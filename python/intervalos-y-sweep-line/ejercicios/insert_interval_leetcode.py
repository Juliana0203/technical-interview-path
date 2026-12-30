"""LeetCode 57 - Insert Interval (Medium).

Recorrido lineal en tres fases: anteriores, solapados y posteriores.
Tiempo O(n); espacio O(n) para el resultado.
"""


class Solution:
    def insert(self, intervals: list[list[int]], newInterval: list[int]) -> list[list[int]]:
        """Inserta y fusiona en intervalos ordenados no solapados."""
        if len(newInterval) != 2 or newInterval[0] > newInterval[1]:
            raise ValueError("newInterval debe ser un intervalo válido.")
        result: list[list[int]] = []
        index = 0
        start, end = newInterval
        while index < len(intervals) and intervals[index][1] < start:
            result.append(intervals[index].copy())
            index += 1
        while index < len(intervals) and intervals[index][0] <= end:
            start = min(start, intervals[index][0])
            end = max(end, intervals[index][1])
            index += 1
        result.append([start, end])
        result.extend(interval.copy() for interval in intervals[index:])
        return result


if __name__ == "__main__":
    assert Solution().insert([[1, 3], [6, 9]], [2, 5]) == [[1, 5], [6, 9]]
