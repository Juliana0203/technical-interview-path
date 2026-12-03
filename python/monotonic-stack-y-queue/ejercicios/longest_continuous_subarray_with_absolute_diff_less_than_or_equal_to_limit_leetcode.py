"""LeetCode 1438 - Longest Continuous Subarray With Absolute Diff Less Than or Equal to Limit (Medium).

Ventana deslizante con deques monótonas de mínimo y máximo.
Tiempo O(n); espacio auxiliar O(n) en el peor caso.
"""

from collections import deque


class Solution:
    def longestSubarray(self, nums: list[int], limit: int) -> int:
        """Devuelve la longitud máxima cuya diferencia extremo a extremo es válida."""
        if limit < 0:
            raise ValueError("limit debe ser no negativo.")
        minimum: deque[int] = deque()
        maximum: deque[int] = deque()
        left = 0
        best = 0
        for right, value in enumerate(nums):
            while minimum and nums[minimum[-1]] >= value:
                minimum.pop()
            while maximum and nums[maximum[-1]] <= value:
                maximum.pop()
            minimum.append(right)
            maximum.append(right)
            while nums[maximum[0]] - nums[minimum[0]] > limit:
                if minimum[0] == left:
                    minimum.popleft()
                if maximum[0] == left:
                    maximum.popleft()
                left += 1
            best = max(best, right - left + 1)
        return best


if __name__ == "__main__":
    assert Solution().longestSubarray([8, 2, 4, 7], 4) == 2
    assert Solution().longestSubarray([10, 1, 2, 4, 7, 2], 5) == 4
