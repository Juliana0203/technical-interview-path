"""Operaciones y patrones de manipulación de bits en Python.

Las operaciones sobre enteros de Python escalan con el tamaño del entero.
"""


def _validate_bit_index(index: int) -> None:
    """Valida un índice de bit en O(1) tiempo y O(1) espacio."""
    if type(index) is not int:
        raise TypeError("El índice del bit debe ser un entero.")
    if index < 0:
        raise ValueError("El índice del bit no puede ser negativo.")


def get_bit(value: int, index: int) -> int:
    """Devuelve el bit en `index`.

    Tiempo: O(B). Espacio: O(B) por los enteros temporales.
    """
    _validate_bit_index(index)
    if type(value) is not int:
        raise TypeError("El valor debe ser un entero.")
    return (value >> index) & 1


def set_bit(value: int, index: int) -> int:
    """Devuelve `value` con el bit `index` establecido.

    Tiempo y espacio: O(B + I), con I el tamaño de la máscara.
    """
    _validate_bit_index(index)
    if type(value) is not int:
        raise TypeError("El valor debe ser un entero.")
    return value | (1 << index)


def clear_bit(value: int, index: int) -> int:
    """Devuelve `value` con el bit `index` limpiado.

    Tiempo y espacio: O(B + I), con I el tamaño de la máscara.
    """
    _validate_bit_index(index)
    if type(value) is not int:
        raise TypeError("El valor debe ser un entero.")
    return value & ~(1 << index)


def toggle_bit(value: int, index: int) -> int:
    """Devuelve `value` con el bit `index` alternado.

    Tiempo y espacio: O(B + I), con I el tamaño de la máscara.
    """
    _validate_bit_index(index)
    if type(value) is not int:
        raise TypeError("El valor debe ser un entero.")
    return value ^ (1 << index)


def is_power_of_two(value: int) -> bool:
    """Indica si `value` es una potencia positiva de dos.

    Tiempo: O(B). Espacio: O(B) por los enteros temporales.
    """
    if type(value) is not int:
        raise TypeError("El valor debe ser un entero.")
    return value > 0 and (value & (value - 1)) == 0


def count_set_bits(value: int) -> int:
    """Cuenta los bits activos de un entero no negativo con Kernighan.

    Tiempo: O(P * B), peor caso O(B²), con P bits activos y B dígitos internos.
    Espacio: O(B) para los enteros temporales.
    """
    if type(value) is not int:
        raise TypeError("El valor debe ser un entero.")
    if value < 0:
        raise ValueError("El valor debe ser no negativo.")

    count = 0
    while value:
        value &= value - 1
        count += 1
    return count


def to_unsigned(value: int, width: int) -> int:
    """Devuelve la representación sin signo de `value` en `width` bits.

    Tiempo: O(B + width). Espacio: O(B + width) para el resultado.
    """
    if type(value) is not int:
        raise TypeError("El valor debe ser un entero.")
    if type(width) is not int:
        raise TypeError("El ancho debe ser un entero.")
    if width <= 0:
        raise ValueError("El ancho debe ser positivo.")
    return value & ((1 << width) - 1)


def reverse_bits(value: int, width: int) -> int:
    """Invierte los `width` bits de un entero sin signo que cabe en ese ancho.

    Tiempo: O(width * B), donde B es el tamaño de los enteros procesados.
    Espacio: O(B) para los enteros temporales.
    """
    if type(value) is not int:
        raise TypeError("El valor debe ser un entero.")
    if type(width) is not int:
        raise TypeError("El ancho debe ser un entero.")
    if width <= 0:
        raise ValueError("El ancho debe ser positivo.")
    if value < 0 or value >= (1 << width):
        raise ValueError("El valor debe caber en el ancho indicado.")

    reversed_value = 0
    for _ in range(width):
        reversed_value = (reversed_value << 1) | (value & 1)
        value >>= 1
    return reversed_value


def main() -> None:
    """Ejecuta comprobaciones locales de las operaciones."""
    assert get_bit(0b1010, 1) == 1
    assert get_bit(0b1010, 0) == 0
    assert set_bit(0b1000, 1) == 0b1010
    assert clear_bit(0b1010, 1) == 0b1000
    assert toggle_bit(0b1010, 0) == 0b1011
    assert is_power_of_two(1024)
    assert not is_power_of_two(0)
    assert not is_power_of_two(-8)
    assert count_set_bits(0b101101) == 4
    assert count_set_bits(0) == 0
    assert to_unsigned(-1, 8) == 0b11111111
    assert reverse_bits(0b00000010, 8) == 0b01000000

    for operation in (
        lambda: get_bit(1, -1),
        lambda: count_set_bits(-1),
        lambda: to_unsigned(1, 0),
        lambda: reverse_bits(256, 8),
    ):
        try:
            operation()
        except ValueError:
            continue
        raise AssertionError("Se esperaba ValueError.")

    print("Pruebas locales de manipulación de bits: OK")


if __name__ == "__main__":
    main()
