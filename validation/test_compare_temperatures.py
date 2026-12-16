import math
import tempfile
import unittest
from pathlib import Path

from compare_temperatures import metrics, read_pairs, summarize


class TemperatureComparisonTests(unittest.TestCase):
    def test_synthetic_fixture(self):
        rows = read_pairs(Path(__file__).with_name("example_pairs.csv"))
        result = summarize(rows)
        self.assertAlmostEqual(result["overall"]["mae_c"], 1.4)
        self.assertAlmostEqual(result["overall"]["rmse_c"], math.sqrt(11 / 5))
        self.assertAlmostEqual(result["overall"]["r2"], 1 - 11 / 104)
        self.assertEqual(result["overall"]["samples"], 5)
        self.assertEqual(result["by_depth_m"]["[0.0, 0.2]"]["samples"], 2)

    def test_constant_measurements_leave_r2_undefined(self):
        self.assertIsNone(metrics([(0, 0, 10, 11), (1, 0, 10, 11)])["r2"])

    def test_nonfinite_or_missing_data_is_not_silently_discarded(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "bad.csv"
            for value in ("NaN", "inf", ""):
                with self.subTest(value=value):
                    path.write_text(f"time,depth,experimental_T,predicted_T\n0,0.1,10,{value}\n")
                    with self.assertRaisesRegex(ValueError, "CSV line 2"):
                        read_pairs(path)
            path.write_text("time,depth,experimental_T\n0,0.1,10\n")
            with self.assertRaisesRegex(ValueError, "CSV must contain"):
                read_pairs(path)


if __name__ == "__main__":
    unittest.main()
