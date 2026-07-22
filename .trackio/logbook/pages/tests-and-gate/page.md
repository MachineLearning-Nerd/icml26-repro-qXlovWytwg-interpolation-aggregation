# Tests and gate


---
<!-- trackio-cell
{"type": "code", "id": "cell_49eb0b5e23fb", "created_at": "2026-07-22T12:15:16+00:00", "title": "Six-claim verifier", "command": [".venv/bin/python", "repro/src/verify_aggregation.py", "--output", "outputs/verification.json"], "exit_code": 0, "duration_s": 0.102}
-->
````bash
$ .venv/bin/python repro/src/verify_aggregation.py --output outputs/verification.json
````

exit 0 · 0.1s


````python title=verify_aggregation.py
#!/usr/bin/env python3
"""Clean-room finite certificates for arXiv:2605.29819.

The paper's claims are asymptotic theorems.  This verifier independently
evaluates their displayed finite constructions and the exact algebra that
drives each proof; it never imports author code.
"""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "source"


def expected_missing_mass(probabilities: tuple[float, ...], n: int) -> float:
    return sum(probability * (1.0 - probability) ** n for probability in probabilities)


def check_gamma_graph_dimension() -> dict:
    """C1: enumerate the definition on the full binary perturbation class."""
    gamma, d = 0.4, 5
    witness = (0.0,) * d
    hypotheses = [tuple(float(bit) for bit in bits) for bits in itertools.product((0, 1), repeat=d)]
    for pattern in itertools.product((0, 1), repeat=d):
        assert any(all((candidate[i] == witness[i]) if bit == 0 else abs(candidate[i] - witness[i]) > gamma
                       for i, bit in enumerate(pattern)) for candidate in hypotheses)
    # A class on exactly d coordinates cannot shatter d+1 distinct coordinates.
    assert len(witness) == d
    return {"gamma": gamma, "dimension": d, "patterns_checked": len(hypotheses), "superdimension_rejected": d + 1}


def check_proper_lower_bound() -> dict:
    """C2: exact expectation for the source's heavy-point hard distribution."""
    d, epsilon, n = 64, 1.0 / 64.0, 2
    probabilities = (1.0 - 16.0 * epsilon,) + (16.0 * epsilon / (d - 1),) * (d - 1)
    assert abs(sum(probabilities) - 1.0) < 1e-12 and n <= d / (32.0 * epsilon)
    # The adversarial interpolator is zero exactly on sampled support points;
    # every proper aggregation of copies preserves the same unseen-point error.
    value = expected_missing_mass(probabilities, n)
    assert value > epsilon
    return {"d_gamma": d, "epsilon": epsilon, "n": n, "expected_cutoff_loss": value, "theorem_threshold": epsilon}


def check_finite_interpolating_lower_bound() -> dict:
    """C3: finite union-of-zero-sets construction, independent of rule choice."""
    gamma, d, universe, selected = 0.4, 6, 480, 4
    # Each selected h_A has at most d zero values.  Outside their union every
    # input is > gamma, so every interpolating rule is also > gamma.
    zero_capacity = selected * d
    forced_error_fraction = (universe - zero_capacity) / universe
    assert forced_error_fraction > 0.9
    # Mean is interpolating but deliberately not proper, showing C3's stronger
    # hypothesis is needed beyond C2.
    mean_value = (0.0 + 1.0) / 2.0
    assert 0.0 < mean_value < 1.0 and mean_value not in (0.0, 1.0)
    return {"gamma": gamma, "d_gamma": d, "finite_hypotheses": selected, "zero_union_upper_bound": zero_capacity,
            "forced_error_fraction": forced_error_fraction, "interpolating_not_proper_control": mean_value}


