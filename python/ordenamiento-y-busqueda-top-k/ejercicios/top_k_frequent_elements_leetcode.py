"""LeetCode 347 - Top K Frequent Elements (Medium).

Conteo y agrupación por frecuencia (bucket sort).
Tiempo O(n) esperado por hashing; espacio auxiliar O(n).
"""

from collections import Counter


class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        """Devuelve k valores frecuentes; tiempo O(n) esperado, espacio O(n)."""
        counts = Counter(nums)
        if not 1 <= k <= len(counts):
            raise ValueError("k debe estar entre 1 y el número de valores distintos.")
        buckets: list[list[int]] = [[] for _ in range(len(nums) + 1)]
        for value, frequency in counts.items():
            buckets[frequency].append(value)
        result: list[int] = []
        for bucket in reversed(buckets):
            for value in bucket:
                result.append(value)
                if len(result) == k:
                    return result
        raise RuntimeError("No se encontraron suficientes valores distintos.")


if __name__ == "__main__":
    assert set(Solution().topKFrequent([1, 1, 1, 2, 2, 3], 2)) == {1, 2}
