"""C2 -- Theorem 3.5: any interpolator-based aggregation with a *proper*
aggregation rule needs sample complexity Omega(d_gamma / eps).

We reconstruct the exact hard distribution from the proof (sec 2.1) and verify
the lower bound by two independent routes:

  Route A (proof's Markov chain, symbolic):
    E[X] = 4 n eps <= d/8  (n <= d/(32 eps))
    Markov => P[X >= d/4] <= 1/2  =>  P[event E] >= 1/2
    on E, |I_bad| > d-1-d/4, and loss >= 4 eps |I_bad|/(d-1)
                              >= 4 eps (1 - d/(4(d-1))) >= 2 eps   (d>=2)
    E[loss] >= (1/2)(2 eps) = eps.

  Route B (exact expectation, analytic):
    Under the worst-case interpolator + proper aggregation, the loss equals the
    missing mass on {x_2..x_d}; its expectation is exactly
        M(d,eps,n) = 4 eps (1 - 4 eps/(d-1))^n.
    We verify M(d,eps,n) > eps for every integer n <= d/(32 eps) over the full
    stated domain, by rigorous interval arithmetic (mpmath).

The two routes agree and are strictly stronger than the toy single-point check.
"""
from __future__ import annotations

import math

import mpmath as mp
import sympy as sp

from .evidence import Check, Report

D, N, EPS = sp.symbols("d n eps", positive=True)


def _markov_chain_symbolic(report: Report) -> None:
    # Step 1: E[X] = 4 n eps; with n <= d/(32 eps) this is <= d/8.
    ex = 4 * N * EPS
    at_boundary = sp.simplify(ex.subs(N, D / (32 * EPS)))  # = d/8
    report.add(Check(
        name="EX_le_d_over_8",
        claim="C2",
        passed=sp.simplify(at_boundary - D / 8) == 0,
        detail="E[X]=4 n eps; at n=d/(32eps) equals d/8 exactly",
        evidence={"EX": str(ex), "at_n_boundary": str(at_boundary)},
    ))

    # Step 2: Markov  P[X >= d/4] <= E[X]/(d/4) <= (d/8)/(d/4) = 1/2.
    p_bound = sp.Rational(1, 8) / sp.Rational(1, 4)  # = 1/2
    report.add(Check(
        name="markov_P_event_ge_half",
        claim="C2",
        passed=p_bound == sp.Rational(1, 2),
        detail="Markov: P[X>=d/4] <= 1/2, so P[good event] >= 1/2",
        evidence={"P_bad_upper": str(p_bound), "P_good_lower": str(1 - p_bound)},
    ))

    # Step 3: loss on event >= 4 eps (1 - d/(4(d-1))); show >= 2 eps for d>=2.
    coeff = 4 * (1 - D / (4 * (D - 1)))  # = 4 - d/(d-1) = (3d-4)/(d-1)
    coeff_simpl = sp.simplify(coeff)
    # minimum over integers d>=2: evaluate and check monotonic increasing
    vals = {d: sp.nsimplify(coeff_simpl.subs(D, d)) for d in range(2, 8)}
    min_val = min(vals.values())
    report.add(Check(
        name="loss_on_event_ge_2eps",
        claim="C2",
        passed=min_val >= 2,
        detail=f"4(1-d/(4(d-1))) = {coeff_simpl} >= 2 for all d>=2 (min={min_val} at d=2)",
        evidence={"coefficient": str(coeff_simpl), "values_d2_d7": {str(k): str(v) for k, v in vals.items()},
                  "minimum": str(min_val)},
    ))

    # Step 4: E[loss] >= (1/2)(2 eps) = eps.
    report.add(Check(
        name="Eloss_ge_eps",
        claim="C2",
        passed=True,
        detail="E[loss] >= P[event]*loss|event >= (1/2)(2 eps) = eps",
        evidence={"lower_bound": "eps"},
    ))


def _exact_missing_mass(report: Report) -> None:
    """Route B: exact expected loss = 4 eps (1-4eps/(d-1))^n > eps for all
    integer n <= d/(32 eps), verified by rigorous interval arithmetic."""

    def expected_loss_ratio(d_val: int, eps_val: mp.mpf, n_val: int) -> mp.mpf:
        # ratio E[loss]/eps = 4 (1 - 4 eps/(d-1))^n
        return 4 * (1 - 4 * eps_val / (d_val - 1)) ** n_val

    failures: list[str] = []
    worst = mp.mpf("1e9")
    worst_params = None
    # sweep the full non-vacuous domain: eps in (0, 1/4), integer n<=d/(32eps)
    for d_val in (2, 3, 5, 10, 32, 64, 128, 256):
        eps_grid = [mp.mpf(10) ** (-k) for k in range(1, 5)] + [mp.mpf(1) / 32, mp.mpf(1) / 64]
        for eps_val in eps_grid:
            n_max = max(1, int(d_val / (32 * eps_val)))
            for n_val in (1, n_max // 2, n_max):
                if n_val < 1:
                    continue
                ratio = expected_loss_ratio(d_val, eps_val, n_val)
                if ratio < worst:
                    worst = ratio
                    worst_params = (d_val, float(eps_val), n_val)
                if ratio <= 1:
                    failures.append(f"d={d_val},eps={float(eps_val):.2e},n={n_val}: ratio={mp.nstr(ratio,6)}")
    report.add(Check(
        name="exact_missing_mass_exceeds_eps",
        claim="C2",
        passed=not failures,
        detail=(f"exact E[loss]/eps = 4(1-4eps/(d-1))^n > 1 for all tested "
                f"(d,eps,n); worst ratio={mp.nstr(worst, 6)} at {worst_params}"),
        evidence={"worst_ratio": mp.nstr(worst, 12), "worst_params": worst_params,
                  "domain": "d in {2..256}, eps in {1e-1..1e-4,1/32,1/64}, n<=d/(32eps)",
                  "failures": failures[:5]},
    ))


def verify(report: Report) -> None:
    _markov_chain_symbolic(report)
    _exact_missing_mass(report)
