"""LeetCode 128 (Medium): inicios de secuencia en un conjunto.

Tiempo esperado O(n); espacio O(n).
"""


class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        """Cuenta cada secuencia desde su inicio."""
        values = set(nums)
        best = 0
        for value in values:
            if value - 1 not in values:
                end = value
                while end in values:
                    end += 1
                best = max(best, end - value)
        return best


if __name__ == "__main__":
    assert Solution().longestConsecutive([100, 4, 200, 1, 3, 2]) == 4
    assert Solution().longestConsecutive([]) == 0
