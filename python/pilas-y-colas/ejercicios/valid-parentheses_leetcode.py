"""LeetCode 20 (Easy): pila para emparejar delimitadores.

Tiempo O(n); espacio O(n).
"""


class Solution:
    def isValid(self, s: str) -> bool:
        """Comprueba que los delimitadores estén balanceados."""
        pairs = {")": "(", "]": "[", "}": "{"}
        stack: list[str] = []
        for char in s:
            if char in "([{":
                stack.append(char)
            elif char not in pairs or not stack or stack.pop() != pairs[char]:
                return False
        return not stack


if __name__ == "__main__":
    assert Solution().isValid("([])")
    assert not Solution().isValid("([)]")
    assert Solution().isValid("")
