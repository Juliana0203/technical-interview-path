"""LeetCode 1046 (Easy): max-heap mediante valores negados.

Tiempo O(n log n); espacio O(n).
"""

import heapq


class Solution:
    def lastStoneWeight(self, stones: list[int]) -> int:
        """Combina repetidamente las dos piedras más pesadas."""
        heap = [-stone for stone in stones]
        heapq.heapify(heap)
        while len(heap) > 1:
            first = -heapq.heappop(heap)
            second = -heapq.heappop(heap)
            if first != second:
                heapq.heappush(heap, -(first - second))
        return -heap[0] if heap else 0


if __name__ == "__main__":
    assert Solution().lastStoneWeight([2, 7, 4, 1, 8, 1]) == 1
    assert Solution().lastStoneWeight([1, 1]) == 0
