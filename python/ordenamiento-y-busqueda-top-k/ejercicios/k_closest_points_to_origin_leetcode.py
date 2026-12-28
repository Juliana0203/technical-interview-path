"""LeetCode 973 - K Closest Points to Origin (Medium).

Max-heap simulado con distancias e índices negados. Tiempo O(n log(k + 1))
para k >= 1; con k = 0, O(n) por validación. Espacio auxiliar O(k),
sin contar la lista de salida.
"""

import heapq


class Solution:
    def kClosest(self, points: list[list[int]], k: int) -> list[list[int]]:
        """Devuelve k puntos cercanos; O(n log(k + 1)) tiempo y O(k) espacio."""
        if not 0 <= k <= len(points):
            raise ValueError("k debe estar entre 0 y la cantidad de puntos.")
        if any(len(point) != 2 for point in points):
            raise ValueError("Cada punto debe tener exactamente dos coordenadas.")
        if k == 0:
            return []
        heap: list[tuple[int, int]] = []
        for index, (x, y) in enumerate(points):
            candidate = (-(x * x + y * y), -index)
            if len(heap) < k:
                heapq.heappush(heap, candidate)
            elif candidate > heap[0]:
                heapq.heapreplace(heap, candidate)
        return [points[-index] for _, index in heap]


if __name__ == "__main__":
    assert Solution().kClosest([[1, 3], [-2, 2]], 1) == [[-2, 2]]
