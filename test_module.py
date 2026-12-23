import unittest
from mean_var_std import calculate


class UnitTests(unittest.TestCase):

    def test_calculate(self):
        actual = calculate([0, 1, 2, 3, 4, 5, 6, 7, 8])

        self.assertEqual(actual["mean"][0], [3.0, 4.0, 5.0])
        self.assertEqual(actual["mean"][1], [1.0, 4.0, 7.0])
        self.assertEqual(actual["mean"][2], 4.0)

    def test_invalid_input(self):
        with self.assertRaises(ValueError):
            calculate([1, 2, 3])


if __name__ == "__main__":
    unittest.main()