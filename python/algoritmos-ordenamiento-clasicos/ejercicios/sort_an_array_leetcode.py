"""LeetCode 912 - Sort an Array (Medium).

Merge Sort iterativo: tiempo O(n log n), espacio auxiliar O(n).
Devuelve una lista ordenada sin modificar la entrada.
"""


class Solution:
    def sortArray(self, nums: list[int]) -> list[int]:
        """Ordena con mezclas de segmentos. Tiempo O(n log n); espacio O(n)."""
        result = nums.copy()
        auxiliary = result.copy()
        n = len(result)
        width = 1
        while width < n:
            for start in range(0, n, 2 * width):
                middle, end = min(start + width, n), min(start + 2 * width, n)
                left, right = start, middle
                for dest in range(start, end):
                    if left < middle and (
                        right >= end or result[left] <= result[right]
                    ):
                        auxiliary[dest] = result[left]
                        left += 1
                    else:
                        auxiliary[dest] = result[right]
                        right += 1
            result, auxiliary = auxiliary, result
            width *= 2
        return result


if __name__ == "__main__":
    assert Solution().sortArray([5, 1, 1, 2, 0, 0]) == [0, 0, 1, 1, 2, 5]
