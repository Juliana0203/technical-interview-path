"""LeetCode 190 - Reverse Bits.

Patrón: extracción del bit menos significativo y construcción de la salida
en un ancho fijo de 32 bits.
Tiempo: O(32) = O(1). Espacio auxiliar: O(1).
"""


class Solution:
    def reverseBits(self, n: int) -> int:
        """Invierte 32 bits en O(1) tiempo y O(1) espacio auxiliar."""
        result = 0
        for _ in range(32):
            result = (result << 1) | (n & 1)
            n >>= 1
        return result


if __name__ == "__main__":
    solution = Solution()
    assert solution.reverseBits(0b00000010100101000001111010011100) == (
        0b00111001011110000010100101000000
    )
    assert solution.reverseBits(0b11111111111111111111111111111101) == (
        0b10111111111111111111111111111111
    )
    assert solution.reverseBits(0) == 0
    print("LeetCode 190: OK")
