# ICML 2026 reproduction audit: interpolation and aggregation in regression

Independent, source-pinned reconstruction of *The Interplay Between
Interpolation and Aggregation in Regression: Optimal Sample Complexity* by
Mikael Møller Høgsgaard, Kasper Green Larsen, and Liang-Yu Zou.

## Status

**Scoped result: 6/6 claim contracts pass.**

**Paper-level result: INCONCLUSIVE.**

The six `SCOPED_PASS` labels mean that the repository's stated symbolic,
exhaustive, Monte-Carlo, and independent-checker contracts pass. They do not
turn finite experiments into proofs of universally quantified asymptotic
theorems, and this repository is not a Lean/Coq formalization.

The audit is pinned to:

- Paper: [arXiv:2605.29819](https://arxiv.org/abs/2605.29819) (current page v2)
- OpenReview: [qXlovWytwg](https://openreview.net/forum?id=qXlovWytwg)
- Local source archive: [`source/arxiv-2605.29819.tar`](source/arxiv-2605.29819.tar)
- Source SHA-256: `6e752d4e47e65b1c37a3dc6f25c31de059ae4de6d83d40397846ff850fe25aec`
- Historical evaluator record: the earlier toy state was judged `6/12`; this
  repository does not claim a new judge score.

## What the paper studies

The paper studies realizable regression when individual hypotheses interpolate
their samples. Its central complexity measure is the γ-graph dimension. The
paper shows that proper aggregation has a `Ω(d_γ/ε)` lower bound, finite
interpolating aggregation can be separated from general learning, median-of-
three aggregation reaches an `O(d_γ/ε)` rate, and proper learning can pay an
additional `log(1/ε)` factor.

## Claim-to-evidence ledger

The evidence path is:

```text
pinned LaTeX source → clean-room construction → symbolic/exhaustive checker
→ finite corroboration → independent raw-output checker → committed gate
```

| Claim | Paper anchor | How the claim is produced | Scoped result and boundary |
| --- | --- | --- | --- |
| C1 | Definitions 3.1–3.2: γ-graph dimension. | `repro/src/rigorous/c1_gamma_graph.py` builds the source construction and exhaustively checks shattering patterns and the no-superdimension condition; `rigorous/constructions.py` supplies the dimension routines. | **SCOPED_PASS.** Exact on the finite constructed classes; not a general theorem prover. |
| C2 | Theorem 3.5: proper interpolator-based aggregation needs `Ω(d_γ/ε)`. | `rigorous/c2_proper_lower.py` reconstructs the Markov chain and exact missing mass `4ε(1−4ε/(d−1))ⁿ`; `monte_carlo.py` checks 12 configurations; `independent_check.py` recomputes the threshold. | **SCOPED_PASS.** The hard distribution and algebra agree; finite sweeps do not prove the universal quantifiers. |
| C3 | Theorem 3.8: finite interpolating aggregation remains `Ω(d_γ/ε)` while general learners can do better. | `rigorous/c3_finite_agg.py` constructs `H^{γ,d}`, exhaustively checks γ-graph/OIG dimensions, and reconstructs the lower-bound chain; 6 Monte-Carlo configurations and the independent checker corroborate it. | **SCOPED_PASS.** The finite construction is checked; the general-learner comparison is represented by the theorem's stated asymptotic argument, not a paper-scale benchmark. |
| C4 | Theorem 3.10: no finite interpolating aggregation achieves non-trivial loss for a suitable class. | `rigorous/c4_infinite.py` checks the large-universe inequality over 18 parameter cases and the split-space construction; `monte_carlo.py` checks 6 cases. | **SCOPED_PASS.** The construction and inequalities pass; the universal impossibility theorem is not independently formalized. |
| C5 | Theorem 3.11: median of three achieves `O(d_γ/n)`. | `rigorous/c5_median_three.py` checks `q²(3−2q) ≤ 3q²`, the `Σ i²/2ⁱ = 6` series, and the proof constants; exact median-loss sweeps cover 12 configurations, with independent max ratio `0.3248`. | **SCOPED_PASS.** The proof algebra and finite construction support the rate; finite loss curves are corroboration. |
| C6 | Theorem 3.12: proper learning pays `Ω((d_γ/ε) log(1/ε))`. | `rigorous/c6_proper_learner.py` checks harmonic-sum and variance bounds plus the coupon-collector threshold; `monte_carlo.py` checks 3 cases and `independent_check.py` verifies increasing separation ratios. | **SCOPED_PASS.** The logarithmic factor is reproduced on the stated test domain; no foundational proof of the theorem is claimed. |

Machine-readable results are committed in:

- [`outputs/publication_gate.json`](outputs/publication_gate.json) — explicit
  scoped gate and paper-level boundary.
- [`outputs/rigorous_verification.json`](outputs/rigorous_verification.json) —
  30 symbolic/exhaustive checks.
- [`outputs/mc/monte_carlo_results.json`](outputs/mc/monte_carlo_results.json) —
  39 finite corroboration configurations with 99% intervals.
- [`outputs/independent_check.json`](outputs/independent_check.json) — separate
  raw-output checks.
- [`outputs/verification.json`](outputs/verification.json) — corrected legacy
  finite certificates retained for comparison.

## Repository map

- `repro/src/verify_all.py` — rigorous fixed entrypoint.
- `repro/src/rigorous/` — one clean-room verifier per claim plus shared
  constructions and evidence helpers.
- `repro/src/monte_carlo.py` — finite corroboration sweeps.
- `repro/src/independent_check.py` — independent checker over committed raw data.
- `repro/src/verify_aggregation.py` — historical six-certificate baseline.
- `repro/src/run_publication_gate.py` — fail-closed scoped publication gate.
- `repro/tests/test_aggregation.py` — legacy and rigorous regression tests.
- `reports/interpolation-aggregation/` — detailed report and figures.
- `notebooks/interpolation_aggregation.py` — explanatory marimo notebook.
- `source/` — pinned paper source and archive.
- [`BRANCH_AUDIT.md`](BRANCH_AUDIT.md) — historical branch roles and merge
  disposition.

## Reproduce

Use Python 3.12 and the committed lockfile:

```bash
uv sync --frozen
uv run python repro/src/run_publication_gate.py
```

The gate runs the rigorous symbolic/exhaustive reconstruction, Monte-Carlo
corroboration, independent checker, and unit tests. It refreshes the committed
JSON evidence and exits non-zero on a failed scoped contract.

## Branch policy and history

The research campaign used two branches:

- `orx/baseline-toy-verification` — original environment and six finite
  certificates. Its approach is retained as `verify_aggregation.py` and the
  historical output; its standalone tip was superseded by the rigorous audit.
- `orx/rigorous-symbolic-verification` — source-grounded constructions, 30
  symbolic/exhaustive checks, 39 Monte-Carlo configurations, independent
  checker, report, and raw evidence. This branch was merged into `main`.

The ancestry check and final disposition are recorded in
[`BRANCH_AUDIT.md`](BRANCH_AUDIT.md). After publication, the old `orx/*` refs
are removed so the public repository keeps only `main`.

The intended final repository name is
`icml26-interpolation-aggregation-regression`.

## Evidence limitations

- Symbolic checks reconstruct the proof algebra and its stated inequalities;
  they are not a proof-assistant formalization.
- Exhaustive dimension checks cover finite constructions and selected finite
  universes, not every hypothesis class in the theorem statements.
- Monte-Carlo intervals corroborate exact constructions but cannot establish
  asymptotic or universal claims.
- C3 relies on the paper's stated general-learner comparison rather than an
  independent implementation of every learner class.
- No author code or external dataset is used; the paper is theoretical.

## Citation

```bibtex
@article{hogsgard2026interplay,
  title         = {The Interplay Between Interpolation and Aggregation in Regression: Optimal Sample Complexity},
  author        = {Mikael M{\o}ller H{\o}gsgaard and Kasper Green Larsen and Liang-Yu Zou},
  journal       = {arXiv preprint arXiv:2605.29819},
  year          = {2026},
  eprint        = {2605.29819},
  archivePrefix = {arXiv},
  primaryClass  = {cs.LG}
}
```

## Thank you

Thank you to Mikael Møller Høgsgaard, Kasper Green Larsen, and Liang-Yu Zou
for making this theoretical work and its source available. This repository is
an independent reconstruction and audit, not the authors' official codebase.
