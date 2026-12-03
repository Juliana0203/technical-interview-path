"""LeetCode 496 - Next Greater Element I (Easy).

Pila decreciente y diccionario de respuestas; valores únicos según el problema.
Tiempo O(n + m) esperado; espacio auxiliar O(n).
"""


class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        """Encuentra el siguiente mayor en nums2 para cada valor de nums1."""
        pending: list[int] = []
        greater: dict[int, int] = {}
        for value in nums2:
            while pending and pending[-1] < value:
                greater[pending.pop()] = value
            pending.append(value)
        return [greater.get(value, -1) for value in nums1]


if __name__ == "__main__":
    assert Solution().nextGreaterElement([4, 1, 2], [1, 3, 4, 2]) == [-1, 3, -1]
