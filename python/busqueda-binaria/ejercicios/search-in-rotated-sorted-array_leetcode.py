"""LeetCode 33 (Medium): búsqueda binaria en una mitad ordenada.

Tiempo O(log n); espacio O(1). Los valores son distintos.
"""


class Solution:
    def search(self, nums: list[int], target: int) -> int:
        """Devuelve el índice del objetivo o -1."""
        left, right = 0, len(nums) - 1
        while left <= right:
            middle = (left + right) // 2
            if nums[middle] == target:
                return middle
            if nums[left] <= nums[middle]:
                if nums[left] <= target < nums[middle]:
                    right = middle - 1
                else:
                    left = middle + 1
            elif nums[middle] < target <= nums[right]:
                left = middle + 1
            else:
                right = middle - 1
        return -1


if __name__ == "__main__":
    assert Solution().search([4, 5, 6, 7, 0, 1, 2], 0) == 4
    assert Solution().search([4, 5, 6, 7, 0, 1, 2], 3) == -1
