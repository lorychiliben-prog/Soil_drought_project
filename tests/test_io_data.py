import tempfile
import unittest
from pathlib import Path
from meddroughtpy.io_data import load_weather


class WeatherLoaderTests(unittest.TestCase):
    def read_text(self, text):
        with tempfile.TemporaryDirectory() as temporary:
            path = Path(temporary) / "weather.csv"
            path.write_text(text, encoding="utf-8")
            return load_weather(path)

    def test_sorts_daily_rows_and_preserves_temperature(self):
        result = self.read_text(
            "date,rain_mm,et0_mm,temp_c\n"
            "2024-01-02,0,2,12\n2024-01-01,3,1,11\n"
        )
        self.assertEqual(result["date"].dt.day.tolist(), [1, 2])
        self.assertEqual(result["temp_c"].tolist(), [11, 12])
        self.assertEqual(result.index.tolist(), [0, 1])

    def test_rejects_bad_tables(self):
        cases = [
            "",
            "date,rain_mm,et0_mm\n",
            "date,rain_mm\n2024-01-01,1\n",
            "date,rain_mm,et0_mm\nnot-a-date,1,2\n",
            "date,rain_mm,et0_mm\n2024-01-01,-1,2\n",
            "date,rain_mm,et0_mm\n2024-01-01,1,-2\n",
            "date,rain_mm,et0_mm\n2024-01-01,nan,2\n",
            "date,rain_mm,et0_mm\n2024-01-01,1,inf\n",
            "date,rain_mm,et0_mm\n2024-01-01,1,2\n2024-01-01,2,3\n",
            "date,rain_mm,et0_mm\n2024-01-01,1,2\n2024-01-03,2,3\n",
        ]
        for text in cases:
            with self.subTest(csv=text), self.assertRaises(ValueError):
                self.read_text(text)


if __name__ == "__main__":
    unittest.main()
