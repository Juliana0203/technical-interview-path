"""LeetCode 215 - Kth Largest Element in an Array (Medium).

Quickselect de tres vías con pivote aleatorio. Tiempo O(n) esperado,
O(n²) peor caso; espacio auxiliar O(n) para conservar la entrada.
"""

from random import randrange


class Solution:
    def findKthLargest(self, nums: list[int], k: int) -> int:
        """Devuelve el k-ésimo mayor; O(n) esperado, peor O(n²), espacio O(n)."""
        if not 1 <= k <= len(nums):
            raise ValueError("k debe estar entre 1 y la longitud de nums.")
        values = nums.copy()
        target = len(values) - k
        start, end = 0, len(values)
        while True:
            pivot = values[randrange(start, end)]
            low, current, high = start, start, end
            while current < high:
                if values[current] < pivot:
                    values[low], values[current] = values[current], values[low]
                    low += 1
                    current += 1
                elif values[current] > pivot:
                    high -= 1
                    values[current], values[high] = values[high], values[current]
                else:
                    current += 1
            if target < low:
                end = low
            elif target >= high:
                start = high
            else:
                return pivot


if __name__ == "__main__":
    assert Solution().findKthLargest([3, 2, 1, 5, 6, 4], 2) == 5
    assert Solution().findKthLargest([3, 2, 3, 1, 2, 4, 5, 5, 6], 4) == 4
