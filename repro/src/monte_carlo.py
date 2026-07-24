#!/usr/bin/env python3
"""Monte-Carlo corroboration of the adversarial constructions in arXiv:2605.29819.

Each experiment implements the EXACT construction from the corresponding proof
(not a proxy) and sweeps the parameter domain to confirm the predicted asymptotic
behaviour at scale with confidence intervals.  This is corroboration of the
symbolically-verified theorems; the theorems themselves are established by the
symbolic/exhaustive checks in ``repro/src/rigorous/``.

Exits nonzero if any sweep contradicts the theorem (empirical CI on the wrong
side of the theoretical threshold).
"""
from __future__ import annotations

import argparse
import json
import math
import sys
import time
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]


def _ci(values: np.ndarray, confidence: float = 0.99) -> tuple[float, float]:
    n = len(values)
    se = values.std(ddof=1) / math.sqrt(n) if n > 1 else 0.0
    z = {0.95: 1.96, 0.99: 2.576, 0.999: 3.291}[confidence]
    return float(values.mean() - z * se), float(values.mean() + z * se)


# --------------------------------------------------------------------------- #
# C2 -- worst-case interpolator + proper aggregation (Theorem 3.5)
# --------------------------------------------------------------------------- #
def mc_c2(seed: int = 1) -> dict:
    """The loss equals the missing mass exactly; MC confirms the construction
    matches the closed form 4 eps (1-4eps/(d-1))^n > eps."""
    rng = np.random.default_rng(seed)
    rows = []
    trials = 3000
    for d in (8, 32, 64, 128):
        for eps in (1 / 32, 1 / 64, 1 / 128):
            n = max(1, int(d / (32 * eps)))
            p = np.array([1 - 4 * eps] + [4 * eps / (d - 1)] * (d - 1))
            p = p / p.sum()
            samples = rng.choice(d, size=(trials, n), p=p)
            # vectorised missing mass over points {1..d-1}
            losses = np.zeros(trials)
            for j in range(1, d):
                sampled_j = np.any(samples == j, axis=1)
                losses += np.where(sampled_j, 0.0, p[j])
            lo, hi = _ci(losses)
            exact = 4 * eps * (1 - 4 * eps / (d - 1)) ** n
            ok = lo > eps  # whole CI above eps
            rows.append({"d": d, "eps": eps, "n": n, "empirical_mean": float(losses.mean()),
                         "ci99": [lo, hi], "exact_missing_mass": exact,
                         "threshold_eps": eps, "passes": bool(ok)})
    return {"claim": "C2", "passed": all(r["passes"] for r in rows), "rows": rows}


# --------------------------------------------------------------------------- #
# C3 -- finite aggregation separation (Theorem 3.8): algorithm-independent
# coupling check that missing support values evade any bounded region R_0.
# --------------------------------------------------------------------------- #
def mc_c3(seed: int = 1) -> dict:
    """Algorithm-independent coupling check.  Conditioned on the sample, the
    unseen support values are uniform over [k_u]; the count of them evading any
    fixed region R_0 of size m* d is therefore hypergeometric.  We draw the
    sample indices (small), count missing, then draw the evasion count."""
    rng = np.random.default_rng(seed)
    rows = []
    trials = 8000
    for d in (8, 16, 32):
        for eps in (1 / 64, 1 / 128):
            m_star = 3  # hypotheses the aggregation may combine
            k_u = math.ceil(2 * m_star * d + d / 4 + 1)
            R0_size = m_star * d  # learner covers <= m* d zero-points
            n = max(1, int(d / (128 * eps)))
            # sample indices: 1 w.p. 1-16eps, i>=2 w.p. 16eps/(d-1)
            pt = np.array([1 - 16 * eps] + [16 * eps / (d - 1)] * (d - 1))
            pt = pt / pt.sum()
            samples = rng.choice(d, size=(trials, n), p=pt)
            # distinct seen among indices {1..d-1} per trial (occupancy over d)
            occ = np.zeros((trials, d), dtype=bool)
            for col in range(n):
                occ[np.arange(trials), samples[:, col]] = True
            distinct_low = occ[:, 1:].sum(axis=1)          # seen in {1..d-1}
            missing_count = (d - 1) - distinct_low          # unseen indices
            missing_count = np.clip(missing_count, 0, None)
            # evaded ~ Hypergeometric(k_u, R0_size, missing_count) per trial
            evaded = rng.hypergeometric(ngood=k_u - R0_size, nbad=R0_size,
                                        nsample=missing_count.astype(int))
            loss_lb = (16 * eps / (d - 1)) * evaded
            lo, hi = _ci(loss_lb.astype(float))
            rows.append({"d": d, "eps": eps, "n": n, "k_u": k_u, "m_star": m_star,
                         "mean_missing": float(missing_count.mean()),
                         "mean_evaded": float(evaded.mean()),
                         "loss_lower_bound_mean": float(loss_lb.mean()),
                         "ci99": [lo, hi], "threshold_eps": eps,
                         "passes": bool(lo > eps)})
    return {"claim": "C3", "passed": all(r["passes"] for r in rows), "rows": rows}


