"""LeetCode 703 - Kth Largest Element in a Stream (Easy).

Min-heap de hasta k valores. Inicialización O(n log(k + 1)), cada add
O(log(k + 1)); espacio O(k). La entrada inicial debe tener al menos k - 1.
"""

import heapq


class KthLargest:
    def __init__(self, k: int, nums: list[int]) -> None:
        """Inicializa el heap; tiempo O(n log(k + 1)), espacio O(k)."""
        if k < 1 or len(nums) < k - 1:
            raise ValueError("k debe ser positivo y nums contener al menos k - 1 valores.")
        self.k = k
        self.heap: list[int] = []
        for value in nums:
            self._offer(value)

    def _offer(self, value: int) -> None:
        """Conserva los k mayores; tiempo O(log(k + 1)), espacio adicional O(1)."""
        if len(self.heap) < self.k:
            heapq.heappush(self.heap, value)
        elif value > self.heap[0]:
            heapq.heapreplace(self.heap, value)

    def add(self, val: int) -> int:
        """Añade y devuelve el k-ésimo mayor; O(log(k + 1)) tiempo y O(1) adicional."""
        self._offer(val)
        return self.heap[0]


if __name__ == "__main__":
    stream = KthLargest(3, [4, 5, 8, 2])
    assert [stream.add(value) for value in [3, 5, 10, 9, 4]] == [4, 5, 5, 8, 8]
