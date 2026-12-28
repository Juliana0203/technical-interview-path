"""LeetCode 75 - Sort Colors (Medium).

Partición de tres vías (bandera neerlandesa): O(n) tiempo y O(1) espacio.
Ordena la lista de ceros, unos y doses en el lugar.
"""


class Solution:
    def sortColors(self, nums: list[int]) -> None:
        """Reordena colores en el lugar. Tiempo O(n); espacio O(1)."""
        if any(value not in (0, 1, 2) for value in nums):
            raise ValueError("Los colores deben ser 0, 1 o 2.")
        low = current = 0
        high = len(nums) - 1
        while current <= high:
            if nums[current] == 0:
                nums[low], nums[current] = nums[current], nums[low]
                low += 1
                current += 1
            elif nums[current] == 2:
                nums[current], nums[high] = nums[high], nums[current]
                high -= 1
            else:
                current += 1


if __name__ == "__main__":
    colors = [2, 0, 2, 1, 1, 0]
    Solution().sortColors(colors)
    assert colors == [0, 0, 1, 1, 2, 2]
