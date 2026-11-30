"""LeetCode 344 - Reverse String (Easy).

Patrón: dos punteros intercambian los extremos de la lista in situ.
Tiempo: O(n). Espacio auxiliar: O(1).
"""


class Solution:
    def reverseString(self, s: list[str]) -> None:
        """Invierte s en el lugar. Tiempo: O(n); espacio auxiliar: O(1)."""
        left, right = 0, len(s) - 1
        while left < right:
            s[left], s[right] = s[right], s[left]
            left += 1
            right -= 1


if __name__ == "__main__":
    solution = Solution()
    letters = ["h", "e", "l", "l", "o"]
    assert solution.reverseString(letters) is None
    assert letters == ["o", "l", "l", "e", "h"]
    letters = ["a"]
    solution.reverseString(letters)
    assert letters == ["a"]
    letters = []
    solution.reverseString(letters)
    assert letters == []
    print("LeetCode 344: OK")
