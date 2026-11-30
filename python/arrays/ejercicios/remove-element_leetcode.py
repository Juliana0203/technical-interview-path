"""LeetCode 27 (Easy): compactación con dos índices.

Tiempo O(n); espacio auxiliar O(1).
"""


class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:
        """Conserva al inicio los valores distintos de val."""
        write = 0
        for value in nums:
            if value != val:
                nums[write] = value
                write += 1
        return write


if __name__ == "__main__":
    nums = [3, 2, 2, 3]
    length = Solution().removeElement(nums, 3)
    assert nums[:length] == [2, 2]
