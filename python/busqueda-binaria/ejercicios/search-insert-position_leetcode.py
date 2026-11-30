"""LeetCode 35 (Easy): búsqueda del primer índice no menor al objetivo.

Tiempo O(log n); espacio O(1). La lista debe estar ordenada.
"""


class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        """Devuelve la posición de inserción en orden."""
        left, right = 0, len(nums)
        while left < right:
            middle = (left + right) // 2
            if nums[middle] < target:
                left = middle + 1
            else:
                right = middle
        return left


if __name__ == "__main__":
    assert Solution().searchInsert([1, 3, 5, 6], 2) == 1
    assert Solution().searchInsert([], 2) == 0
