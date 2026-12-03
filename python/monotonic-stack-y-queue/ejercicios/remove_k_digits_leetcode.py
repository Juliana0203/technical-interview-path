"""LeetCode 402 - Remove K Digits (Medium).

Pila creciente voraz: elimina cifras mayores antes de una cifra menor.
Tiempo O(n); espacio auxiliar O(n), incluyendo la cadena de salida.
"""


class Solution:
    def removeKdigits(self, num: str, k: int) -> str:
        """Devuelve el menor número tras eliminar exactamente k dígitos."""
        if not num or any(char < "0" or char > "9" for char in num):
            raise ValueError("num debe contener únicamente dígitos ASCII.")
        if k < 0 or k > len(num):
            raise ValueError("k debe estar entre 0 y la longitud de num.")
        stack: list[str] = []
        for digit in num:
            while k and stack and stack[-1] > digit:
                stack.pop()
                k -= 1
            stack.append(digit)
        if k:
            del stack[-k:]
        return "".join(stack).lstrip("0") or "0"


if __name__ == "__main__":
    assert Solution().removeKdigits("1432219", 3) == "1219"
    assert Solution().removeKdigits("10200", 1) == "200"
