"""LeetCode 150 (Medium): evaluar operadores con una pila.

Tiempo O(n), espacio O(n), suponiendo operaciones aritméticas de tamaño fijo.
"""


class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        """Evalúa una expresión válida con división truncada hacia cero."""
        stack: list[int] = []
        for token in tokens:
            if token not in {"+", "-", "*", "/"}:
                stack.append(int(token))
                continue
            right = stack.pop()
            left = stack.pop()
            if token == "+":
                result = left + right
            elif token == "-":
                result = left - right
            elif token == "*":
                result = left * right
            else:
                quotient = abs(left) // abs(right)
                result = -quotient if (left < 0) != (right < 0) else quotient
            stack.append(result)
        if len(stack) != 1:
            raise ValueError("Expresión inválida")
        return stack[0]


if __name__ == "__main__":
    assert Solution().evalRPN(["2", "1", "+", "3", "*"]) == 9
    assert Solution().evalRPN(["-7", "3", "/"]) == -2
