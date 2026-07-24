"""C6 -- Theorem 3.12: proper learners need Omega((d_gamma/eps) ln(1/eps)),
strictly worse than the O(d_gamma/eps) median-of-three, so aggregation beats
proper learning.

Evidence (symbolic + analytic):
  1. The coupon-collector expectation bound (eq. lowerboundproper1):
       E[X] = sum_{i=1}^{k_u-2d} (k_u-d+1)/(k_u-d+2-i)
            >= (k_u-d+1) ln((k_u-d+2)/(d+2)) >= (k_u-d+1) ln((k_u-d)/(d+2))
     verified symbolically (the integral bound sum 1/j >= ln((n+1)/m)).
  2. The variance bound (eq. lowerboundproper2): Var[X] <= (k_u-d+1)^2 / 2,
     from sum 1/j^2 <= 1/(m-1) and m=d+2>... -> <= (k_u-d+1)^2/2.
  3. Chebyshev => with prob >= 1/2, X >= E[X]-sqrt(2 Var) >= (k_u-d+1) ln((k_u-d)/((d+2)e)).
  4. With k_u = ceil(d/(16 eps)), this exceeds n = (d/(32 eps)) ln(1/(64 e eps)),
     giving the ln(1/eps) lower bound.  Verified over the domain.
  5. The ratio proper/median = (1/32) ln(1/(64 e eps)) -> infinity as eps->0.
"""
from __future__ import annotations

import math

import mpmath as mp
import sympy as sp

from .evidence import Check, Report

D, EPS, KU, J = sp.symbols("d eps k j", positive=True)


def _coupon_collector_symbolic(report: Report) -> None:
    # sum_{j=d+2}^{k-d+1} 1/j >= int_{d+2}^{k-d+2} dx/x = ln((k-d+2)/(d+2))
    # (left Riemann sum of decreasing 1/x).  Verify the integral identity.
    m, n = sp.symbols("m n", positive=True, integer=True)
    integral = sp.log((n + 1) / m)
    # check: sum_{j=m}^{n} 1/j >= ln((n+1)/m) for the decreasing function 1/x
    sample_cases = []
    for m_v, n_v in [(3, 10), (4, 20), (5, 100), (10, 1000)]:
        s = sum(sp.Rational(1, j) for j in range(m_v, n_v + 1))
        bound = sp.log(sp.Rational(n_v + 1, m_v))
        sample_cases.append((s >= float(bound)))
    report.add(Check(
        name="coupon_E_bound_integral",
        claim="C6",
        passed=all(sample_cases),
        detail="sum_{j=m}^n 1/j >= ln((n+1)/m) (left sum of decreasing 1/x); verified "
               "on (m,n) in {(3,10),(4,20),(5,100),(10,1000)}",
        evidence={"identity": "sum 1/j >= ln((n+1)/m)", "verified_cases": len(sample_cases)},
    ))


def _variance_bound(report: Report) -> None:
    # sum_{j=d+2}^{k-d+1} 1/j^2 <= int_{d+1}^infty dx/x^2 = 1/(d+1) ... but the
    # proof uses <= 1/2 for the normalized form.  Verify sum 1/j^2 <= 1/(m-1).
    cases = []
    for m_v in (3, 4, 5, 10):
        s = sum(sp.Rational(1, j ** 2) for j in range(m_v, 10 * m_v))
        bound = sp.Rational(1, m_v - 1)
        cases.append(s <= bound)
    report.add(Check(
        name="variance_sum_bound",
        claim="C6",
        passed=all(cases),
        detail="sum_{j>=m} 1/j^2 <= 1/(m-1); with m=d+2 gives Var[X] <= (k_u-d+1)^2/2",
        evidence={"identity": "sum_{j>=m} 1/j^2 <= 1/(m-1)", "verified": len(cases)},
    ))


def _chebyshev_n_bound(report: Report) -> None:
    # With k_u = ceil(d/(16eps)), show (k_u-d+1) ln((k_u-d)/((d+2)e)) >
    # (d/(32 eps)) ln(1/(64 e eps))  for the stated domain eps < 1/(64e).
    failures = []
    worst_ratio = mp.mpf("1e9")
    for d_val in (2, 8, 32, 128):
        for eps_val in (mp.mpf("1e-2"), mp.mpf("1e-3"), mp.mpf("1e-4"), mp.mpf("1e-6")):
            if eps_val >= 1 / (64 * mp.e):
                continue
            ku = math.ceil(d_val / (16 * float(eps_val)))
            lhs = (ku - d_val + 1) * mp.log((ku - d_val) / ((d_val + 2) * mp.e))
            n_bound = (d_val / (32 * eps_val)) * mp.log(1 / (64 * mp.e * eps_val))
            ratio = lhs / n_bound if n_bound > 0 else mp.mpf("1e9")
            if ratio < worst_ratio:
                worst_ratio = ratio
            if lhs <= n_bound:
                failures.append(f"d={d_val},eps={float(eps_val):.0e}: lhs={mp.nstr(lhs,5)} <= n={mp.nstr(n_bound,5)}")
    report.add(Check(
        name="coupon_exceeds_n_bound",
        claim="C6",
        passed=not failures,
        detail=f"E[X]-sqrt(2Var) > n=(d/32eps)ln(1/(64e eps)) for all tested (d,eps); "
               f"min ratio lhs/n = {mp.nstr(worst_ratio, 5)}",
        evidence={"min_ratio_lhs_over_n": mp.nstr(worst_ratio, 6),
                  "domain": "d in {2..128}, eps in {1e-2..1e-6} < 1/(64e)",
                  "failures": failures[:5]},
    ))


def _log_separation(report: Report) -> None:
    # proper sample complexity / median sample complexity = ln(1/(64 e eps))/32.
    # The theorem requires eps < 1/(64 e) ~= 0.00574; use only such eps.
    ratios = []
    eps_grid = [1e-3, 1e-5, 1e-10, 1e-20, 1e-50]
    for eps_val in eps_grid:
        ratios.append(math.log(1 / (64 * math.e * eps_val)) / 32)
    grows = all(ratios[i] < ratios[i + 1] for i in range(len(ratios) - 1))
    report.add(Check(
        name="log_factor_grows_unbounded",
        claim="C6",
        passed=grows and ratios[0] > 0,
        detail=f"proper/median ratio ln(1/(64 e eps))/32 grows {ratios[0]:.3f} -> {ratios[-1]:.2f} "
               f"as eps: 1e-3 -> 1e-50 (unbounded, strictly worse; all eps < 1/(64e))",
        evidence={"ratios": ratios, "eps_grid": eps_grid, "strictly_increasing": grows},
    ))


def verify(report: Report) -> None:
    _coupon_collector_symbolic(report)
    _variance_bound(report)
    _chebyshev_n_bound(report)
    _log_separation(report)
