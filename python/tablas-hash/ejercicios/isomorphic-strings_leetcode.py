"""LeetCode 205 (Easy): correspondencia bidireccional con diccionarios.

Tiempo esperado O(n); espacio O(d), con d caracteres distintos.
"""


class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        """Comprueba que cada carácter corresponda a uno único y viceversa."""
        if len(s) != len(t):
            return False
        forward: dict[str, str] = {}
        backward: dict[str, str] = {}
        for a, b in zip(s, t):
            if (a in forward and forward[a] != b) or (b in backward and backward[b] != a):
                return False
            forward[a] = b
            backward[b] = a
        return True


if __name__ == "__main__":
    assert Solution().isIsomorphic("egg", "add")
    assert not Solution().isIsomorphic("foo", "bar")
    assert not Solution().isIsomorphic("ab", "aa")
