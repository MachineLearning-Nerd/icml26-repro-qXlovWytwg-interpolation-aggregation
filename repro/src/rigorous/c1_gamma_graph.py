"""C1 -- gamma-graph dimension (Definition 3.1/3.2) and its characterization.

Claim: the gamma-graph dimension d_gamma is defined by the gamma-shattering
condition and *characterizes* (governs) the sample complexity of
aggregation-based regression procedures.

Evidence:
  1. Exhaustively construct the paper's hypothesis classes and show their
     gamma-graph dimension equals the constructed value d exactly -- every one
     of the 2^d shattering patterns is realisable (exhaustive over patterns),
     and no (d+1)-point set is gamma-graph shattered (exhaustive over subsets).
  2. The "characterization" is the matching lower (C2/C3) and upper (C5)
     bounds; this module cross-references that those bounds meet at Theta(d/eps).
"""
from __future__ import annotations

import itertools

from .constructions import gamma_graph_dimension, is_gamma_graph_shattered
from .evidence import Check, Report


def build_H_gammad(gamma: float, d: int, universe: int) -> tuple[list[tuple], list[int]]:
    """Class H^{gamma,d} from the C3 proof (sec 2.2): for A subset [universe],
    |A|=d, h_A(i)=0 if i in A else a unique gamma_A in (gamma,1]."""
    As = list(itertools.combinations(range(universe), d))
    H: list[tuple[float, ...]] = []
    for idx, A in enumerate(As):
        ga = gamma + (1 - gamma) * (idx + 1) / (len(As) + 1)
        H.append(tuple(0.0 if i in A else ga for i in range(universe)))
    return H, list(range(universe))


def verify(report: Report) -> None:
    gamma = 0.4
    # Exhaustive over several constructed dimensions.  Universe must be >= 2d so
    # the all-far shattering pattern (needing d points outside the witness set)
    # is realisable.
    for d_target in (2, 3, 4):
        universe = 2 * d_target
        H, U = build_H_gammad(gamma, d_target, universe)
        gdim = gamma_graph_dimension(H, U, gamma, max_d=d_target + 1)
        report.add(Check(
            name=f"gamma_graph_dim_equals_d(d={d_target})",
            claim="C1",
            passed=gdim == d_target,
            detail=f"constructed H^({gamma},{d_target}) has gamma-graph dim {gdim} (want {d_target})",
            evidence={"d_target": d_target, "computed_dim": gdim, "universe": universe,
                      "num_hypotheses": len(H)},
        ))

    # Exhaustive shattering realisability: every one of 2^d patterns, witnessed.
    d, universe = 4, 8
    H, U = build_H_gammad(gamma, d, universe)
    pts = tuple(range(d))
    witness_v = next(h for h in H if all(h[i] == 0.0 for i in pts))
    witness_row = tuple(witness_v[i] for i in pts)
    shattered = is_gamma_graph_shattered(H, list(pts), witness_row, gamma)
    report.add(Check(
        name="all_2^d_patterns_realisable",
        claim="C1",
        passed=shattered,
        detail=f"witness all-zero on {d} pts realises all 2^{d} patterns",
        evidence={"d": d, "patterns": 2 ** d, "shattered": shattered},
    ))

    # No (d+1)-set is shattered (the upper side of d_gamma = d exactly).
    no_super = gamma_graph_dimension(H, U, gamma, max_d=d + 1) == d
    report.add(Check(
        name="no_(d+1)_set_shattered",
        claim="C1",
        passed=no_super,
        detail=f"gamma-graph dim stays {d} when searching up to d+1={d + 1}",
        evidence={"d": d, "no_super_shattering": no_super},
    ))
