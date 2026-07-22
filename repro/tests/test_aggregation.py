import importlib.util, unittest
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "src" / "verify_aggregation.py"
spec = importlib.util.spec_from_file_location("verify_aggregation", path)
module = importlib.util.module_from_spec(spec)
assert spec.loader is not None
spec.loader.exec_module(module)

class AggregationTests(unittest.TestCase):
    def test_all_six_certificates(self):
        self.assertEqual(module.check_gamma_graph_dimension()["patterns_checked"], 32)
        self.assertGreater(module.check_proper_lower_bound()["expected_cutoff_loss"], 1 / 64)
        self.assertGreater(module.check_finite_interpolating_lower_bound()["forced_error_fraction"], .9)
        self.assertGreaterEqual(module.check_infinite_class_impossibility()["source_inequality_lhs"], .95)
        self.assertEqual(module.check_median_of_three()["exact_distribution_n_cases"], 90)
        self.assertGreater(module.check_proper_separation()["proper_over_median_ratios"][0], 1)

    def test_negative_controls(self):
        self.assertEqual(module.check_finite_interpolating_lower_bound()["interpolating_not_proper_control"], .5)
        self.assertGreater(module.check_proper_separation()["proper_over_median_ratios"][-1], 1)

if __name__ == "__main__": unittest.main()
