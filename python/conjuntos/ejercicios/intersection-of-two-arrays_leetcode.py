"""LeetCode 349 (Easy): intersección con conjuntos.

Tiempo esperado O(n + m); espacio O(n + m), incluida la salida.
"""


class Solution:
    def intersection(self, nums1: list[int], nums2: list[int]) -> list[int]:
        """Devuelve cada valor común una sola vez."""
        return list(set(nums1) & set(nums2))


if __name__ == "__main__":
    assert set(Solution().intersection([1, 2, 2, 1], [2, 2])) == {2}
    assert Solution().intersection([], [1]) == []