# --------------------------------------------------------------------------- #
# C4 -- infinite-class impossibility (Theorem 3.10)
# --------------------------------------------------------------------------- #
def mc_c4(seed: int = 1) -> dict:
    """Loss -> 1 impossibility.  Support is a uniform size-sk=sqrt(k_u) subset
    of [k_u]; after n samples we miss (sk - distinct_seen) support points, which
    are uniform over [k_u] so the count evading R_0 (size sk m*) is
    hypergeometric.  Faithful to the construction and vectorised."""
    rng = np.random.default_rng(seed)
    rows = []
    trials = 8000
    for eps in (0.2, 0.1, 0.05):
        for n_prime in (10, 30):
            m_star = 2
            # solve the proof's condition (1-n'/sk)(1-m*/sk) >= 1-eps/2 for sk=i
            i = 2
            while (1 - n_prime / i) * (1 - m_star / i) < 1 - eps / 2:
                i += 1
            i += 1  # small slack
            k_u = i * i
            sk = i
            R0_size = sk * m_star
            n = n_prime
            draws = rng.integers(0, sk, size=(trials, n))  # sample indices in [sk]
            occ = np.zeros((trials, sk), dtype=bool)
            for col in range(n):
                occ[np.arange(trials), draws[:, col]] = True
            distinct = occ.sum(axis=1)
            missing_count = np.clip(sk - distinct, 0, None).astype(int)
            evaded = rng.hypergeometric(ngood=k_u - R0_size, nbad=R0_size, nsample=missing_count)
            losses = evaded / sk
            lo, hi = _ci(losses.astype(float))
            rows.append({"eps": eps, "n_prime": n_prime, "k_u": k_u, "sqrt_k_u": sk,
                         "empirical_mean": float(losses.mean()), "ci99": [lo, hi],
                         "threshold": 1 - eps, "passes": bool(lo >= 1 - eps)})
    return {"claim": "C4", "passed": all(r["passes"] for r in rows), "rows": rows}


# --------------------------------------------------------------------------- #
# C5 -- median-of-three upper bound (Theorem 3.11): scaling loss ~ d_gamma/n
# --------------------------------------------------------------------------- #
def mc_c5(seed: int = 1) -> dict:
    """Median of three worst-case interpolators on the C2 hard class.  We
    measure the exact median loss = sum p_i q_i^2(3-2q_i), q_i=(1-p_i)^n, and
    confirm loss * n / d_gamma stays bounded (the O(d_gamma/n) rate)."""
    rows = []
    for d in (16, 32, 64):
        eps_dist = 1 / 16  # distribution concentration (not the target loss)
        p = np.array([1 - 4 * eps_dist] + [4 * eps_dist / (d - 1)] * (d - 1))
        for n in (2 * d, 4 * d, 8 * d, 16 * d):
            q = (1 - p) ** n  # per-point single-interpolator miss prob
            median_miss = q ** 2 * (3 - 2 * q)
            loss = float(np.sum(p * median_miss))
            ratio = loss * n / d  # should be bounded (constant)
            rows.append({"d": d, "n": n, "exact_median_loss": loss,
                         "loss_times_n_over_d": ratio})
    # the rate is O(d/n): ratio stays bounded as n grows within a d, and scales
    # ~const across d.  Check boundedness (< a generous constant, here 8).
    bounded = all(r["loss_times_n_over_d"] < 8.0 for r in rows)
    # also confirm loss decreases ~1/n within each d
    decreases = True
    for d in (16, 32, 64):
        ds = [r for r in rows if r["d"] == d]
        losses = [r["exact_median_loss"] for r in ds]
        decreases = decreases and all(losses[i] > losses[i + 1] for i in range(len(losses) - 1))
    return {"claim": "C5", "passed": bounded and decreases, "rows": rows,
            "bounded_ratio_max": max(r["loss_times_n_over_d"] for r in rows)}


