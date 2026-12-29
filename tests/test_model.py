import unittest
import pandas as pd
from meddroughtpy.analysis import count_dry_days
from meddroughtpy.model import simulate_soil_water, update_soil_water


def three_days():
    return pd.DataFrame({
        "date": pd.date_range("2024-01-01", periods=3),
        "rain_mm": [10.0, 0.0, 130.0],
        "et0_mm": [8.0, 60.0, 5.0],
    })


class WaterModelTests(unittest.TestCase):
    def test_hand_calculated_cases(self):
        cases = [
            ((50, 10, 8, 100), (52, 8, 0)),
            ((5, 0, 12, 100), (0, 5, 0)),
            ((90, 30, 10, 100), (100, 10, 10)),
            ((0, 0, 0, 100), (0, 0, 0)),
        ]
        for arguments, expected in cases:
            with self.subTest(arguments=arguments):
                self.assertEqual(update_soil_water(*arguments), expected)

    def test_water_is_conserved(self):
        for storage, rain, demand in [(12.7, 4.3, 1.8), (90, 30, 10), (5, 0, 12)]:
            new, actual, overflow = update_soil_water(storage, rain, demand, 100)
            self.assertAlmostEqual(storage + rain, new + actual + overflow)
            self.assertGreaterEqual(new, 0)
            self.assertLessEqual(new, 100)
            self.assertLessEqual(actual, demand)
            self.assertGreaterEqual(overflow, 0)

    def test_rejects_invalid_water_inputs(self):
        cases = [
            (0, 0, 0, 0), (-1, 0, 0, 100), (101, 0, 0, 100),
            (50, -1, 0, 100), (50, 0, -1, 100),
            (float("nan"), 0, 0, 100), (50, float("inf"), 0, 100),
            (True, 0, 0, 100),
        ]
        for arguments in cases:
            with self.subTest(arguments=arguments), self.assertRaises(ValueError):
                update_soil_water(*arguments)

    def test_three_day_trace_and_input_immutability(self):
        weather = three_days()
        original = weather.copy(deep=True)
        result = simulate_soil_water(weather, 100, 50)
        self.assertEqual(result["soil_water_mm"].tolist(), [52, 0, 100])
        self.assertEqual(result["actual_et_mm"].tolist(), [8, 52, 5])
        self.assertEqual(result["overflow_mm"].tolist(), [0, 0, 25])
        self.assertEqual(count_dry_days(result), 1)
        pd.testing.assert_frame_equal(weather, original)

    def test_dry_threshold_is_strict(self):
        weather = pd.DataFrame({
            "date": pd.date_range("2024-01-01", periods=2),
            "rain_mm": [0.0, 0.0], "et0_mm": [1.0, 0.1],
        })
        result = simulate_soil_water(weather, 100, 31)
        self.assertEqual(result["dry_flag"].tolist(), [False, True])


if __name__ == "__main__":
    unittest.main()
