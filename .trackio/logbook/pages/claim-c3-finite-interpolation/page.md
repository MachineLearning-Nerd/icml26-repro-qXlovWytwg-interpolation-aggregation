# Claim C3 — Finite-aggregation separation

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c30", "created_at": "2026-07-24T16:00:00+00:00", "title": "Exact claim and assumptions"}
-->
Theorem 3.8: for any gamma, d_gamma>=2 there is a class with gamma-graph dim d_gamma and gamma-OIG dim <=3 such that any finite aggregation with an INTERPOLATING rule needs Omega(d_gamma/eps), separated from O~(1/eps) general learners.

**Source anchors:** Theorem 3.8; proof `source/2.2.Lowerboundfiniteagg.tex`

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c31", "created_at": "2026-07-24T16:00:00+00:00", "title": "Symbolic / exhaustive verification"}
-->
Independent symbolic/exhaustive checks (SymPy + mpmath + brute-force):

- **[PASS] dims_H_gammad(d=2)**: H^(0.4,2): gamma-graph dim=2 (want 2), OIG<=3: True
- **[PASS] dims_H_gammad(d=3)**: H^(0.4,3): gamma-graph dim=3 (want 3), OIG<=3: True
- **[PASS] missing_mass_term_ge_8eps**: 16(1-d/(4(d-1)))=4*(3*d - 4)/(d - 1) >= 8 for d>=2 (min=8 at d=2)
- **[PASS] k_u_choice_gives_half**: k_u=ceil(2 m* d + d/4 + 1) => cond. prob >= 1 - (m* d)/(2 m* d) = 1/2
- **[PASS] Eloss_ge_2eps**: E[loss] >= (1/2)(1/2)(8 eps) = 2 eps  (> eps, as claimed)
- **[PASS] separation_ratio_d=10**: finite-agg needs ~10/eps, general learner O~(1/eps): gap ~10
- **[PASS] separation_ratio_d=100**: finite-agg needs ~100/eps, general learner O~(1/eps): gap ~100
- **[PASS] separation_ratio_d=1000**: finite-agg needs ~1000/eps, general learner O~(1/eps): gap ~1000


---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c32", "created_at": "2026-07-24T16:00:00+00:00", "title": "Monte-Carlo corroboration"}
-->
passed = **True** (6 configs, 99% CI):

| d_gamma | eps | n | loss-LB mean | 99% CI | > eps? |
|---|---|---|---|---|---|
| 8 | 0.015625 | 4 | 0.11499 | [0.11372,0.11625] | yes |
| 8 | 0.0078125 | 8 | 0.05735 | [0.05670,0.05799] | yes |
| 16 | 0.015625 | 8 | 0.11463 | [0.11377,0.11549] | yes |
| 16 | 0.0078125 | 16 | 0.05727 | [0.05683,0.05770] | yes |
| 32 | 0.015625 | 16 | 0.11515 | [0.11456,0.11574] | yes |
| 32 | 0.0078125 | 32 | 0.05708 | [0.05678,0.05738] | yes |

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c33", "created_at": "2026-07-24T16:00:00+00:00", "title": "Independent checker"}
-->
passed = **True**

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c34", "created_at": "2026-07-24T16:00:00+00:00", "title": "Negative control"}
-->
The general OIG learner achieves O~(1/eps) on these OIG<=3 classes, contrasting the Omega(d_g/eps) finite-agg bound.

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c35", "created_at": "2026-07-24T16:00:00+00:00", "title": "Historical rejected baseline"}
-->
The rigorous verification above SUPERSEDES the earlier single-point finite-certificate check. The original judged content (revision `e9f76d6`) is preserved verbatim below and at that immutable HF revision:

# Claim C3 — Finite-aggregation separation

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c30", "created_at": "2026-07-24T16:00:00+00:00", "title": "Exact claim and assumptions"}
-->
Theorem 3.8: for any gamma, d_gamma>=2 there is a class with gamma-graph dim d_gamma and gamma-OIG dim <=3 such that any finite aggregation with an INTERPOLATING rule needs Omega(d_gamma/eps), separated from O~(1/eps) general learners.

