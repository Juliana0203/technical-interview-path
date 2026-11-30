"""Implementaciones de Two Pointers y Sliding Window en Python."""


def reverse_in_place(values: list[int]) -> None:
    """Invierte la lista original. Tiempo: O(n); espacio auxiliar: O(1)."""
    left = 0
    right = len(values) - 1
    while left < right:
        values[left], values[right] = values[right], values[left]
        left += 1
        right -= 1


def find_pair_sorted(nums: list[int], target: int) -> tuple[int, int] | None:
    """Devuelve índices distintos en base cero, o None si no existe una pareja.

    Requiere orden no decreciente. Tiempo: O(n); espacio auxiliar: O(1).
    """
    for index in range(1, len(nums)):
        if nums[index] < nums[index - 1]:
            raise ValueError("La lista debe estar ordenada de forma no decreciente.")

    left = 0
    right = len(nums) - 1
    while left < right:
        total = nums[left] + nums[right]
        if total == target:
            return (left, right)
        if total < target:
            left += 1
        else:
            right -= 1
    return None


def max_fixed_window_sum(nums: list[int], k: int) -> int:
    """Devuelve la suma máxima de una ventana de k elementos.

    Requiere 1 <= k <= len(nums). Tiempo: O(n); espacio auxiliar: O(1).
    """
    if not 1 <= k <= len(nums):
        raise ValueError("El tamaño de la ventana debe estar entre 1 y len(nums).")

    window_sum = 0
    for index in range(k):
        window_sum += nums[index]
    best = window_sum

    for right in range(k, len(nums)):
        window_sum += nums[right] - nums[right - k]
        best = max(best, window_sum)
    return best


def min_subarray_length(nums: list[int], target: int) -> int:
    """Devuelve la menor longitud cuya suma alcanza target, o 0 si no existe.

    Requiere target y elementos positivos. Tiempo: O(n); espacio auxiliar: O(1).
    """
    if target <= 0:
        raise ValueError("El objetivo debe ser positivo.")
    if any(value <= 0 for value in nums):
        raise ValueError("Todos los elementos deben ser positivos.")

    left = 0
    window_sum = 0
    best = len(nums) + 1
    for right, value in enumerate(nums):
        window_sum += value
        while window_sum >= target:
            best = min(best, right - left + 1)
            window_sum -= nums[left]
            left += 1
    return 0 if best == len(nums) + 1 else best


def longest_unique_substring_length(text: str) -> int:
    """Devuelve la longitud máxima sin caracteres repetidos.

    Tiempo: O(n) esperado, O(n²) con colisiones patológicas;
    espacio auxiliar: O(d), con d caracteres distintos en la entrada.
    """
    last_seen: dict[str, int] = {}
    left = 0
    best = 0
    for right, char in enumerate(text):
        if char in last_seen:
            left = max(left, last_seen[char] + 1)
        last_seen[char] = right
        best = max(best, right - left + 1)
    return best


def main() -> None:
    """Ejecuta comprobaciones locales de los patrones."""
    values = [1, 2, 3, 4]
    reverse_in_place(values)
    assert values == [4, 3, 2, 1]
    assert find_pair_sorted([1, 2, 4, 7], 6) == (1, 2)
    assert find_pair_sorted([1], 2) is None
    assert max_fixed_window_sum([-5, -2, -3], 2) == -5
    assert min_subarray_length([2, 3, 1, 2, 4, 3], 7) == 2
    assert min_subarray_length([], 1) == 0
    assert longest_unique_substring_length("abba") == 2
    assert longest_unique_substring_length("") == 0

    for operation in (
        lambda: find_pair_sorted([2, 1], 3),
        lambda: max_fixed_window_sum([], 1),
        lambda: max_fixed_window_sum([1], 0),
        lambda: min_subarray_length([1, -1, 3], 3),
        lambda: min_subarray_length([1], 0),
    ):
        try:
            operation()
        except ValueError:
            continue
        raise AssertionError("Se esperaba ValueError.")

    print("Pruebas locales de Two Pointers y Sliding Window: OK")


if __name__ == "__main__":
    main()
