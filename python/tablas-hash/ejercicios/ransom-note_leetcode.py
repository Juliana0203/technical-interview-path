"""LeetCode 383 (Easy): frecuencias con tabla hash.

Tiempo esperado O(n + m); espacio O(d), con d caracteres distintos.
"""

from collections import Counter


class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        """Comprueba si magazine cubre cada frecuencia requerida."""
        return not (Counter(ransomNote) - Counter(magazine))


if __name__ == "__main__":
    assert Solution().canConstruct("aa", "aab")
    assert not Solution().canConstruct("aa", "ab")
