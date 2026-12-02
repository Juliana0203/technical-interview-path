"""LeetCode 69 - Sqrt(x) (Easy).

Patrón: búsqueda binaria del mayor entero cuyo cuadrado no supera x.
Tiempo: O(log(x + 1)); espacio auxiliar: O(1).
"""


class Solution:
    def mySqrt(self, x: int) -> int:
        """Devuelve floor(sqrt(x)) sin usar raíces flotantes."""
        if x < 0:
            raise ValueError("x debe ser no negativo.")
        low, high = 0, x
        answer = 0
        while low <= high:
            middle = (low + high) // 2
            if middle * middle <= x:
                answer = middle
                low = middle + 1
            else:
                high = middle - 1
        return answer


if __name__ == "__main__":
    solution = Solution()
    assert solution.mySqrt(4) == 2
    assert solution.mySqrt(8) == 2
    assert solution.mySqrt(0) == 0
    print("LeetCode 69: OK")
