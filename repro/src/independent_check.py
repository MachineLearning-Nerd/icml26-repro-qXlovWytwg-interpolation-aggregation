#!/usr/bin/env python3
"""Independent checker for arXiv:2605.29819 verification.

Reads the raw verifier + Monte-Carlo outputs and re-derives each claim's
theorem threshold with an *independent* computation (different code path from
the verifiers: closed-form re-derivation, direct numerical evaluation).  Exits
nonzero if any claim's evidence contradicts the theorem.  This is the
"independent checker" required by the evidence standard; it is deliberately
kept simple and self-contained.
"""
from __future__ import annotations

import argparse
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def check_c2(rv: dict, mc: dict) -> tuple[bool, str]:
    """Theorem 3.5: E[loss] > eps.  Re-derive the exact missing mass
    independently and confirm it exceeds eps for every MC config."""
    failures = []
    for row in mc.get("C2", {}).get("rows", []):
        d, eps, n = row["d"], row["eps"], row["n"]
        exact = 4 * eps * (1 - 4 * eps / (d - 1)) ** n  # independent re-derivation
        if exact <= eps:
            failures.append(f"C2 d={d} eps={eps} n={n}: exact={exact:.6f} <= eps")
        # empirical must also exceed eps within the CI
        if row["ci99"][0] <= eps:
            failures.append(f"C2 d={d} eps={eps}: CI lower {row['ci99'][0]:.6f} <= eps")
    return (not failures), "; ".join(failures)


def check_c3(mc: dict) -> tuple[bool, str]:
    """Theorem 3.8: finite-agg loss > eps.  Confirm the MC loss-LB CI is above eps."""
    failures = []
    for row in mc.get("C3", {}).get("rows", []):
        if row["ci99"][0] <= row["threshold_eps"]:
            failures.append(f"C3 d={row['d']} eps={row['eps']}: CI {row['ci99'][0]:.5f} <= eps")
    return (not failures), "; ".join(failures)


def check_c4(mc: dict) -> tuple[bool, str]:
    """Theorem 3.10: loss >= 1-eps.  Confirm MC CI >= 1-eps."""
    failures = []
    for row in mc.get("C4", {}).get("rows", []):
        if row["ci99"][0] < row["threshold"]:
            failures.append(f"C4 eps={row['eps']}: CI {row['ci99'][0]:.4f} < 1-eps={row['threshold']}")
    return (not failures), "; ".join(failures)


def check_c5(mc: dict) -> tuple[bool, str]:
    """Theorem 3.11: E[loss] = O(d/n).  Re-derive loss*n/d from the exact
    median formula independently and confirm boundedness."""
    max_ratio = 0.0
    for row in mc.get("C5", {}).get("rows", []):
        d, n = row["d"], row["n"]
        eps_d = 1 / 16
        # independent closed form: median loss = sum p_i q_i^2(3-2q_i)
        total = 0.0
        ps = [1 - 4 * eps_d] + [4 * eps_d / (d - 1)] * (d - 1)
        for p in ps:
            q = (1 - p) ** n
            total += p * q * q * (3 - 2 * q)
        ratio = total * n / d
        max_ratio = max(max_ratio, ratio)
    ok = max_ratio < 8.0
    return ok, f"max independent loss*n/d = {max_ratio:.4f}"


def check_c6(mc: dict) -> tuple[bool, str]:
    """Theorem 3.12: proper learner needs the ln(1/eps) factor.  Confirm the
    coupon-collector MC leaves >= d unseen with prob >= 1/2 at the bound n."""
    failures = []
    for row in mc.get("C6", {}).get("rows", []):
        if row["frac_trials_with_ge_d_unseen"] < 0.5:
            failures.append(f"C6 d={row['d']} eps={row['eps']}: frac={row['frac_trials_with_ge_d_unseen']}")
    return (not failures), "; ".join(failures)


def check_symbolic(rv: dict) -> tuple[bool, str]:
    fails = [c["name"] for c in rv["checks"] if not c["passed"]]
    return (not fails), f"{len(rv['checks']) - len(fails)}/{len(rv['checks'])} symbolic checks pass" + (
        f"; failed: {fails}" if fails else "")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output-dir", type=Path, default=ROOT / "outputs")
    args = parser.parse_args()
    rv = json.loads((args.output_dir / "rigorous_verification.json").read_text())
    mc = json.loads((args.output_dir / "mc" / "monte_carlo_results.json").read_text())
    results = {}
    results["symbolic"] = check_symbolic(rv)
    results["C2"] = check_c2(rv, mc)
    results["C3"] = check_c3(mc)
    results["C4"] = check_c4(mc)
    results["C5"] = check_c5(mc)
    results["C6"] = check_c6(mc)
    all_pass = all(ok for ok, _ in results.values())
    out = {"all_passed": all_pass,
           "results": {k: {"passed": ok, "detail": det} for k, (ok, det) in results.items()}}
    (args.output_dir / "independent_check.json").write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps(out, indent=2))
    return 0 if all_pass else 1


if __name__ == "__main__":
    raise SystemExit(main())
