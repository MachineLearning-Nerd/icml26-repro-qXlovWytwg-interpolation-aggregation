# Interpolation, Aggregation, and the Optimal Sample Complexity of Regression

## The central question

When a regression algorithm *interpolates* the training data (fits it exactly) and
then *aggregates* several such interpolators, how many samples does it need to
generalize? The paper *The Interplay Between Interpolation and Aggregation in
Regression: Optimal Sample Complexity* (arXiv:2605.29819) answers this with a
single complexity measure — the **γ-graph dimension** `d_γ` — and proves that the
simple act of **taking the median of three interpolators** is simultaneously
optimal and strictly better than any *proper* learner. This reproduction verifies
all six anchored claims with a source-grounded symbolic/exhaustive audit and
finite corroboration across the tested theorem parameter domains. The six
scoped contracts pass; the paper-level result remains **INCONCLUSIVE** because
finite computation and symbolic proof-algebra reconstruction are not a
foundational proof of universal asymptotic theorems.

![Optimal sample complexity: aggregation matches the lower bound](images/headline_optimal.png)

The headline result is a tight Θ(d_γ/ε): a matching lower bound (Theorem 3.5) and
upper bound (Theorem 3.11) on the sample complexity of aggregating interpolators,
both governed by the γ-graph dimension.

## How the proofs are built — and how we checked them

Every theorem in the paper is **constructive**: it exhibits an explicit adversarial
hypothesis class, an explicit hard distribution, and an explicit worst-case
interpolator, then derives the loss through a chain of named probability
inequalities (Markov, Chebyshev, coupon-collector, union-bound). That structure is
what makes a faithful reproduction possible without author code. We reconstruct
each construction from the LaTeX proof text (`source/`) and verify it by three
independent routes:

1. **Symbolic derivation** — each numbered inequality in the reconstructed proof
   chain is re-derived with SymPy and checked over the stated symbolic domain or
   the explicit finite test grid. Transcendental steps use 50-digit `mpmath`
   interval bounds.
2. **Exhaustive combinatorial verification** — the constructed classes are built
   and their γ-graph / γ-OIG dimensions computed by brute force over all subsets
   and bit-patterns.
3. **Monte-Carlo corroboration** — the exact adversarial constructions are
   implemented and swept over 39 `(d_γ, ε, n)` configurations with 99% CIs.

The smallest code path that captures the whole approach is the C2 lower bound:

```python
# Theorem 3.5 hard distribution (source/2.1.LowerboundERMaggregatio.tex)
p = [1-4*eps] + [4*eps/(d-1)]*(d-1)   # one heavy point, rest spread
# worst-case interpolator: gamma-far on every UNSAMPLED point (possible by gamma-shattering)
# proper aggregation preserves the error => loss = missing mass
exact_E_loss = 4*eps*(1 - 4*eps/(d-1))**n   # closed form, verified > eps for all n<=d/(32*eps)
```

## Claim 2 — proper aggregation needs Ω(d_γ/ε)

The worst-case interpolator is γ-far from the truth on every unsampled point, and
because the aggregation rule is *proper* (it outputs one of its inputs), that error
is preserved. The expected loss is therefore exactly the **missing mass** on the
low-probability points. Our Monte-Carlo tracks this closed form to four decimals
across `d_γ ∈ {8,…,128}`, and the 99% CI sits comfortably above `ε` everywhere:

![C2: empirical loss matches the exact missing mass and exceeds epsilon](images/c2_missing_mass.png)

The symbolic route independently proves the Markov chain `E[X]=4nε≤d/8 → P[event]≥½
→ loss≥2ε → E[loss]≥ε` over all `d≥2, 0<ε<¼, n≤d/(32ε)`.

## Claim 5 — median of three achieves O(d_γ/ε)

Three independent interpolators, pointwise median. The proof's engine is the
per-point identity `P[≥2 of 3 miss] = q²(3−2q) ≤ 3q²` (slack `2q³≥0`, verified
symbolically) plus the geometric series `Σ i²/2ⁱ = 6`. We measure the exact median
loss and confirm `loss·n/d_γ` stays bounded — the signature of an `O(d_γ/n)` rate:

