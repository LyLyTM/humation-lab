import unittest
from fractions import Fraction

from humation_lab import (
    REDUCTIONS,
    concentrated_toy,
    exact_integer_counts,
    implied_treatment_remaining,
    min_integer_counts,
    poisson_cv_ratio,
    poisson_sd_ratio,
    remaining,
    remaining_ratio,
    rounding_remaining_interval,
    severity_toy,
    sign_test_tail,
)


class TestHumation(unittest.TestCase):
    def test_remaining(self):
        self.assertEqual(remaining(REDUCTIONS[0]), Fraction(21, 100))
        self.assertEqual(remaining(REDUCTIONS[1]), Fraction(39, 100))

    def test_remaining_ratio(self):
        # Nghiên cứu 2 còn lại gấp 13/7 lần nghiên cứu 1.
        self.assertEqual(remaining_ratio(), Fraction(13, 7))

    def test_rounding_intervals(self):
        lo, hi = rounding_remaining_interval(79)
        self.assertEqual((lo, hi), (Fraction(41, 200), Fraction(43, 200)))
        lo, hi = rounding_remaining_interval(61)
        self.assertEqual((lo, hi), (Fraction(77, 200), Fraction(79, 200)))

    def test_min_integer_counts(self):
        # 14 -> 3 giảm 78,57% làm tròn 79%; 18 -> 7 giảm 61,11% -> 61%.
        self.assertEqual(min_integer_counts(79), (14, 3))
        self.assertEqual(min_integer_counts(61), (18, 7))

    def test_exact_integer_counts(self):
        self.assertEqual(exact_integer_counts(REDUCTIONS[0]), (100, 21))
        self.assertEqual(exact_integer_counts(REDUCTIONS[1]), (100, 39))

    def test_sign_test(self):
        self.assertEqual(sign_test_tail(20, 20), Fraction(1, 1048576))
        self.assertEqual(sign_test_tail(20, 15), Fraction(21700, 1048576))
        self.assertEqual(sign_test_tail(10, 10), Fraction(1, 1024))
        self.assertEqual(sign_test_tail(10, 8), Fraction(56, 1024))

    def test_poisson_variation(self):
        self.assertAlmostEqual(poisson_sd_ratio(Fraction(21, 100)),
                               0.4583, places=4)
        self.assertAlmostEqual(poisson_cv_ratio(Fraction(21, 100)),
                               2.1822, places=4)
        self.assertAlmostEqual(poisson_sd_ratio(Fraction(39, 100)),
                               0.6245, places=4)
        self.assertAlmostEqual(poisson_cv_ratio(Fraction(39, 100)),
                               1.6013, places=4)

    def test_learning_confound(self):
        # Học việc tự giảm một nửa thì hệ thống chỉ cần còn 42%/78%.
        self.assertEqual(
            implied_treatment_remaining(Fraction(21, 100), Fraction(1, 2)),
            Fraction(21, 50))
        self.assertEqual(
            implied_treatment_remaining(Fraction(39, 100), Fraction(1, 2)),
            Fraction(39, 50))
        # Học việc giải thích toàn bộ nghiên cứu 2.
        self.assertEqual(
            implied_treatment_remaining(Fraction(39, 100), Fraction(39, 100)),
            Fraction(1))

    def test_concentrated_toy(self):
        baseline, treatment = concentrated_toy()
        self.assertEqual(Fraction(baseline - treatment, baseline),
                         Fraction(79, 100))

    def test_severity_toy(self):
        baseline, treatment = severity_toy()
        self.assertGreater(treatment, baseline)


if __name__ == "__main__":
    unittest.main()
