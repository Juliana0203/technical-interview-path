"""LeetCode 136 - Single Number.

Patrón: XOR cancela los pares y conserva el único valor sin pareja.
Tiempo: O(n). Espacio auxiliar: O(1), ignorando el tamaño de los enteros.
"""


class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        """Resuelve en O(n) tiempo y O(1) espacio auxiliar."""
        result = 0
        for value in nums:
            result ^= value
        return result


if __name__ == "__main__":
    solution = Solution()
    assert solution.singleNumber([2, 2, 1]) == 1
    assert solution.singleNumber([4, 1, 2, 1, 2]) == 4
    assert solution.singleNumber([-1]) == -1
    print("LeetCode 136: OK")
