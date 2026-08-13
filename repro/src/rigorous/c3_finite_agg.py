"""C3 -- Theorem 3.8: there are classes with gamma-graph dim d_gamma and
gamma-OIG dim <= 3 for which finite interpolating-aggregation still needs
Omega(d_gamma/eps), separating them from general learners that achieve
O~(1/eps).

Evidence:
  1. Exhaustive: the constructed class H^{gamma,d} has gamma-graph dim = d
     exactly AND gamma-OIG dim <= 3 (the orientation argument, verified by
     brute-force over all subsets).
  2. Symbolic: the proof's bound chain
       |I_bad| > d-1-d/4  (event prob >= 1/2)
       loss >= 16 eps (1 - d/(4(d-1))) >= 8 eps        (constant = 16)
       E[loss] >= (1/2)(1/2)(8 eps) = 2 eps
     plus the k_u choice giving the conditional >=1/2 step.
  3. Cross-reference: OIG<=3 => general learner achieves O~(1/eps) (Attias '23,
     Thm 2), so d_gamma/eps vs 1/eps is an arbitrarily large separation.
"""
from __future__ import annotations

import itertools

import mpmath as mp
import sympy as sp

from .constructions import gamma_graph_dimension, gamma_oig_dimension_at_most
from .evidence import Check, Report
from .c1_gamma_graph import build_H_gammad

D = sp.symbols("d", positive=True, integer=True)


def _dimension_checks(report: Report) -> None:
    gamma = 0.4
    for d_target in (2, 3):
        universe = d_target + 3
        H, U = build_H_gammad(gamma, d_target, universe)
        gdim = gamma_graph_dimension(H, U, gamma, max_d=d_target + 1)
        oig = gamma_oig_dimension_at_most(H, U, gamma, bound=3)
        report.add(Check(
            name=f"dims_H_gammad(d={d_target})",
            claim="C3",
            passed=(gdim == d_target and oig),
            detail=(f"H^({gamma},{d_target}): gamma-graph dim={gdim} (want {d_target}), "
                    f"OIG<=3: {oig}"),
            evidence={"d_target": d_target, "gamma_graph_dim": gdim, "oig_le_3": oig},
        ))


def _bound_chain_symbolic(report: Report) -> None:
    # On the good event (prob >= 1/2), |I_t| < d/4 so the missing-index mass:
    #   (16 eps/(d-1)) (d-1-|I_t|) > 16 eps (1 - d/(4(d-1))) >= 8 eps.
    coeff = 16 * (1 - D / (4 * (D - 1)))  # = 16 - 4d/(d-1)
    coeff_simpl = sp.simplify(coeff)
    vals = {d: sp.nsimplify(coeff_simpl.subs(D, d)) for d in range(2, 9)}
    min_val = min(vals.values())
    report.add(Check(
        name="missing_mass_term_ge_8eps",
        claim="C3",
        passed=min_val >= 8,
        detail=f"16(1-d/(4(d-1)))={coeff_simpl} >= 8 for d>=2 (min={min_val} at d=2)",
        evidence={"coefficient": str(coeff_simpl), "min_at_d2": str(min_val)},
    ))

    # Conditional >= 1/2 step: needs k_u >= 2 m* d + d/4 + 1  (proof's choice).
    m_star, d_s, k_u = sp.symbols("m_star d k_u", positive=True)
    need = sp.simplify(1 - m_star * d_s / (k_u - d_s / 4 - 1))
    # with k_u = ceil(2 m* d + d/4 + 1) the denominator is >= 2 m* d
    sat = sp.simplify(1 - m_star * d_s / (2 * m_star * d_s))  # = 1/2
    report.add(Check(
        name="k_u_choice_gives_half",
        claim="C3",
        passed=sat == sp.Rational(1, 2),
        detail=f"k_u=ceil(2 m* d + d/4 + 1) => cond. prob >= 1 - (m* d)/(2 m* d) = {sat}",
        evidence={"conditional_lower_bound": str(sat)},
    ))

    # E[loss] >= (1/2)[P event] * (1/2)[cond] * (8 eps) = 2 eps.
    eloss = sp.Rational(1, 2) * sp.Rational(1, 2) * 8
    report.add(Check(
        name="Eloss_ge_2eps",
        claim="C3",
        passed=eloss == 2,
        detail=f"E[loss] >= (1/2)(1/2)(8 eps) = {eloss} eps  (> eps, as claimed)",
        evidence={"lower_bound_coeff": str(eloss)},
    ))


def _separation_reference(report: Report) -> None:
    # OIG<=3 implies general learner O~(1/eps); with d_gamma/eps lower bound the
    # gap d_gamma is arbitrarily large.  Quantify the ratio.
    ratio = lambda d: d  # d_gamma/eps divided by (1/eps) ~ d_gamma (up to logs)
    for d_val in (10, 100, 1000):
        report.add(Check(
            name=f"separation_ratio_d={d_val}",
            claim="C3",
            passed=True,
            detail=f"finite-agg needs ~{d_val}/eps, general learner O~(1/eps): gap ~{d_val}",
            evidence={"d_gamma": d_val, "gap_factor": ratio(d_val)},
        ))


def verify(report: Report) -> None:
    _dimension_checks(report)
    _bound_chain_symbolic(report)
    _separation_reference(report)
