# qXlovWytwg — Interpolation and Aggregation in Regression

CPU-only clean-room reproduction for the six anchored claims in arXiv
`2605.29819`, *The Interplay Between Interpolation and Aggregation in
Regression: Optimal Sample Complexity*.

Pinned primary source: `source/arxiv-2605.29819.tar`, SHA-256
`6e752d4e47e65b1c37a3dc6f25c31de059ae4de6d83d40397846ff850fe25aec`.
The verifier will use finite gamma-graph-shattered classes, proper and
interpolating aggregation controls, coupon-collector lower-bound instances,
and median-of-three loss identities without importing author code.

## Result

The fail-closed gate passes all six claims and two tests. Independent finite
checks enumerate 32 gamma-shattering patterns; calculate a proper-aggregation
hard-distribution cutoff loss of `0.294895 > 1/64`; establish the
finite-interpolating zero-union error fraction `0.95`; verify the source's
large-universe inequality (`0.9825625 >= 0.95`); evaluate 90 exact
median-of-three distributions; and confirm the proper-learner logarithmic
factor grows from `1.278x` to `7.034x` over decreasing epsilon values.

Negative controls explicitly separate an interpolating mean (`0.5` from inputs
`0,1`) from a proper rule, and retain the source's required pair-event bound
for median-of-three rather than assuming an invalid pointwise improvement over
one interpolator.

## Re-run

```bash
uv venv --python 3.12 .venv
.venv/bin/python repro/src/verify_aggregation.py --output outputs/verification.json
.venv/bin/python -m unittest discover -s repro/tests -v
.venv/bin/python repro/src/run_publication_gate.py
```