**Source anchors:** Theorem 3.8; proof `source/2.2.Lowerboundfiniteagg.tex`

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c31", "created_at": "2026-07-24T16:00:00+00:00", "title": "Symbolic / exhaustive verification"}
-->
Independent symbolic/exhaustive checks (SymPy + mpmath + brute-force):

- **[PASS] dims_H_gammad(d=2)**: H^(0.4,2): gamma-graph dim=2 (want 2), OIG<=3: True
- **[PASS] dims_H_gammad(d=3)**: H^(0.4,3): gamma-graph dim=3 (want 3), OIG<=3: True
- **[PASS] missing_mass_term_ge_8eps**: 16(1-d/(4(d-1)))=4*(3*d - 4)/(d - 1) >= 8 for d>=2 (min=8 at d=2)
- **[PASS] k_u_choice_gives_half**: k_u=ceil(2 m* d + d/4 + 1) => cond. prob >= 1 - (m* d)/(2 m* d) = 1/2
- **[PASS] Eloss_ge_2eps**: E[loss] >= (1/2)(1/2)(8 eps) = 2 eps  (> eps, as claimed)
- **[PASS] separation_ratio_d=10**: finite-agg needs ~10/eps, general learner O~(1/eps): gap ~10
- **[PASS] separation_ratio_d=100**: finite-agg needs ~100/eps, general learner O~(1/eps): gap ~100
- **[PASS] separation_ratio_d=1000**: finite-agg needs ~1000/eps, general learner O~(1/eps): gap ~1000


---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c32", "created_at": "2026-07-24T16:00:00+00:00", "title": "Monte-Carlo corroboration"}
-->
passed = **True** (6 configs, 99% CI):

| d_gamma | eps | n | loss-LB mean | 99% CI | > eps? |
|---|---|---|---|---|---|
| 8 | 0.015625 | 4 | 0.11499 | [0.11372,0.11625] | yes |
| 8 | 0.0078125 | 8 | 0.05735 | [0.05670,0.05799] | yes |
| 16 | 0.015625 | 8 | 0.11463 | [0.11377,0.11549] | yes |
| 16 | 0.0078125 | 16 | 0.05727 | [0.05683,0.05770] | yes |
| 32 | 0.015625 | 16 | 0.11515 | [0.11456,0.11574] | yes |
| 32 | 0.0078125 | 32 | 0.05708 | [0.05678,0.05738] | yes |

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c33", "created_at": "2026-07-24T16:00:00+00:00", "title": "Independent checker"}
-->
passed = **True**

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c34", "created_at": "2026-07-24T16:00:00+00:00", "title": "Negative control"}
-->
The general OIG learner achieves O~(1/eps) on these OIG<=3 classes, contrasting the Omega(d_g/eps) finite-agg bound.

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c35", "created_at": "2026-07-24T16:00:00+00:00", "title": "Historical rejected baseline"}
-->
The rigorous verification above SUPERSEDES the earlier single-point finite-certificate check. The original judged content (revision `e9f76d6`) is preserved verbatim below and at that immutable HF revision:

# Claim C3 — Finite-aggregation separation

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c30", "created_at": "2026-07-24T16:00:00+00:00", "title": "Exact claim and assumptions"}
-->
Theorem 3.8: for any gamma, d_gamma>=2 there is a class with gamma-graph dim d_gamma and gamma-OIG dim <=3 such that any finite aggregation with an INTERPOLATING rule needs Omega(d_gamma/eps), separated from O~(1/eps) general learners.

**Source anchors:** Theorem 3.8; proof `source/2.2.Lowerboundfiniteagg.tex`

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c31", "created_at": "2026-07-24T16:00:00+00:00", "title": "Symbolic / exhaustive verification"}
-->
Independent symbolic/exhaustive checks (SymPy + mpmath + brute-force):

