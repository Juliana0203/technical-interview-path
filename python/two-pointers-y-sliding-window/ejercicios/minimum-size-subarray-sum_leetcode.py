"""LeetCode 209 - Minimum Size Subarray Sum (Medium).

Patrón: ventana variable; expandir y contraer con números positivos.
El problema garantiza un objetivo positivo y elementos positivos.
Tiempo: O(n). Espacio auxiliar: O(1).
"""


class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        """Devuelve la longitud mínima en O(n) tiempo y O(1) espacio."""
        if target <= 0:
            raise ValueError("El objetivo debe ser positivo.")
        if any(value <= 0 for value in nums):
            raise ValueError("Todos los elementos deben ser positivos.")
        left = 0
        window_sum = 0
        best = len(nums) + 1
        for right, value in enumerate(nums):
            window_sum += value
            while window_sum >= target:
                best = min(best, right - left + 1)
                window_sum -= nums[left]
                left += 1
        return 0 if best == len(nums) + 1 else best


if __name__ == "__main__":
    solution = Solution()
    assert solution.minSubArrayLen(7, [2, 3, 1, 2, 4, 3]) == 2
    assert solution.minSubArrayLen(4, [1, 4, 4]) == 1
    assert solution.minSubArrayLen(11, [1, 1, 1, 1]) == 0
    assert solution.minSubArrayLen(3, []) == 0
    print("LeetCode 209: OK")
