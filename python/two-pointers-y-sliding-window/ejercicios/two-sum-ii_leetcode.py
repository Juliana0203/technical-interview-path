"""LeetCode 167 - Two Sum II - Input Array Is Sorted (Medium).

Patrón: dos extremos sobre la entrada ordenada; la respuesta usa índices
de base uno. El enunciado garantiza exactamente una solución.
Tiempo: O(n). Espacio auxiliar: O(1).
"""


class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        """Devuelve los índices en base uno. Tiempo: O(n); espacio: O(1)."""
        left, right = 0, len(numbers) - 1
        while left < right:
            total = numbers[left] + numbers[right]
            if total == target:
                return [left + 1, right + 1]
            if total < target:
                left += 1
            else:
                right -= 1
        raise ValueError("No existe una pareja que sume el objetivo.")


if __name__ == "__main__":
    solution = Solution()
    assert solution.twoSum([2, 7, 11, 15], 9) == [1, 2]
    assert solution.twoSum([2, 3, 4], 6) == [1, 3]
    assert solution.twoSum([-1, 0], -1) == [1, 2]
    assert solution.twoSum([3, 3], 6) == [1, 2]
    print("LeetCode 167: OK")