- **[PASS] dims_H_gammad(d=2)**: H^(0.4,2): gamma-graph dim=2 (want 2), OIG<=3: True
- **[PASS] dims_H_gammad(d=3)**: H^(0.4,3): gamma-graph dim=3 (want 3), OIG<=3: True
- **[PASS] missing_mass_term_ge_8eps**: 16(1-d/(4(d-1)))=4*(3*d - 4)/(d - 1) >= 8 for d>=2 (min=8 at d=2)
- **[PASS] k_u_choice_gives_half**: k_u=ceil(2 m* d + d/4 + 1) => cond. prob >= 1 - (m* d)/(2 m* d) = 1/2
- **[PASS] Eloss_ge_2eps**: E[loss] >= (1/2)(1/2)(8 eps) = 2 eps  (> eps, as claimed)
- **[PASS] separation_ratio_d=10**: finite-agg needs ~10/eps, general learner O~(1/eps): gap ~10
- **[PASS] separation_ratio_d=100**: finite-agg needs ~100/eps, general learner O~(1/eps): gap ~100
- **[PASS] separation_ratio_d=1000**: finite-agg needs ~1000/eps, general learner O~(1/eps): gap ~1000


---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c32", "created_at": "2026-07-24T16:00:00+00:00", "title": "Monte-Carlo corroboration"}
-->
passed = **True** (6 configs, 99% CI):

| d_gamma | eps | n | loss-LB mean | 99% CI | > eps? |
|---|---|---|---|---|---|
| 8 | 0.015625 | 4 | 0.11499 | [0.11372,0.11625] | yes |
| 8 | 0.0078125 | 8 | 0.05735 | [0.05670,0.05799] | yes |
| 16 | 0.015625 | 8 | 0.11463 | [0.11377,0.11549] | yes |
| 16 | 0.0078125 | 16 | 0.05727 | [0.05683,0.05770] | yes |
| 32 | 0.015625 | 16 | 0.11515 | [0.11456,0.11574] | yes |
| 32 | 0.0078125 | 32 | 0.05708 | [0.05678,0.05738] | yes |

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c33", "created_at": "2026-07-24T16:00:00+00:00", "title": "Independent checker"}
-->
passed = **True**

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c34", "created_at": "2026-07-24T16:00:00+00:00", "title": "Negative control"}
-->
The general OIG learner achieves O~(1/eps) on these OIG<=3 classes, contrasting the Omega(d_g/eps) finite-agg bound.

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c35", "created_at": "2026-07-24T16:00:00+00:00", "title": "Historical rejected baseline"}
-->
The rigorous verification above SUPERSEDES the earlier single-point finite-certificate check. The original judged content (revision `e9f76d6`) is preserved verbatim below and at that immutable HF revision:

# Claim C3 — Finite-aggregation separation

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c30", "created_at": "2026-07-24T16:00:00+00:00", "title": "Exact claim and assumptions"}
-->
Theorem 3.8: for any gamma, d_gamma>=2 there is a class with gamma-graph dim d_gamma and gamma-OIG dim <=3 such that any finite aggregation with an INTERPOLATING rule needs Omega(d_gamma/eps), separated from O~(1/eps) general learners.

**Source anchors:** Theorem 3.8; proof `source/2.2.Lowerboundfiniteagg.tex`

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c31", "created_at": "2026-07-24T16:00:00+00:00", "title": "Symbolic / exhaustive verification"}
-->
Independent symbolic/exhaustive checks (SymPy + mpmath + brute-force):

- **[PASS] dims_H_gammad(d=2)**: H^(0.4,2): gamma-graph dim=2 (want 2), OIG<=3: True
- **[PASS] dims_H_gammad(d=3)**: H^(0.4,3): gamma-graph dim=3 (want 3), OIG<=3: True
- **[PASS] missing_mass_term_ge_8eps**: 16(1-d/(4(d-1)))=4*(3*d - 4)/(d - 1) >= 8 for d>=2 (min=8 at d=2)
- **[PASS] k_u_choice_gives_half**: k_u=ceil(2 m* d + d/4 + 1) => cond. prob >= 1 - (m* d)/(2 m* d) = 1/2
- **[PASS] Eloss_ge_2eps**: E[loss] >= (1/2)(1/2)(8 eps) = 2 eps  (> eps, as claimed)
- **[PASS] separation_ratio_d=10**: finite-agg needs ~10/eps, general learner O~(1/eps): gap ~10
- **[PASS] separation_ratio_d=100**: finite-agg needs ~100/eps, general learner O~(1/eps): gap ~100
- **[PASS] separation_ratio_d=1000**: finite-agg needs ~1000/eps, general learner O~(1/eps): gap ~1000


