"""LeetCode 49 (Medium): agrupar por frecuencia de letras.

Con alfabeto inglés fijo, tiempo O(n + total de caracteres), espacio O(n).
El espacio cuenta las referencias en los grupos, sin copiar las cadenas.
"""


class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        """Agrupa cadenas minúsculas del alfabeto inglés según su frecuencia."""
        groups: dict[tuple[int, ...], list[str]] = {}
        for text in strs:
            counts = [0] * 26
            for char in text:
                counts[ord(char) - ord("a")] += 1
            groups.setdefault(tuple(counts), []).append(text)
        return list(groups.values())


if __name__ == "__main__":
    result = Solution().groupAnagrams(["eat", "tea", "tan", "ate", "nat", "bat"])
    assert {tuple(sorted(group)) for group in result} == {
        ("ate", "eat", "tea"), ("nat", "tan"), ("bat",)
    }
