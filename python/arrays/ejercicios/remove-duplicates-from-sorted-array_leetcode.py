"""LeetCode 26 (Easy): compactación en lista ordenada.

Tiempo O(n); espacio auxiliar O(1).
"""


class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        """Conserva una copia de cada valor al inicio."""
        write = 0
        for value in nums:
            if write == 0 or value != nums[write - 1]:
                nums[write] = value
                write += 1
        return write


if __name__ == "__main__":
    nums = [1, 1, 2]
    length = Solution().removeDuplicates(nums)
    assert nums[:length] == [1, 2]
    assert Solution().removeDuplicates([]) == 0
