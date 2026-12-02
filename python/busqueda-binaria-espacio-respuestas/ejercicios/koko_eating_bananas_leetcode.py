"""LeetCode 875 - Koko Eating Bananas (Medium).

Patrón: búsqueda binaria de la velocidad mínima factible.
Tiempo: O(n log(max(piles))); espacio auxiliar: O(1).
"""


class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        """Devuelve la velocidad entera mínima que cumple el límite de horas."""
        if h <= 0 or any(pile <= 0 for pile in piles):
            raise ValueError("Se requieren horas y pilas positivas.")
        if not piles:
            return 0
        if h < len(piles):
            raise ValueError("No hay suficientes horas para procesar cada pila.")

        low, high = 1, max(piles)
        while low < high:
            speed = (low + high) // 2
            hours_needed = sum((pile + speed - 1) // speed for pile in piles)
            if hours_needed <= h:
                high = speed
            else:
                low = speed + 1
        return low


if __name__ == "__main__":
    solution = Solution()
    assert solution.minEatingSpeed([3, 6, 7, 11], 8) == 4
    assert solution.minEatingSpeed([30, 11, 23, 4, 20], 5) == 30
    assert solution.minEatingSpeed([30, 11, 23, 4, 20], 6) == 23
    print("LeetCode 875: OK")
