"""LeetCode 1109 - Corporate Flight Bookings (Medium).

Patrón: arreglo de diferencia para actualizaciones de rangos inclusivos.
Tiempo: O(n + b); espacio auxiliar: O(n), con b reservas.
"""


class Solution:
    def corpFlightBookings(
        self, bookings: list[list[int]], n: int
    ) -> list[int]:
        """Devuelve asientos por vuelo; los números de vuelo son base uno."""
        difference = [0] * (n + 1)
        for first, last, seats in bookings:
            difference[first - 1] += seats
            difference[last] -= seats

        result: list[int] = []
        current = 0
        for change in difference[:-1]:
            current += change
            result.append(current)
        return result


if __name__ == "__main__":
    solution = Solution()
    assert solution.corpFlightBookings(
        [[1, 2, 10], [2, 3, 20], [2, 5, 25]], 5
    ) == [10, 55, 45, 25, 25]
    assert solution.corpFlightBookings([[1, 1, 5]], 1) == [5]
    print("LeetCode 1109: OK")