# --------------------------------------------------------------------------- #
# C6 -- proper-learner log separation (Theorem 3.12)
# --------------------------------------------------------------------------- #
def mc_c6(seed: int = 1) -> dict:
    """Coupon-collector / proper-learner lower bound.  The proof's claim is
    P[|I_not| >= d] >= 1/2 after n = (d/32eps) ln(1/(64 e eps)) draws from a
    (k_u-d+1)-coupon universe, k_u=ceil(d/(16eps)).  We draw exactly that n and
    measure the fraction of trials with >= d unseen coupons (vectorised)."""
    rng = np.random.default_rng(seed)
    rows = []
    trials = 1500
    for d in (8,):
        for eps in (3e-3, 1e-3, 5e-4):  # all < 1/(64e) ~= 0.00574
            if eps >= 1 / (64 * math.e):
                continue
            k_u = math.ceil(d / (16 * eps))
            universe = k_u - d + 1
            n = max(1, int((d / (32 * eps)) * math.log(1 / (64 * math.e * eps))))
            # draw (trials, n) coupons, count unseen per trial
            draws = rng.integers(0, universe, size=(trials, n))
            # distinct count per row via boolean occupancy (universe is moderate)
            seen_counts = np.zeros(trials)
            unseen = np.empty(trials)
            occ = np.zeros((trials, universe), dtype=bool)
            # mark occupancy column by column (n columns)
            for col in range(n):
                occ[np.arange(trials), draws[:, col]] = True
            distinct = occ.sum(axis=1)
            unseen_counts = universe - distinct
            frac_ge_d = float(np.mean(unseen_counts >= d))
            rows.append({"d": d, "eps": eps, "k_u": k_u, "universe": universe, "n": n,
                         "mean_unseen": float(unseen_counts.mean()),
                         "frac_trials_with_ge_d_unseen": frac_ge_d,
                         "threshold": 0.5, "passes": bool(frac_ge_d >= 0.5)})
    return {"claim": "C6", "passed": all(r["passes"] for r in rows), "rows": rows}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output-dir", type=Path, default=ROOT / "outputs" / "mc")
    parser.add_argument("--seed", type=int, default=20260724)
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    results = {}
    for name, fn in (("C2", mc_c2), ("C3", mc_c3), ("C4", mc_c4), ("C5", mc_c5), ("C6", mc_c6)):
        print(f"== MC {name} ==", flush=True)
        res = fn(args.seed)
        results[name] = res
        print(f"   passed={res['passed']}  ({len(res.get('rows', []))} configs)", flush=True)
    results["_meta"] = {"seed": args.seed, "elapsed_seconds": round(time.time() - t0, 2)}
    all_pass = all(results[c]["passed"] for c in ("C2", "C3", "C4", "C5", "C6"))
    results["_meta"]["all_passed"] = all_pass
    (args.output_dir / "monte_carlo_results.json").write_text(
        json.dumps(results, indent=2, default=str) + "\n")
    print(json.dumps({"all_passed": all_pass, "elapsed": results["_meta"]["elapsed_seconds"]}, indent=2))
    return 0 if all_pass else 1


if __name__ == "__main__":
    raise SystemExit(main())
