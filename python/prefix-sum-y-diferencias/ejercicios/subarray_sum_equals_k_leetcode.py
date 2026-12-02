"""LeetCode 560 - Subarray Sum Equals K (Medium).

Patrón: prefijo acumulado y frecuencia de prefijos anteriores.
Tiempo esperado: O(n); espacio: O(n).
"""


class Solution:
    def subarraySum(self, nums: list[int], k: int) -> int:
        """Cuenta los subarreglos con suma k en O(n) esperado."""
        frequencies = {0: 1}
        prefix = 0
        count = 0
        for value in nums:
            prefix += value
            count += frequencies.get(prefix - k, 0)
            frequencies[prefix] = frequencies.get(prefix, 0) + 1
        return count


if __name__ == "__main__":
    solution = Solution()
    assert solution.subarraySum([1, 1, 1], 2) == 2
    assert solution.subarraySum([1, 2, 3], 3) == 2
    assert solution.subarraySum([1, -1, 0], 0) == 3
    print("LeetCode 560: OK")
