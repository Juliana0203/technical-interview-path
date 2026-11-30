"""LeetCode 704 (Easy): búsqueda binaria iterativa.

Tiempo O(log n); espacio O(1). La lista debe estar ordenada.
"""


class Solution:
    def search(self, nums: list[int], target: int) -> int:
        """Devuelve el índice o -1 si no existe."""
        left, right = 0, len(nums) - 1
        while left <= right:
            middle = (left + right) // 2
            if nums[middle] == target:
                return middle
            if nums[middle] < target:
                left = middle + 1
            else:
                right = middle - 1
        return -1


if __name__ == "__main__":
    assert Solution().search([-1, 0, 3, 5, 9], 9) == 4
    assert Solution().search([], 1) == -1