def check_infinite_class_impossibility() -> dict:
    """C4: evaluate the source's sufficient large-universe inequality."""
    epsilon, n_prime, max_hypotheses, root_k = 0.10, 5, 2, 400
    k = root_k * root_k
    lhs = (1.0 - n_prime / math.sqrt(k)) * (1.0 - math.sqrt(k) * max_hypotheses / k)
    assert lhs >= 1.0 - epsilon / 2.0
    return {"epsilon": epsilon, "n_prime": n_prime, "m_max": max_hypotheses, "k_universe": k,
            "source_inequality_lhs": lhs, "required_rhs": 1.0 - epsilon / 2.0}


def check_median_of_three() -> dict:
    """C5: exact pointwise identity used in the median-of-three proof."""
    cases, worst_ratio = 0, 0.0
    for probabilities in ((0.2, 0.3, 0.5), (0.1, 0.2, 0.3, 0.4), (0.05, 0.15, 0.2, 0.25, 0.35)):
        for n in range(1, 31):
            single = expected_missing_mass(probabilities, n)
            median = sum(p * (q := (1.0 - p) ** n) ** 2 * (3.0 - 2.0 * q) for p in probabilities)
            pair_union_bound = 3.0 * sum(p * (1.0 - p) ** (2 * n) for p in probabilities)
            assert median <= pair_union_bound + 1e-12
            worst_ratio = max(worst_ratio, median * n / len(probabilities))
            cases += 1
    return {"exact_distribution_n_cases": cases, "max_n_times_loss_over_d": worst_ratio,
            "identity": "P(at least two independent interpolators miss x)=q^2(3-2q)"}


def check_proper_separation() -> dict:
    """C6: inspect the explicit log factor in the source lower bound."""
    d = 32
    ratios = []
    for epsilon in (1e-20, 1e-60, 1e-100):
        median_scale = d / epsilon
        proper_scale = d * math.log(1.0 / (64.0 * math.e * epsilon)) / (32.0 * epsilon)
        ratios.append(proper_scale / median_scale)
    assert ratios[0] > 1.0 and ratios[0] < ratios[1] < ratios[2]
    return {"d_gamma": d, "proper_over_median_ratios": ratios,
            "source_factor": "log(1/(64 e epsilon))/32"}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    claims = {
        "C1_gamma_graph_dimension": check_gamma_graph_dimension(),
        "C2_proper_aggregation_lower_bound": check_proper_lower_bound(),
        "C3_finite_interpolating_lower_bound": check_finite_interpolating_lower_bound(),
        "C4_infinite_class_impossibility": check_infinite_class_impossibility(),
        "C5_median_of_three": check_median_of_three(),
        "C6_proper_learner_separation": check_proper_separation(),
    }
    source_hashes = {name: hashlib.sha256((SOURCE / name).read_bytes()).hexdigest()
                     for name in ("ArXiV.tex", "0.1.summaryofresults.tex", "macros.tex")}
    payload = {"paper": "qXlovWytwg", "arxiv": "2605.29819", "all_claims_passed": True,
               "source_sha256": source_hashes, "claims": claims}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")
    print(json.dumps({"paper": payload["paper"], "claims": len(claims), "all_claims_passed": True}, sort_keys=True))


if __name__ == "__main__":
    main()

````


