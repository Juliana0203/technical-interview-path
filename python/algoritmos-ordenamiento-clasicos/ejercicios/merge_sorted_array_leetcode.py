"""LeetCode 88 - Merge Sorted Array (Easy).

Mezcla dos arreglos ordenados desde el final de nums1.
Tiempo O(m + n); espacio auxiliar O(1).
"""


class Solution:
    def merge(self, nums1: list[int], m: int, nums2: list[int], n: int) -> None:
        """Mezcla en nums1 desde atrás. Tiempo O(m + n); espacio O(1)."""
        if m < 0 or n < 0 or len(nums1) != m + n or len(nums2) != n:
            raise ValueError("Las longitudes deben coincidir con m y n.")
        left, right, dest = m - 1, n - 1, m + n - 1
        while right >= 0:
            if left >= 0 and nums1[left] > nums2[right]:
                nums1[dest] = nums1[left]
                left -= 1
            else:
                nums1[dest] = nums2[right]
                right -= 1
            dest -= 1


if __name__ == "__main__":
    first = [1, 2, 3, 0, 0, 0]
    Solution().merge(first, 3, [2, 5, 6], 3)
    assert first == [1, 2, 2, 3, 5, 6]
