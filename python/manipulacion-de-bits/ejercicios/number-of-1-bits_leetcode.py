"""LeetCode 191 - Number of 1 Bits.

Patrón: Kernighan elimina el bit activo menos significativo en cada iteración.
Tiempo: O(w), con w bits activos; espacio auxiliar: O(1).
"""


class Solution:
    def hammingWeight(self, n: int) -> int:
        """Cuenta bits en O(w) tiempo y O(1) espacio auxiliar."""
        count = 0
        while n:
            n &= n - 1
            count += 1
        return count


if __name__ == "__main__":
    solution = Solution()
    assert solution.hammingWeight(0b00000000000000000000000000001011) == 3
    assert solution.hammingWeight(0b00000000000000000000000010000000) == 1
    assert solution.hammingWeight(0b11111111111111111111111111111101) == 31
    print("LeetCode 191: OK")
