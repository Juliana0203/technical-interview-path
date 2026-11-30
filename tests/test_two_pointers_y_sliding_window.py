import itertools
import runpy
import unittest
from pathlib import Path


TOPIC = Path(__file__).resolve().parents[1] / "python" / "two-pointers-y-sliding-window"
patterns = runpy.run_path(str(TOPIC / "two-pointers-y-sliding-window.py"))
exercises = TOPIC / "ejercicios"
two_sum = runpy.run_path(str(exercises / "two-sum-ii_leetcode.py"))["Solution"]()
unique = runpy.run_path(
    str(exercises / "longest-substring-without-repeating-characters_leetcode.py")
)["Solution"]()
minimum = runpy.run_path(
    str(exercises / "minimum-size-subarray-sum_leetcode.py")
)["Solution"]()
reverse = runpy.run_path(str(exercises / "reverse-string_leetcode.py"))["Solution"]()


class TwoPointersSlidingWindowTests(unittest.TestCase):
    def test_sorted_pairs_against_brute_force(self):
        for size in range(6):
            for values in itertools.combinations_with_replacement(range(-2, 3), size):
                nums = list(values)
                for target in range(-4, 5):
                    exists = any(
                        nums[i] + nums[j] == target
                        for i in range(size)
                        for j in range(i + 1, size)
                    )
                    result = patterns["find_pair_sorted"](nums, target)
                    self.assertEqual(result is not None, exists, (nums, target))
                    if result is not None:
                        left, right = result
                        self.assertLess(left, right)
                        self.assertEqual(nums[left] + nums[right], target)
                        one_based = two_sum.twoSum(nums, target)
                        self.assertLess(one_based[0], one_based[1])
                        self.assertEqual(
                            nums[one_based[0] - 1] + nums[one_based[1] - 1], target
                        )

        with self.assertRaises(ValueError):
            patterns["find_pair_sorted"]([1, 3, 2], 4)
        with self.assertRaises(ValueError):
            two_sum.twoSum([1, 2], 5)

    def test_fixed_window_against_brute_force(self):
        for size in range(1, 6):
            for values in itertools.product((-2, 0, 3), repeat=size):
                nums = list(values)
                for k in range(1, size + 1):
                    expected = max(sum(nums[start:start + k]) for start in range(size - k + 1))
                    self.assertEqual(patterns["max_fixed_window_sum"](nums, k), expected)
        for nums, k in (([], 1), ([1], 0), ([1], 2)):
            with self.assertRaises(ValueError):
                patterns["max_fixed_window_sum"](nums, k)

    def test_minimum_window_against_brute_force(self):
        for size in range(6):
            for values in itertools.product((1, 2, 3), repeat=size):
                nums = list(values)
                for target in range(1, 9):
                    lengths = [
                        end - start
                        for start in range(size)
                        for end in range(start + 1, size + 1)
                        if sum(nums[start:end]) >= target
                    ]
                    expected = min(lengths, default=0)
                    self.assertEqual(patterns["min_subarray_length"](nums, target), expected)
                    self.assertEqual(minimum.minSubArrayLen(target, nums), expected)
        for nums, target in (([1], 0), ([1, 0], 1), ([1, -1, 3], 3)):
            with self.assertRaises(ValueError):
                patterns["min_subarray_length"](nums, target)
            with self.assertRaises(ValueError):
                minimum.minSubArrayLen(target, nums)

    def test_unique_substring_against_brute_force(self):
        for size in range(7):
            for chars in itertools.product("abá", repeat=size):
                text = "".join(chars)
                expected = max(
                    (end - start
                     for start in range(size + 1)
                     for end in range(start, size + 1)
                     if len(set(text[start:end])) == end - start),
                    default=0,
                )
                self.assertEqual(patterns["longest_unique_substring_length"](text), expected)
                self.assertEqual(unique.lengthOfLongestSubstring(text), expected)

    def test_reverse_mutates_original_list(self):
        for values in ([], [1], [1, 2], [1, 2, 3]):
            actual = values.copy()
            self.assertIsNone(patterns["reverse_in_place"](actual))
            self.assertEqual(actual, values[::-1])
        letters = list("abcde")
        self.assertIsNone(reverse.reverseString(letters))
        self.assertEqual(letters, list("edcba"))


if __name__ == "__main__":
    unittest.main()
