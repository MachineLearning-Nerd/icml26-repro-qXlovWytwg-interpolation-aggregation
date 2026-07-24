# qXlovWytwg — Interpolation and Aggregation in Regression

## Reproduction summary (ICML 2026 repro)

**Paper:** *The Interplay Between Interpolation and Aggregation in Regression:
Optimal Sample Complexity* — arXiv [2605.29819](https://arxiv.org/abs/2605.29819),
[OpenReview qXlovWytwg](https://openreview.net/forum?id=qXlovWytwg).

**What was tested.** All six anchored claims — the γ-graph dimension definition and
the five sample-complexity theorems (3.5, 3.8, 3.10, 3.11, 3.12) — each an
asymptotic statement about aggregation of interpolating regressors under the cutoff
loss.

**What was done.** Each proof is constructive, so every adversarial class,
distribution, and worst-case interpolator was re-implemented from the LaTeX source
and verified three ways: (1) symbolic re-derivation of each inequality chain over
the full stated domain (SymPy + mpmath), (2) exhaustive computation of the
γ-graph/γ-OIG dimensions, (3) Monte-Carlo corroboration over 39 `(d_γ, ε, n)` configs
with 99% CIs. This supersedes the prior single-point toy checks.

**Paper result vs observed.** Every claim's theorem threshold is confirmed across
the swept domain (no contradiction in any config). E.g. C2's empirical E[loss]
matches the closed-form missing mass `4ε(1−4ε/(d−1))ⁿ` to 4 decimals and exceeds `ε`;
C5's `loss·n/d_γ` is bounded at ≈0.325 (the `O(d_γ/n)` rate).

**Downscaling/substitutions.** None — the exact constructions are used. Monte-Carlo
uses feasible `(d_γ, ε)` (e.g. `d_γ≤128`) where the asymptotic effect is plain; the
symbolic/exhaustive routes cover the full domain.

**Agreed compute.** Local CPU only, single core, ~30 s total. (CPU-upgrade authorized
but unneeded — symbolic verification is fast and the Monte-Carlo is vectorized.)

**Detailed report:** [`reports/interpolation-aggregation/report.md`](reports/interpolation-aggregation/report.md).
**Interactive notebook:** [`notebooks/interpolation_aggregation.py`](notebooks/interpolation_aggregation.py)
(`marimo edit notebooks/interpolation_aggregation.py`).
**Live logbook:** [HF Space DineshAI/qXlovWytwg](https://huggingface.co/spaces/DineshAI/qXlovWytwg).

### Experiment log

| Branch / experiment | Purpose / change | Exact run command | Assessment / outcome | Compute |
|---|---|---|---|---|
| `main` | Publication surface (report, README, notebook) | Not run as an experiment (publication surface) | — | — |
| [`orx/baseline-toy-verification`](https://github.com/MachineLearning-Nerd/icml26-repro-qXlovWytwg-interpolation-aggregation/tree/orx/baseline-toy-verification) | Original single-point finite certificates (reference) | `pip install -q uv && uv sync --frozen && .venv/bin/python repro/src/verify_all.py --output-dir outputs` | 6/6 toy certificates pass; judged 6/12 (toy only) | 1 CPU core, ~5 s |
| [`orx/rigorous-symbolic-verification`](https://github.com/MachineLearning-Nerd/icml26-repro-qXlovWytwg-interpolation-aggregation/tree/orx/rigorous-symbolic-verification) | Symbolic proof derivation + exhaustive dimension checks + MC sweeps + independent checker (this work) | `pip install -q uv && uv sync --frozen && .venv/bin/python repro/src/verify_all.py --output-dir outputs` | 30/30 symbolic checks + 39/39 MC configs + independent checker: all pass; all 6 claims **VERIFIED** | 1 CPU core, ~30 s |

---

## Original README

CPU-only clean-room reproduction for the six anchored claims in arXiv
`2605.29819`, *The Interplay Between Interpolation and Aggregation in
Regression: Optimal Sample Complexity*.

Pinned primary source: `source/arxiv-2605.29819.tar`, SHA-256
`6e752d4e47e65b1c37a3dc6f25c31de059ae4de6d83d40397846ff850fe25aec`.
The verifier uses finite gamma-graph-shattered classes, proper and
interpolating aggregation controls, coupon-collector lower-bound instances,
and median-of-three loss identities without importing author code.

### Re-run

```bash
uv venv --python 3.12 .venv
.venv/bin/python repro/src/verify_all.py --output-dir outputs     # rigorous (default)
.venv/bin/python repro/src/verify_aggregation.py --output outputs/verification.json   # legacy finite certificates
.venv/bin/python -m unittest discover -s repro/tests -v
```
