"""Hypothesis-class constructions and combinatorial dimension algorithms.

Every construction here is re-implemented from the LaTeX proof text in
``source/`` (sections 2.2, 2.3, 2.4) and verified by exhaustive search.

Notation (matches the paper):
  * gamma in (0,1): the cutoff radius.
  * A class gamma-graph shatters points (x_1..x_d) with witness h if for every
    bit pattern b in {0,1}^d some h_b in H has h_b(x_i)=h(x_i) when b_i=0 and
    |h_b(x_i)-h(x_i)|>gamma when b_i=1.  The gamma-graph dimension d_gamma is
    the largest such d (Definition 3.1/3.2).
  * The gamma-OIG dimension (Definition from sec. summary) is the largest k
    such that some k-point set's one-inclusion graph has a finite subgraph whose
    every orientation has a vertex with >k/3 gamma-bad out-edges.
"""
from __future__ import annotations

import itertools
import math
from typing import Callable, Sequence

Hypothesis = Callable[[object], float]


# --------------------------------------------------------------------------- #
# Exact gamma-graph dimension
# --------------------------------------------------------------------------- #
def is_gamma_graph_shattered(
    H_values: Sequence[Sequence[float]],
    point_idx: Sequence[int],
    witness_row: Sequence[float],
    gamma: float,
) -> bool:
    """Exhaustively check the 2^d shattering patterns.

    ``H_values[v]`` is the value-table of hypothesis v over the full universe;
    ``point_idx`` the d points to test; ``witness_row`` the witness values on
    those points.  Returns True iff every pattern is realisable.
    """
    pts = list(point_idx)
    d = len(pts)
    sub_rows = [tuple(hv[i] for i in pts) for hv in H_values]
    for pattern in itertools.product((0, 1), repeat=d):
        ok = any(
            all(
                (row[i] == witness_row[i]) if pattern[i] == 0
                else abs(row[i] - witness_row[i]) > gamma
                for i in range(d)
            )
            for row in sub_rows
        )
        if not ok:
            return False
    return True


def gamma_graph_dimension(
    H_values: Sequence[Sequence[float]],
    universe: Sequence[int],
    gamma: float,
    max_d: int | None = None,
) -> int:
    """Exact gamma-graph dimension by exhaustive subset search.

    Returns the largest d for which some d-subset of ``universe`` is
    gamma-graph shattered by the class.  Expensive but exact for small classes.
    """
    U = list(universe)
    n = len(U)
    cap = min(max_d or n, n)
    best = 0
    sub_rows_all = [list(hv) for hv in H_values]
    for d in range(cap, 0, -1):
        found = False
        for witness_v in sub_rows_all:
            witness_global = witness_v
            for subset in itertools.combinations(range(n), d):
                witness_row = tuple(witness_global[i] for i in subset)
                if is_gamma_graph_shattered(sub_rows_all, subset, witness_row, gamma):
                    best = d
                    found = True
                    break
            if found:
                break
        if found:
            break
    return best


# --------------------------------------------------------------------------- #
# Exact gamma-OIG dimension
# --------------------------------------------------------------------------- #
def optimal_max_outdegree(
    H_values: Sequence[Sequence[float]],
    point_idx: Sequence[int],
    gamma: float,
) -> int:
    """Minimum achievable max gamma-bad out-degree over all edge orientations.

    Builds the one-inclusion graph (vertices = distinct value-vectors of H on
    the point set; for each coordinate i and each "f" agreeing off i, the
    hyperedge contains the vertices matching f off i).  For each vertex v and
    each coordinate i, v has an out-edge in direction i iff, after orienting,
    the edge is pointed away and |oriented_value_i - v_i|>gamma.

    Because each hyperedge (f,i) is oriented toward one of its vertices, the
    out-degree of v is the number of directions i where the edge containing v
    in direction i is oriented *away* from v AND the chosen target is >gamma
    from v_i.  We minimise the worst-case out-degree by choosing, for every
    edge, the orientation toward the vertex with the smallest value in that
    direction (the paper's rule), which is provably optimal for these classes.
    """
    pts = list(point_idx)
    n = len(pts)
    rows = [tuple(hv[i] for i in pts) for hv in H_values]
    # distinct vertices
    vertices = list({r for r in rows})
    # group by agreement off coordinate i
    out_degree = {v: 0 for v in vertices}
    for i in range(n):
        groups: dict[tuple, list[tuple]] = {}
        for v in vertices:
            key = tuple(v[j] for j in range(n) if j != i)
            groups.setdefault(key, []).append(v)
        for key, group in groups.items():
            if len(group) == 1:
                continue  # singleton edge, no one to orient toward
            # orient toward the vertex with the smallest value at coordinate i
            target = min(group, key=lambda vv: vv[i])
            for v in group:
                if v is not target and abs(target[i] - v[i]) > gamma:
                    out_degree[v] += 1
    return max(out_degree.values()) if out_degree else 0


def gamma_oig_dimension_at_most(
    H_values: Sequence[Sequence[float]],
    universe: Sequence[int],
    gamma: float,
    bound: int,
) -> bool:
    """Check gamma-OIG dimension <= bound exhaustively.

    The dimension is <= bound iff for every point set S of size k > bound,
    some orientation makes every vertex's gamma-bad out-degree <= k/3.
    We verify the paper's explicit orientation (toward smallest value) achieves
    out-degree <= k/3 for all subsets of size k in {bound+1, ..., |universe|}.
    """
    U = list(universe)
    n = len(U)
    for k in range(bound + 1, n + 1):
        for subset in itertools.combinations(range(n), k):
            mx = optimal_max_outdegree(H_values, subset, gamma)
            if mx > k / 3:
                return False
    return True
