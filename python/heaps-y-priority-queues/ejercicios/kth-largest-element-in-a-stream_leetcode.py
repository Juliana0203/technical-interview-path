"""LeetCode 703 (Easy): min-heap con los k mayores vistos.

Inicialización O(n log k), cada add O(log k); espacio O(k).
"""

import heapq


class KthLargest:
    def __init__(self, k: int, nums: list[int]) -> None:
        if k <= 0 or len(nums) < k - 1:
            raise ValueError("Se necesita k positivo y al menos k-1 valores iniciales")
        self.k = k
        self.heap: list[int] = []
        for value in nums:
            self._insert(value)

    def _insert(self, value: int) -> None:
        if len(self.heap) < self.k:
            heapq.heappush(self.heap, value)
        elif value > self.heap[0]:
            heapq.heapreplace(self.heap, value)

    def add(self, val: int) -> int:
        """Inserta un valor y devuelve el k-ésimo mayor."""
        self._insert(val)
        return self.heap[0]


if __name__ == "__main__":
    stream = KthLargest(3, [4, 5, 8, 2])
    assert [stream.add(x) for x in [3, 5, 10, 9, 4]] == [4, 5, 5, 8, 8]
