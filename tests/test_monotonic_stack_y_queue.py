import itertools
import runpy
from pathlib import Path

import pytest


TOPIC = Path(__file__).resolve().parents[1] / "python" / "monotonic-stack-y-queue"
implementation = runpy.run_path(str(TOPIC / "monotonic_stack_y_queue.py"))
exercises = TOPIC / "ejercicios"
next_greater = runpy.run_path(str(exercises / "next_greater_element_i_leetcode.py"))[
    "Solution"
]()
temperatures = runpy.run_path(str(exercises / "daily_temperatures_leetcode.py"))[
    "Solution"
]()
remove_digits = runpy.run_path(str(exercises / "remove_k_digits_leetcode.py"))[
    "Solution"
]()
longest_window = runpy.run_path(
    str(
        exercises
        / "longest_continuous_subarray_with_absolute_diff_less_than_or_equal_to_limit_leetcode.py"
    )
)["Solution"]()


def test_next_greater_and_temperatures_against_direct_search():
    for size in range(7):
        for values in itertools.product((-1, 0, 1), repeat=size):
            expected_values = [
                next((v for v in values[i + 1 :] if v > value), None)
                for i, value in enumerate(values)
            ]
            expected_days = [
                next((j - i for j in range(i + 1, size) if values[j] > value), 0)
                for i, value in enumerate(values)
            ]
            assert implementation["next_greater_values"](values) == expected_values
            assert implementation["daily_temperatures"](values) == expected_days
            assert temperatures.dailyTemperatures(list(values)) == expected_days


def test_sliding_max_against_direct_max_and_invalid_k():
    for size in range(1, 7):
        for values in itertools.product((-1, 0, 1), repeat=size):
            for k in range(1, size + 1):
                expected = [max(values[i : i + k]) for i in range(size - k + 1)]
                assert implementation["sliding_window_max"](values, k) == expected
    for values, k in (([], 1), ([1], 0), ([1], 2), ([1], -1)):
        with pytest.raises(ValueError):
            implementation["sliding_window_max"](values, k)


def test_next_greater_leetcode():
    assert next_greater.nextGreaterElement([4, 1, 2], [1, 3, 4, 2]) == [-1, 3, -1]
    assert next_greater.nextGreaterElement([], []) == []
    assert next_greater.nextGreaterElement([2, 4], [1, 2, 3, 4]) == [3, -1]


def test_remove_k_digits_against_all_subsequences():
    for size in range(1, 6):
        for digits in itertools.product("012", repeat=size):
            number = "".join(digits)
            for k in range(size + 1):
                candidates = (
                    "".join(number[i] for i in indices).lstrip("0") or "0"
                    for indices in itertools.combinations(range(size), size - k)
                )
                expected = min(candidates, key=lambda value: (len(value), value))
                assert remove_digits.removeKdigits(number, k) == expected
    for number, k in (("", 0), ("12x", 1), ("123", -1), ("123", 4)):
        with pytest.raises(ValueError):
            remove_digits.removeKdigits(number, k)


def test_longest_window_against_brute_force():
    for size in range(7):
        for values in itertools.product((-1, 0, 1), repeat=size):
            for limit in range(3):
                expected = max(
                    (
                        right - left
                        for left in range(size)
                        for right in range(left + 1, size + 1)
                        if max(values[left:right]) - min(values[left:right]) <= limit
                    ),
                    default=0,
                )
                assert longest_window.longestSubarray(list(values), limit) == expected
    with pytest.raises(ValueError):
        longest_window.longestSubarray([1], -1)
