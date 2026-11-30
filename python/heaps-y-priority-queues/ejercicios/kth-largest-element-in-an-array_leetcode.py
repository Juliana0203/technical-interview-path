"""LeetCode 215 (Medium): min-heap de tamaño k.

Tiempo O(n log k); espacio O(k).
"""

import heapq


class Solution:
    def findKthLargest(self, nums: list[int], k: int) -> int:
        """Devuelve el k-ésimo mayor, contando duplicados."""
        if not 1 <= k <= len(nums):
            raise ValueError("k debe estar entre 1 y el tamaño de nums")
        heap: list[int] = []
        for value in nums:
            if len(heap) < k:
                heapq.heappush(heap, value)
            elif value > heap[0]:
                heapq.heapreplace(heap, value)
        return heap[0]


if __name__ == "__main__":
    assert Solution().findKthLargest([3, 2, 1, 5, 6, 4], 2) == 5
    assert Solution().findKthLargest([3, 3, 1], 2) == 3
