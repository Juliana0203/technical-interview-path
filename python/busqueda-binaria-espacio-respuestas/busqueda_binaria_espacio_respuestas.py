"""Búsqueda binaria en respuestas y límites de inserción en Python."""

from collections.abc import Callable, Sequence


def first_true(
    low: int, high: int, feasible: Callable[[int], bool]
) -> int | None:
    """Busca el primer entero factible. Tiempo: O(log R); espacio: O(1)."""
    if low > high:
        raise ValueError("El límite inferior supera al límite superior.")
    if not feasible(high):
        return None

    while low < high:
        middle = (low + high) // 2
        if feasible(middle):
            high = middle
        else:
            low = middle + 1
    return low


def lower_bound(values: Sequence[int], target: int) -> int:
    """Devuelve el primer índice con valor >= target. Tiempo: O(log n)."""
    low, high = 0, len(values)
    while low < high:
        middle = (low + high) // 2
        if values[middle] < target:
            low = middle + 1
        else:
            high = middle
    return low


def upper_bound(values: Sequence[int], target: int) -> int:
    """Devuelve el primer índice con valor > target. Tiempo: O(log n)."""
    low, high = 0, len(values)
    while low < high:
        middle = (low + high) // 2
        if values[middle] <= target:
            low = middle + 1
        else:
            high = middle
    return low


def min_eating_speed(piles: Sequence[int], hours: int) -> int:
    """Calcula la velocidad mínima. Tiempo: O(n log(max(piles))); espacio: O(1)."""
    if hours <= 0:
        raise ValueError("Las horas deben ser positivas.")
    if any(pile <= 0 for pile in piles):
        raise ValueError("Cada pila debe contener una cantidad positiva.")
    if not piles:
        return 0
    if hours < len(piles):
        raise ValueError("No hay suficientes horas para procesar cada pila.")

    def feasible(speed: int) -> bool:
        used_hours = 0
        for pile in piles:
            used_hours += (pile + speed - 1) // speed
            if used_hours > hours:
                return False
        return True

    result = first_true(1, max(piles), feasible)
    if result is None:
        raise ValueError("No existe una velocidad factible.")
    return result


def min_ship_capacity(weights: Sequence[int], days: int) -> int:
    """Busca capacidad mínima de envío. Tiempo: O(n log(sum(weights))); espacio: O(1)."""
    if days <= 0:
        raise ValueError("Los días deben ser positivos.")
    if any(weight <= 0 for weight in weights):
        raise ValueError("Cada peso debe ser positivo.")
    if not weights:
        return 0

    def feasible(capacity: int) -> bool:
        days_used = 1
        load = 0
        for weight in weights:
            if load + weight > capacity:
                days_used += 1
                load = 0
            load += weight
            if days_used > days:
                return False
        return True

    result = first_true(max(weights), sum(weights), feasible)
    if result is None:
        raise ValueError("No existe una capacidad factible.")
    return result


def min_days_for_bouquets(
    bloom_days: Sequence[int], bouquets: int, flowers_per_bouquet: int
) -> int:
    """Busca el día mínimo para ramos. Tiempo: O(n log D); espacio: O(1)."""
    if bouquets <= 0 or flowers_per_bouquet <= 0:
        raise ValueError("La cantidad de ramos y flores debe ser positiva.")
    if any(day < 0 for day in bloom_days):
        raise ValueError("Los días de floración no pueden ser negativos.")
    if bouquets * flowers_per_bouquet > len(bloom_days):
        return -1

    def feasible(day: int) -> bool:
        made = 0
        consecutive = 0
        for bloom_day in bloom_days:
            if bloom_day <= day:
                consecutive += 1
                if consecutive == flowers_per_bouquet:
                    made += 1
                    consecutive = 0
                    if made >= bouquets:
                        return True
            else:
                consecutive = 0
        return False

    result = first_true(min(bloom_days), max(bloom_days), feasible)
    return -1 if result is None else result


if __name__ == "__main__":
    from bisect import bisect_left, bisect_right

    sorted_values = [1, 2, 2, 2, 5]
    assert lower_bound(sorted_values, 2) == bisect_left(sorted_values, 2) == 1
    assert upper_bound(sorted_values, 2) == bisect_right(sorted_values, 2) == 4
    assert first_true(1, 10, lambda value: value >= 6) == 6
    assert min_eating_speed([3, 6, 7, 11], 8) == 4
    assert min_ship_capacity([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 5) == 15
    assert min_days_for_bouquets([1, 10, 3, 10, 2], 3, 1) == 3
    print("Búsqueda binaria en respuestas y bisect: OK")
