from datetime import date
import unittest

from gestational_age import (
    calculate_edd_from_lmp,
    gestational_age_from_edd,
    gestational_age_from_lmp,
)


class TestGestationalAge(unittest.TestCase):
    def test_edd_standard_cycle(self):
        lmp = date(2026, 1, 1)
        self.assertEqual(calculate_edd_from_lmp(lmp), date(2026, 10, 8))

    def test_edd_longer_cycle(self):
        lmp = date(2026, 1, 1)
        self.assertEqual(calculate_edd_from_lmp(lmp, cycle_length=32), date(2026, 10, 12))

    def test_ga_from_lmp(self):
        lmp = date(2026, 1, 1)
        ref = date(2026, 3, 15)  # 73 days = 10w 3d
        self.assertEqual(gestational_age_from_lmp(lmp, reference_date=ref), (10, 3))

    def test_ga_from_edd(self):
        edd = date(2026, 10, 8)
        ref = date(2026, 3, 15)
        self.assertEqual(gestational_age_from_edd(edd, reference_date=ref), (10, 3))


if __name__ == "__main__":
    unittest.main()
