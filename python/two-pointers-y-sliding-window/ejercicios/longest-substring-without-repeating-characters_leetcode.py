"""LeetCode 3 - Longest Substring Without Repeating Characters (Medium).

Patrón: ventana variable y última posición de cada carácter.
Tiempo: O(n) esperado; O(n²) con colisiones patológicas del diccionario.
Espacio auxiliar: O(d), con d caracteres distintos de la entrada.
"""


class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        """Calcula la longitud máxima en O(n) esperado y O(d) espacio."""
        last_seen: dict[str, int] = {}
        left = 0
        best = 0
        for right, char in enumerate(s):
            if char in last_seen:
                left = max(left, last_seen[char] + 1)
            last_seen[char] = right
            best = max(best, right - left + 1)
        return best


if __name__ == "__main__":
    solution = Solution()
    assert solution.lengthOfLongestSubstring("abcabcbb") == 3
    assert solution.lengthOfLongestSubstring("bbbbb") == 1
    assert solution.lengthOfLongestSubstring("pwwkew") == 3
    assert solution.lengthOfLongestSubstring("abba") == 2
    assert solution.lengthOfLongestSubstring("") == 0
    print("LeetCode 3: OK")
