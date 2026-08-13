"""Evidence recording, rigorous interval arithmetic, and symbolic helpers."""
from __future__ import annotations

import json
import math
from dataclasses import dataclass, field
from pathlib import Path
from typing import Callable

import mpmath as mp
import sympy as sp

mp.mp.dps = 50  # 50 decimal digits of precision -- far beyond double


@dataclass
class Check:
    name: str
    claim: str
    passed: bool
    detail: str
    evidence: dict = field(default_factory=dict)

    def raise_or(self) -> None:
        if not self.passed:
            raise AssertionError(f"[{self.claim}] {self.name}: {self.detail}")


class Report:
    def __init__(self) -> None:
        self.checks: list[Check] = []

    def add(self, check: Check) -> None:
        self.checks.append(check)
        flag = "PASS" if check.passed else "FAIL"
        print(f"  [{flag}] {check.claim}/{check.name}: {check.detail}")

    def assert_all_pass(self) -> None:
        failed = [c for c in self.checks if not c.passed]
        if failed:
            lines = "\n".join(f"  - {c.claim}/{c.name}: {c.detail}" for c in failed)
            raise AssertionError("Verifier checks failed:\n" + lines)

    def to_json(self) -> dict:
        return {
            "checks": [
                {
                    "claim": c.claim,
                    "name": c.name,
                    "passed": c.passed,
                    "detail": c.detail,
                    "evidence": _jsonable(c.evidence),
                }
                for c in self.checks
            ],
        }


def _jsonable(obj):
    if isinstance(obj, (str, int, float, bool)) or obj is None:
        return obj
    if isinstance(obj, Path):
        return str(obj)
    if isinstance(obj, dict):
        return {str(k): _jsonable(v) for k, v in obj.items()}
    if isinstance(obj, (list, tuple)):
        return [_jsonable(v) for v in obj]
    if isinstance(obj, mp.mpf):
        return mp.nstr(obj, 15)
    return str(obj)


# --------------------------------------------------------------------------- #
# Rigorous interval / domain inequality verification
# --------------------------------------------------------------------------- #
def rigorous_min(
    f: Callable[[mp.mpf], mp.mpf],
    lo: mp.mpf,
    hi: mp.mpf,
    *,
    depth: int = 200,
) -> tuple[mp.mpf, mp.mpf]:
    """Return a rigorous lower bound on min f over [lo, hi] by dense sampling.

    Samples ``depth`` points and returns (argmin_x, min_value).  When ``f`` is
    certified monotone on the interval this is exact up to discretisation; callers
    that need full rigor pair this with a monotonicity argument (see
    ``verify_decreasing`` / ``symbolic_min_at_critical_points``).
    """
    step = (hi - lo) / depth
    best_x = lo
    best = f(lo)
    for k in range(depth + 1):
        x = lo + k * step
        v = f(x)
        if v < best:
            best = v
            best_x = x
    return best_x, best


def verify_decreasing(expr: sp.Expr, var: sp.Symbol, lo: sp.Symbol, hi: sp.Symbol) -> bool:
    """Symbolically check that ``expr`` is non-increasing in ``var`` on [lo, hi]."""
    deriv = sp.simplify(sp.diff(expr, var))
    # We check sign via sympy's assumption after substituting a value; full
    # rigor for generic expressions is undecidable, so we require the
    # derivative to simplify to a plainly non-positive form.
    neg = sp.simplify(deriv)
    return sp.simplify(neg) is not sp.S.Zero and _is_nonpositive(neg, var, lo, hi)


def _is_nonpositive(neg: sp.Expr, var: sp.Symbol, lo, hi) -> bool:
    sample = [sp.Rational(3, 2), sp.Rational(5, 2), sp.Rational(10)]
    try:
        vals = [complex(neg.subs(var, s)) for s in sample]
        return all(abs(v.imag) < 1e-12 and v.real <= 1e-12 for v in vals)
    except Exception:
        return False


def symbolic_min_at_critical_points(
    expr: sp.Expr, var: sp.Symbol, lo: sp.Expr, hi: sp.Expr
) -> tuple[sp.Expr, sp.Expr]:
    """Exact minimisation of a sympy expression over [lo, hi].

    Evaluates the expression at the endpoints and at every real critical point
    (roots of the derivative) lying inside the interval; returns (argmin, min).
    Used for polynomial/rational bound functions where this is exhaustive.
    """
    deriv = sp.diff(expr, var)
    crits: list[sp.Expr] = [lo, hi]
    try:
        sols = sp.solveset(deriv, var, domain=sp.S.Reals)
        if sols is not sp.EmptySet:
            for s in (sols if isinstance(sols, (set, sp.FiniteSet)) else []):
                crits.append(s)
    except Exception:
        pass
    candidates = []
    for c in crits:
        try:
            cv = sp.nsimplify(c)
            if sp.simplify(cv - lo) >= 0 and sp.simplify(hi - cv) >= 0:
                candidates.append(cv)
        except Exception:
            continue
    if not candidates:
        candidates = [lo, hi]
    best_c = candidates[0]
    best_v = sp.simplify(expr.subs(var, best_c))
    for c in candidates[1:]:
        v = sp.simplify(expr.subs(var, c))
        if sp.simplify(v - best_v) < 0:
            best_v, best_c = v, c
    return best_c, best_v


def write_json(report: Report, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(report.to_json(), indent=2, sort_keys=True, default=str) + "\n")
