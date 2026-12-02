"""LeetCode 1011 - Capacity To Ship Packages Within D Days (Medium).

Patrón: búsqueda binaria de la capacidad mínima y simulación greedy.
Tiempo: O(n log(sum(weights))); espacio auxiliar: O(1).
"""


class Solution:
    def shipWithinDays(self, weights: list[int], days: int) -> int:
        """Devuelve la capacidad mínima que permite enviar en el plazo."""
        if days <= 0 or any(weight <= 0 for weight in weights):
            raise ValueError("Se requieren días y pesos positivos.")
        if not weights:
            return 0

        low, high = max(weights), sum(weights)
        while low < high:
            capacity = (low + high) // 2
            days_needed = 1
            load = 0
            for weight in weights:
                if load + weight > capacity:
                    days_needed += 1
                    load = 0
                load += weight
            if days_needed <= days:
                high = capacity
            else:
                low = capacity + 1
        return low


if __name__ == "__main__":
    solution = Solution()
    assert solution.shipWithinDays([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 5) == 15
    assert solution.shipWithinDays([3, 2, 2, 4, 1, 4], 3) == 6
    assert solution.shipWithinDays([1, 2, 3, 1, 1], 4) == 3
    print("LeetCode 1011: OK")
