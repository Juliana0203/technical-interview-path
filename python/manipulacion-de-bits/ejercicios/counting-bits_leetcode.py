"""LeetCode 338 - Counting Bits.

Patrón: programación dinámica; quitar el bit activo menos significativo
relaciona cada valor con un valor ya calculado.
Tiempo: O(n). Espacio: O(n) para la lista de resultados.
"""


class Solution:
    def countBits(self, n: int) -> list[int]:
        """Calcula el resultado en O(n) tiempo y O(n) espacio."""
        counts = [0] * (n + 1)
        for value in range(1, n + 1):
            counts[value] = counts[value & (value - 1)] + 1
        return counts


if __name__ == "__main__":
    solution = Solution()
    assert solution.countBits(2) == [0, 1, 1]
    assert solution.countBits(5) == [0, 1, 1, 2, 1, 2]
    assert solution.countBits(0) == [0]
    print("LeetCode 338: OK")
