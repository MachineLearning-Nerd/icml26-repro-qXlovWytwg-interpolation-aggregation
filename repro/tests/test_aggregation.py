import importlib.util, unittest
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "src" / "verify_aggregation.py"
spec = importlib.util.spec_from_file_location("verify_aggregation", path)
module = importlib.util.module_from_spec(spec)
assert spec.loader is not None
spec.loader.exec_module(module)

# rigorous package
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from repro.src.rigorous.evidence import Report
from repro.src.rigorous import (
    c1_gamma_graph, c2_proper_lower, c3_finite_agg,
    c4_infinite, c5_median_three, c6_proper_learner,
)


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


class RigorousTests(unittest.TestCase):
    """All rigorous symbolic/exhaustive checks must pass."""

    def test_all_rigorous_checks_pass(self):
        report = Report()
        for mod in (c1_gamma_graph, c2_proper_lower, c3_finite_agg,
                    c4_infinite, c5_median_three, c6_proper_learner):
            mod.verify(report)
        failed = [c.name for c in report.checks if not c.passed]
        self.assertEqual(failed, [], f"rigorous checks failed: {failed}")

    def test_gamma_graph_dimension_exact(self):
        # independent re-check: H^{0.4,3} on 6 pts has gamma-graph dim exactly 3
        import itertools
        from repro.src.rigorous.constructions import gamma_graph_dimension
        gamma, d, K = 0.4, 3, 6
        As = list(itertools.combinations(range(K), d))
        H = []
        for idx, A in enumerate(As):
            ga = gamma + (1 - gamma) * (idx + 1) / (len(As) + 1)
            H.append(tuple(0.0 if i in A else ga for i in range(K)))
        self.assertEqual(gamma_graph_dimension(H, list(range(K)), gamma), d)


if __name__ == "__main__":
    unittest.main()