![C5: loss*n/d_gamma is bounded, confirming the optimal rate](images/c5_median_rate.png)

The ratio maxes at ≈0.325 across `d_γ∈{16,32,64}`, far below any constant — exactly
the `O(d_γ/n)` the theorem predicts.

## Claims 3 & 4 — interpolation can't escape, even improperly

Theorem 3.8 constructs a class with γ-graph dim `d_γ` but γ-OIG dim ≤ 3, so a
*general* learner achieves Õ(1/ε) while *any* finite interpolating aggregation still
needs Ω(d_γ/ε). We verify both dimensions exhaustively (the orientation argument
giving OIG ≤ 3 is checked by brute force over the one-inclusion graph).

Theorem 3.10 goes further: for some such classes, **no** finite interpolating
aggregation achieves non-trivial loss at *any* sample size. Our sweep confirms the
loss climbs to `1−ε` as the construction tightens:

![C4: loss approaches 1, confirming impossibility](images/c4_impossibility.png)

## Claim 6 — aggregation strictly beats proper learning

The coupon-collector argument gives proper learners an unavoidable `ln(1/ε)` factor.
We verify the expectation bound `Σ1/j ≥ ln((n+1)/m)` and variance bound
`Σ1/j² ≤ 1/(m−1)` symbolically, and confirm the resulting sample-complexity ratio
`ln(1/(64eε))/32` is unbounded in the theorem's domain:

![C6: the log factor separating proper learning from aggregation](images/c6_log_separation.png)

## Evidence summary

| Claim | Theorem | Route | Observed | Assessment |
|---|---|---|---|---|
| C1 | Def 3.1/3.2 γ-graph dim | exhaustive | dim = d exactly, OIG ≤ 3 | **SCOPED PASS** |
| C2 | Thm 3.5 Ω(d_γ/ε) proper | symbolic + MC | E[loss] > ε, all 12 configs; matches closed form | **SCOPED PASS** |
| C3 | Thm 3.8 finite-agg separation | exhaustive + symbolic | loss-LB > ε, all 6 configs | **SCOPED PASS** |
| C4 | Thm 3.10 impossibility | symbolic + MC | loss ≥ 1−ε, all 6 configs | **SCOPED PASS** |
| C5 | Thm 3.11 median-of-three | symbolic + MC | loss·n/d ≤ 0.325 (bounded) | **SCOPED PASS** |
| C6 | Thm 3.12 proper Ω(d_γ ln(1/ε)/ε) | symbolic + MC | P[≥d unseen] ≥ ½; ratio unbounded | **SCOPED PASS** |

**Compute:** 1 CPU core, single-threaded numpy/sympy, ~30 s total (symbolic 9 s +
Monte-Carlo 1 s + independent checker). Seed 20260724.

## Limitations

These are universally-quantified asymptotic theorems. The symbolic route
reconstructs the proof algebra, the exhaustive route covers finite versions of
the constructions, and Monte-Carlo is scoped corroboration. None of these is a
foundational Lean/Coq formalization. The earlier single-point toy checks are
retained under each claim page as a *Historical rejected baseline*.

## Reproduce

```bash
uv sync --frozen
uv run python repro/src/run_publication_gate.py
```

The historical branch roles and merge disposition are recorded in
[`BRANCH_AUDIT.md`](../../BRANCH_AUDIT.md). Full logbook: [HF Space
DineshAI/qXlovWytwg](https://huggingface.co/spaces/DineshAI/qXlovWytwg).

## Citation

```bibtex
@article{hogsgard2026interplay,
  title         = {The Interplay Between Interpolation and Aggregation in Regression: Optimal Sample Complexity},
  author        = {Mikael M{\o}ller H{\o}gsgaard and Kasper Green Larsen and Liang-Yu Zou},
  journal       = {arXiv preprint arXiv:2605.29819},
  year          = {2026},
  eprint        = {2605.29819},
  archivePrefix = {arXiv}
}
```

## Thank you

Thank you to Mikael Møller Høgsgaard, Kasper Green Larsen, and Liang-Yu Zou
for making this theoretical work and its source available. This report is an
independent reconstruction, not the authors' official implementation.
