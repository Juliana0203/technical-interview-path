"""LeetCode 986 - Interval List Intersections (Medium).

Dos punteros sobre listas ordenadas y disjuntas.
Tiempo O(m + n); espacio auxiliar O(1), sin contar la salida.
"""


class Solution:
    def intervalIntersection(
        self, firstList: list[list[int]], secondList: list[list[int]]
    ) -> list[list[int]]:
        """Devuelve cruces cerrados. Tiempo O(m + n); espacio O(1) auxiliar."""
        intersections: list[list[int]] = []
        first = second = 0
        while first < len(firstList) and second < len(secondList):
            start = max(firstList[first][0], secondList[second][0])
            end = min(firstList[first][1], secondList[second][1])
            if start <= end:
                intersections.append([start, end])
            if firstList[first][1] <= secondList[second][1]:
                first += 1
            else:
                second += 1
        return intersections


if __name__ == "__main__":
    assert Solution().intervalIntersection(
        [[0, 2], [5, 10]], [[1, 5], [8, 12]]
    ) == [[1, 2], [5, 5], [8, 10]]
