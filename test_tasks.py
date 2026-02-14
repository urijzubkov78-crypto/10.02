import unittest

from task2_odd_numbers import odd_numbers_in_range
from task3_sum_digits_lt5 import sum_digits_less_than_five
from task4_alternating_sum import alternating_series_sum


class TasksTests(unittest.TestCase):
    def test_task2_basic(self):
        self.assertEqual(odd_numbers_in_range(3, 12), [3, 5, 7, 9, 11])

    def test_task2_negative(self):
        self.assertEqual(odd_numbers_in_range(-4, 3), [-3, -1, 1, 3])

    def test_task3_basic(self):
        self.assertEqual(sum_digits_less_than_five(90817234), 10)

    def test_task3_no_small_digits(self):
        self.assertEqual(sum_digits_less_than_five(9998), 0)

    def test_task4_even(self):
        self.assertEqual(alternating_series_sum(8), -4)

    def test_task4_odd(self):
        self.assertEqual(alternating_series_sum(9), 5)


if __name__ == "__main__":
    unittest.main()
