"""LeetCode 303 - Range Sum Query - Immutable (Easy).

Patrón: suma prefija 1D con cero inicial.
Inicialización: O(n); consulta: O(1); espacio: O(n).
"""


class NumArray:
    def __init__(self, nums: list[int]) -> None:
        self.prefix = [0]
        for value in nums:
            self.prefix.append(self.prefix[-1] + value)

    def sumRange(self, left: int, right: int) -> int:
        """Devuelve la suma inclusiva en O(1)."""
        if left < 0 or right < left or right + 1 >= len(self.prefix):
            raise IndexError("El rango está fuera de los límites de nums.")
        return self.prefix[right + 1] - self.prefix[left]


if __name__ == "__main__":
    array = NumArray([-2, 0, 3, -5, 2, -1])
    assert array.sumRange(0, 2) == 1
    assert array.sumRange(2, 5) == -1
    assert array.sumRange(0, 5) == -3
    print("LeetCode 303: OK")
