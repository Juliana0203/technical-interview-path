"""LeetCode 739 - Daily Temperatures (Medium).

Pila decreciente de índices pendientes. Tiempo O(n); espacio auxiliar O(n).
"""


class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        """Cuenta los días hasta la siguiente temperatura estrictamente mayor."""
        result = [0] * len(temperatures)
        pending: list[int] = []
        for index, value in enumerate(temperatures):
            while pending and temperatures[pending[-1]] < value:
                previous = pending.pop()
                result[previous] = index - previous
            pending.append(index)
        return result


if __name__ == "__main__":
    assert Solution().dailyTemperatures([73, 74, 75, 71, 69, 72, 76, 73]) == [
        1, 1, 4, 2, 1, 1, 0, 0
    ]