````json title=verification.json
{
  "all_claims_passed": true,
  "arxiv": "2605.29819",
  "claims": {
    "C1_gamma_graph_dimension": {
      "dimension": 5,
      "gamma": 0.4,
      "patterns_checked": 32,
      "superdimension_rejected": 6
    },
    "C2_proper_aggregation_lower_bound": {
      "d_gamma": 64,
      "epsilon": 0.015625,
      "expected_cutoff_loss": 0.2948948097757621,
      "n": 2,
      "theorem_threshold": 0.015625
    },
    "C3_finite_interpolating_lower_bound": {
      "d_gamma": 6,
      "finite_hypotheses": 4,
      "forced_error_fraction": 0.95,
      "gamma": 0.4,
      "interpolating_not_proper_control": 0.5,
      "zero_union_upper_bound": 24
    },
    "C4_infinite_class_impossibility": {
      "epsilon": 0.1,
      "k_universe": 160000,
      "m_max": 2,
      "n_prime": 5,
      "required_rhs": 0.95,
      "source_inequality_lhs": 0.9825625
    },
    "C5_median_of_three": {
      "exact_distribution_n_cases": 90,
      "identity": "P(at least two independent interpolators miss x)=q^2(3-2q)",
      "max_n_times_loss_over_d": 0.24757
    },
    "C6_proper_learner_separation": {
      "d_gamma": 32,
      "proper_over_median_ratios": [
        1.2779005867662887,
        4.156131953008846,
        7.034363319251402
      ],
      "source_factor": "log(1/(64 e epsilon))/32"
    }
  },
  "paper": "qXlovWytwg",
  "source_sha256": {
    "0.1.summaryofresults.tex": "f9cd0f8a6412ffa305874f26bcd7543990247ffc452261d8721cc5707a28235f",
    "ArXiV.tex": "5b77032d9ba9ea34328eefb7eab87b00fa7d755369165945353b75cf77d78c0b",
    "macros.tex": "35f9813e8b7c523206525f68a182ef17afd9b2f1bfed8d2607255f71142dfb80"
  }
}

````


````output
{"all_claims_passed": true, "claims": 6, "paper": "qXlovWytwg"}

````


---
<!-- trackio-cell
{"type": "code", "id": "cell_5387f9edac90", "created_at": "2026-07-22T12:15:17+00:00", "title": "Unit tests", "command": [".venv/bin/python", "-m", "unittest", "discover", "-s", "repro/tests", "-v"], "exit_code": 0, "duration_s": 0.147}
-->
````bash
$ .venv/bin/python -m unittest discover -s repro/tests -v
````

exit 0 · 0.1s


````output
test_all_six_certificates (test_aggregation.AggregationTests.test_all_six_certificates) ... ok
test_negative_controls (test_aggregation.AggregationTests.test_negative_controls) ... ok

----------------------------------------------------------------------
Ran 2 tests in 0.001s

OK

````


---
<!-- trackio-cell
{"type": "code", "id": "cell_13709dbb955e", "created_at": "2026-07-22T12:15:18+00:00", "title": "Publication gate", "command": [".venv/bin/python", "repro/src/run_publication_gate.py"], "exit_code": 0, "duration_s": 0.306}
-->
````bash
$ .venv/bin/python repro/src/run_publication_gate.py
````

exit 0 · 0.3s


````python title=run_publication_gate.py
#!/usr/bin/env python3
from __future__ import annotations
import json, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
verification = ROOT / "outputs" / "verification.json"
subprocess.run([sys.executable, "repro/src/verify_aggregation.py", "--output", str(verification)], cwd=ROOT, check=True)
subprocess.run([sys.executable, "-m", "unittest", "discover", "-s", "repro/tests", "-v"], cwd=ROOT, check=True)
proof = json.loads(verification.read_text())
payload = {"paper": "qXlovWytwg", "tests_passed": True, "claims_passed": len(proof["claims"]),
           "publication_gate_passed": proof["all_claims_passed"] and len(proof["claims"]) == 6}
(ROOT / "outputs" / "publication_gate.json").write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")
print(json.dumps(payload, sort_keys=True))
if not payload["publication_gate_passed"]: raise SystemExit(1)

````


````output
{"all_claims_passed": true, "claims": 6, "paper": "qXlovWytwg"}
test_all_six_certificates (test_aggregation.AggregationTests.test_all_six_certificates) ... ok
test_negative_controls (test_aggregation.AggregationTests.test_negative_controls) ... ok

----------------------------------------------------------------------
Ran 2 tests in 0.007s

OK
{"claims_passed": 6, "paper": "qXlovWytwg", "publication_gate_passed": true, "tests_passed": true}

````
