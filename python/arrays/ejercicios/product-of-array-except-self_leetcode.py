"""LeetCode 238 (Medium): productos de prefijo y sufijo sin división.

Tiempo O(n); espacio auxiliar O(1), sin contar la lista de salida.
"""


class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        """Calcula el producto de todos los elementos salvo cada posición."""
        result = [1] * len(nums)
        prefix = 1
        for i, value in enumerate(nums):
            result[i] = prefix
            prefix *= value
        suffix = 1
        for i in range(len(nums) - 1, -1, -1):
            result[i] *= suffix
            suffix *= nums[i]
        return result


if __name__ == "__main__":
    assert Solution().productExceptSelf([1, 2, 3, 4]) == [24, 12, 8, 6]
    assert Solution().productExceptSelf([0, 0]) == [0, 0]
