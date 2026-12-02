import itertools
import math
import runpy
from bisect import bisect_left, bisect_right
from pathlib import Path

import pytest


ROOT = Path(__file__).resolve().parents[1]
TOPIC = ROOT / "python" / "busqueda-binaria-espacio-respuestas"
implementation = runpy.run_path(
    str(TOPIC / "busqueda_binaria_espacio_respuestas.py")
)
exercises = TOPIC / "ejercicios"
SqrtSolution = runpy.run_path(str(exercises / "sqrt_x_leetcode.py"))["Solution"]
KokoSolution = runpy.run_path(
    str(exercises / "koko_eating_bananas_leetcode.py")
)["Solution"]
ShippingSolution = runpy.run_path(
    str(exercises / "capacity_to_ship_packages_within_d_days_leetcode.py")
)["Solution"]
BouquetSolution = runpy.run_path(
    str(exercises / "minimum_number_of_days_to_make_m_bouquets_leetcode.py")
)["Solution"]


def test_first_true_finds_the_boundary_or_reports_no_solution():
    first_true = implementation["first_true"]
    for low, high in ((-5, 5), (0, 0), (3, 12)):
        for threshold in range(low - 1, high + 2):
            expected = max(low, threshold) if threshold <= high else None
            assert first_true(low, high, lambda value: value >= threshold) == expected

    with pytest.raises(ValueError):
        first_true(2, 1, lambda _: True)


def test_lower_and_upper_bounds_match_python_bisect_with_duplicates():
    lower_bound = implementation["lower_bound"]
    upper_bound = implementation["upper_bound"]
    for size in range(7):
        for values in itertools.combinations_with_replacement(range(-2, 3), size):
            for target in range(-3, 4):
                assert lower_bound(values, target) == bisect_left(values, target)
                assert upper_bound(values, target) == bisect_right(values, target)


def test_koko_speed_and_leetcode_solution_match_brute_force():
    min_eating_speed = implementation["min_eating_speed"]
    solution = KokoSolution()
    for size in range(1, 5):
        for piles in itertools.product(range(1, 5), repeat=size):
            for hours in range(size, 2 * size + 3):
                expected = next(
                    speed
                    for speed in range(1, max(piles) + 1)
                    if sum((pile + speed - 1) // speed for pile in piles) <= hours
                )
                assert min_eating_speed(piles, hours) == expected
                assert solution.minEatingSpeed(list(piles), hours) == expected


def test_shipping_capacity_and_leetcode_solution_match_brute_force():
    min_ship_capacity = implementation["min_ship_capacity"]
    solution = ShippingSolution()
    for size in range(1, 6):
        for weights in itertools.product(range(1, 4), repeat=size):
            for days in range(1, size + 2):
                def days_needed(capacity):
                    count, load = 1, 0
                    for weight in weights:
                        if load + weight > capacity:
                            count += 1
                            load = 0
                        load += weight
                    return count

                expected = next(
                    capacity
                    for capacity in range(max(weights), sum(weights) + 1)
                    if days_needed(capacity) <= days
                )
                assert min_ship_capacity(weights, days) == expected
                assert solution.shipWithinDays(list(weights), days) == expected


def test_bouquet_day_and_leetcode_solution_match_direct_counting():
    min_days = implementation["min_days_for_bouquets"]
    solution = BouquetSolution()
    for size in range(6):
        for bloom_days in itertools.product(range(1, 4), repeat=size):
            for bouquets in range(1, 4):
                for flowers_per_bouquet in range(1, 4):
                    if bouquets * flowers_per_bouquet > size:
                        expected = -1
                    else:
                        expected = -1
                        for day in range(1, 4):
                            made = consecutive = 0
                            for bloom_day in bloom_days:
                                if bloom_day <= day:
                                    consecutive += 1
                                    if consecutive == flowers_per_bouquet:
                                        made += 1
                                        consecutive = 0
                                else:
                                    consecutive = 0
                            if made >= bouquets:
                                expected = day
                                break
                    assert (
                        min_days(bloom_days, bouquets, flowers_per_bouquet)
                        == expected
                    )
                    assert (
                        solution.minDays(
                            list(bloom_days), bouquets, flowers_per_bouquet
                        )
                        == expected
                    )


def test_empty_inputs_and_invalid_constraints_are_explicit():
    assert implementation["min_eating_speed"]([], 1) == 0
    assert implementation["min_ship_capacity"]([], 1) == 0
    assert implementation["min_days_for_bouquets"]([], 1, 1) == -1
    assert KokoSolution().minEatingSpeed([], 1) == 0
    assert ShippingSolution().shipWithinDays([], 1) == 0
    assert BouquetSolution().minDays([], 1, 1) == -1

    with pytest.raises(ValueError):
        implementation["min_eating_speed"]([1, 2], 1)
    with pytest.raises(ValueError):
        implementation["min_eating_speed"]([0], 1)
    with pytest.raises(ValueError):
        implementation["min_ship_capacity"]([2, -1], 2)
    with pytest.raises(ValueError):
        implementation["min_days_for_bouquets"]([1], 0, 1)
    with pytest.raises(ValueError):
        implementation["min_days_for_bouquets"]([-1], 1, 1)


def test_sqrt_x_matches_integer_square_root_at_boundaries():
    solution = SqrtSolution()
    for value in range(1001):
        assert solution.mySqrt(value) == math.isqrt(value)
    assert solution.mySqrt(2**31 - 1) == math.isqrt(2**31 - 1)
    with pytest.raises(ValueError):
        solution.mySqrt(-1)
