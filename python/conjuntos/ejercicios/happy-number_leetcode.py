"""LeetCode 202 (Easy): detectar ciclos con un conjunto.

Tiempo y espacio O(log n) para el primer cálculo y el conjunto de estados,
con números decimales; los estados posteriores quedan acotados.
"""


class Solution:
    def isHappy(self, n: int) -> bool:
        """Sigue la suma de cuadrados hasta llegar a 1 o repetir un estado."""
        if n <= 0:
            raise ValueError("n debe ser positivo")
        seen: set[int] = set()
        while n != 1 and n not in seen:
            seen.add(n)
            total = 0
            while n:
                n, digit = divmod(n, 10)
                total += digit * digit
            n = total
        return n == 1


if __name__ == "__main__":
    assert Solution().isHappy(19)
    assert not Solution().isHappy(2)