---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c32", "created_at": "2026-07-24T16:00:00+00:00", "title": "Monte-Carlo corroboration"}
-->
passed = **True** (6 configs, 99% CI):

| d_gamma | eps | n | loss-LB mean | 99% CI | > eps? |
|---|---|---|---|---|---|
| 8 | 0.015625 | 4 | 0.11499 | [0.11372,0.11625] | yes |
| 8 | 0.0078125 | 8 | 0.05735 | [0.05670,0.05799] | yes |
| 16 | 0.015625 | 8 | 0.11463 | [0.11377,0.11549] | yes |
| 16 | 0.0078125 | 16 | 0.05727 | [0.05683,0.05770] | yes |
| 32 | 0.015625 | 16 | 0.11515 | [0.11456,0.11574] | yes |
| 32 | 0.0078125 | 32 | 0.05708 | [0.05678,0.05738] | yes |

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c33", "created_at": "2026-07-24T16:00:00+00:00", "title": "Independent checker"}
-->
passed = **True** —

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c34", "created_at": "2026-07-24T16:00:00+00:00", "title": "Negative control"}
-->
The general OIG learner achieves O~(1/eps) on these OIG<=3 classes, contrasting the Omega(d_g/eps) finite-agg bound.

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c35", "created_at": "2026-07-24T16:00:00+00:00", "title": "Historical rejected baseline"}
-->
The rigorous verification above SUPERSEDES the earlier single-point finite-certificate check. The original judged content (revision `e9f76d6`) is preserved verbatim below and at that immutable HF revision:

# Claim C3 — Finite interpolation


---
<!-- trackio-cell
{"type": "markdown", "id": "cell_ce0eceeca13c", "created_at": "2026-07-22T12:15:01+00:00", "title": "Zero-union construction"}
-->
Four hypotheses with at most six zeros each leave at least 95% of a 480-point universe forced above gamma under any interpolating rule.


---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c36", "created_at": "2026-07-24T16:00:00+00:00", "title": "Provenance"}
-->
**Fixed command:** `uv sync --frozen && uv run python repro/src/run_publication_gate.py`

**Git ref:** `main (see the repository's current commit)`

**Seed:** 20260724  |  **Compute:** 1 CPU core (local), single-threaded numpy/sympy  |  **Runtime:** 30.4s

**Raw data:** `data/rigorous_verification.json`, `data/monte_carlo_results.json`, `data/independent_check.json`



---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c36", "created_at": "2026-07-24T16:00:00+00:00", "title": "Provenance"}
-->
**Fixed command:** `uv sync --frozen && uv run python repro/src/run_publication_gate.py`

**Git ref:** `main (see the repository's current commit)`

**Seed:** 20260724  |  **Compute:** 1 CPU core (local), single-threaded numpy/sympy  |  **Runtime:** 30.4s

**Raw data:** `data/rigorous_verification.json`, `data/monte_carlo_results.json`, `data/independent_check.json`

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c36", "created_at": "2026-07-24T16:00:00+00:00", "title": "Provenance"}
-->
**Fixed command:** `uv sync --frozen && uv run python repro/src/run_publication_gate.py`

**Git ref:** `main (see the repository's current commit)`

**Seed:** 20260724  |  **Compute:** 1 CPU core (local), single-threaded numpy/sympy  |  **Runtime:** 30.4s

**Raw data:** `data/rigorous_verification.json`, `data/monte_carlo_results.json`, `data/independent_check.json`

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c36", "created_at": "2026-07-24T16:00:00+00:00", "title": "Provenance"}
-->
**Fixed command:** `uv sync --frozen && uv run python repro/src/run_publication_gate.py`

**Git ref:** `main (see the repository's current commit)`

**Seed:** 20260724  |  **Compute:** 1 CPU core (local), single-threaded numpy/sympy  |  **Runtime:** 30.4s

**Raw data:** `data/rigorous_verification.json`, `data/monte_carlo_results.json`, `data/independent_check.json`
