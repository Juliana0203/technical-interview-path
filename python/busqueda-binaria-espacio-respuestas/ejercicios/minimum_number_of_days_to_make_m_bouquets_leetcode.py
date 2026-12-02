"""LeetCode 1482 - Minimum Number of Days to Make m Bouquets (Medium).

Patrón: búsqueda binaria del primer día factible y conteo de ramos contiguos.
Tiempo: O(n log(max(bloomDay))); espacio auxiliar: O(1).
"""


class Solution:
    def minDays(self, bloomDay: list[int], m: int, k: int) -> int:
        """Devuelve el menor día para preparar m ramos de k flores contiguas."""
        if m <= 0 or k <= 0 or any(day < 0 for day in bloomDay):
            raise ValueError("m y k deben ser positivos y los días no negativos.")
        if m * k > len(bloomDay):
            return -1

        def feasible(day: int) -> bool:
            bouquets = 0
            consecutive = 0
            for bloom_day in bloomDay:
                if bloom_day <= day:
                    consecutive += 1
                    if consecutive == k:
                        bouquets += 1
                        consecutive = 0
                        if bouquets >= m:
                            return True
                else:
                    consecutive = 0
            return False

        low, high = min(bloomDay), max(bloomDay)
        while low < high:
            day = (low + high) // 2
            if feasible(day):
                high = day
            else:
                low = day + 1
        return low


if __name__ == "__main__":
    solution = Solution()
    assert solution.minDays([1, 10, 3, 10, 2], 3, 1) == 3
    assert solution.minDays([1, 10, 3, 10, 2], 3, 2) == -1
    assert solution.minDays([7, 7, 7, 7, 12, 7, 7], 2, 3) == 12
    print("LeetCode 1482: OK")
