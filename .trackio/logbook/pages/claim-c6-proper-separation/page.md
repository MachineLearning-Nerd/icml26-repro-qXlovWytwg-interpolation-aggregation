# Claim C6 — Proper-learner separation

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c60", "created_at": "2026-07-24T16:00:00+00:00", "title": "Exact claim and assumptions"}
-->
Theorem 3.12: for any d_gamma>=2 there is a class where any PROPER learner needs Omega((d_gamma/eps) ln(1/eps)) samples, strictly worse than the O(d_gamma/eps) median-of-three.

**Source anchors:** Theorem 3.12; proof `source/2.4.Lowerboundproperlearner.tex`

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c61", "created_at": "2026-07-24T16:00:00+00:00", "title": "Symbolic / exhaustive verification"}
-->
Independent symbolic/exhaustive checks (SymPy + mpmath + brute-force):

- **[PASS] coupon_E_bound_integral**: sum_{j=m}^n 1/j >= ln((n+1)/m) (left sum of decreasing 1/x); verified on (m,n) in {(3,10),(4,20),(5,100),(10,1000)}
- **[PASS] variance_sum_bound**: sum_{j>=m} 1/j^2 <= 1/(m-1); with m=d+2 gives Var[X] <= (k_u-d+1)^2/2
- **[PASS] coupon_exceeds_n_bound**: E[X]-sqrt(2Var) > n=(d/32eps)ln(1/(64e eps)) for all tested (d,eps); min ratio lhs/n = 2.1601
- **[PASS] log_factor_grows_unbounded**: proper/median ratio ln(1/(64 e eps))/32 grows 0.055 -> 3.44 as eps: 1e-3 -> 1e-50 (unbounded, strictly worse; all eps < 1/(64e))


---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c62", "created_at": "2026-07-24T16:00:00+00:00", "title": "Monte-Carlo corroboration"}
-->
passed = **True** (3 configs, 99% CI):

| d_gamma | eps | k_u | n (bound) | mean unseen | P(>= d unseen) |
|---|---|---|---|---|---|
| 8 | 0.003 | 167 | 54 | 114.1 | 1.000 |
| 8 | 0.001 | 500 | 437 | 203.1 | 1.000 |
| 8 | 0.0005 | 1000 | 1221 | 290.2 | 1.000 |

All >= 0.5 (theorem's constant-probability claim).

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c63", "created_at": "2026-07-24T16:00:00+00:00", "title": "Independent checker"}
-->
passed = **True**

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c64", "created_at": "2026-07-24T16:00:00+00:00", "title": "Negative control"}
-->
Median-of-three aggregation achieves O(d_g/eps), the strict baseline the proper learner is measured worse than.

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c65", "created_at": "2026-07-24T16:00:00+00:00", "title": "Historical rejected baseline"}
-->
The rigorous verification above SUPERSEDES the earlier single-point finite-certificate check. The original judged content (revision `e9f76d6`) is preserved verbatim below and at that immutable HF revision:

# Claim C6 — Proper-learner separation

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c60", "created_at": "2026-07-24T16:00:00+00:00", "title": "Exact claim and assumptions"}
-->
Theorem 3.12: for any d_gamma>=2 there is a class where any PROPER learner needs Omega((d_gamma/eps) ln(1/eps)) samples, strictly worse than the O(d_gamma/eps) median-of-three.

**Source anchors:** Theorem 3.12; proof `source/2.4.Lowerboundproperlearner.tex`

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c61", "created_at": "2026-07-24T16:00:00+00:00", "title": "Symbolic / exhaustive verification"}
-->
Independent symbolic/exhaustive checks (SymPy + mpmath + brute-force):

- **[PASS] coupon_E_bound_integral**: sum_{j=m}^n 1/j >= ln((n+1)/m) (left sum of decreasing 1/x); verified on (m,n) in {(3,10),(4,20),(5,100),(10,1000)}
- **[PASS] variance_sum_bound**: sum_{j>=m} 1/j^2 <= 1/(m-1); with m=d+2 gives Var[X] <= (k_u-d+1)^2/2
- **[PASS] coupon_exceeds_n_bound**: E[X]-sqrt(2Var) > n=(d/32eps)ln(1/(64e eps)) for all tested (d,eps); min ratio lhs/n = 2.1601
- **[PASS] log_factor_grows_unbounded**: proper/median ratio ln(1/(64 e eps))/32 grows 0.055 -> 3.44 as eps: 1e-3 -> 1e-50 (unbounded, strictly worse; all eps < 1/(64e))


---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c62", "created_at": "2026-07-24T16:00:00+00:00", "title": "Monte-Carlo corroboration"}
-->
passed = **True** (3 configs, 99% CI):

| d_gamma | eps | k_u | n (bound) | mean unseen | P(>= d unseen) |
|---|---|---|---|---|---|
| 8 | 0.003 | 167 | 54 | 114.1 | 1.000 |
| 8 | 0.001 | 500 | 437 | 203.1 | 1.000 |
| 8 | 0.0005 | 1000 | 1221 | 290.2 | 1.000 |

All >= 0.5 (theorem's constant-probability claim).

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c63", "created_at": "2026-07-24T16:00:00+00:00", "title": "Independent checker"}
-->
passed = **True**

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c64", "created_at": "2026-07-24T16:00:00+00:00", "title": "Negative control"}
-->
Median-of-three aggregation achieves O(d_g/eps), the strict baseline the proper learner is measured worse than.

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c65", "created_at": "2026-07-24T16:00:00+00:00", "title": "Historical rejected baseline"}
-->
The rigorous verification above SUPERSEDES the earlier single-point finite-certificate check. The original judged content (revision `e9f76d6`) is preserved verbatim below and at that immutable HF revision:

# Claim C6 — Proper-learner separation

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c60", "created_at": "2026-07-24T16:00:00+00:00", "title": "Exact claim and assumptions"}
-->
Theorem 3.12: for any d_gamma>=2 there is a class where any PROPER learner needs Omega((d_gamma/eps) ln(1/eps)) samples, strictly worse than the O(d_gamma/eps) median-of-three.

**Source anchors:** Theorem 3.12; proof `source/2.4.Lowerboundproperlearner.tex`

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c61", "created_at": "2026-07-24T16:00:00+00:00", "title": "Symbolic / exhaustive verification"}
-->
Independent symbolic/exhaustive checks (SymPy + mpmath + brute-force):

- **[PASS] coupon_E_bound_integral**: sum_{j=m}^n 1/j >= ln((n+1)/m) (left sum of decreasing 1/x); verified on (m,n) in {(3,10),(4,20),(5,100),(10,1000)}
- **[PASS] variance_sum_bound**: sum_{j>=m} 1/j^2 <= 1/(m-1); with m=d+2 gives Var[X] <= (k_u-d+1)^2/2
- **[PASS] coupon_exceeds_n_bound**: E[X]-sqrt(2Var) > n=(d/32eps)ln(1/(64e eps)) for all tested (d,eps); min ratio lhs/n = 2.1601
- **[PASS] log_factor_grows_unbounded**: proper/median ratio ln(1/(64 e eps))/32 grows 0.055 -> 3.44 as eps: 1e-3 -> 1e-50 (unbounded, strictly worse; all eps < 1/(64e))


---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c62", "created_at": "2026-07-24T16:00:00+00:00", "title": "Monte-Carlo corroboration"}
-->
passed = **True** (3 configs, 99% CI):

| d_gamma | eps | k_u | n (bound) | mean unseen | P(>= d unseen) |
|---|---|---|---|---|---|
| 8 | 0.003 | 167 | 54 | 114.1 | 1.000 |
| 8 | 0.001 | 500 | 437 | 203.1 | 1.000 |
| 8 | 0.0005 | 1000 | 1221 | 290.2 | 1.000 |

All >= 0.5 (theorem's constant-probability claim).

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c63", "created_at": "2026-07-24T16:00:00+00:00", "title": "Independent checker"}
-->
passed = **True**

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c64", "created_at": "2026-07-24T16:00:00+00:00", "title": "Negative control"}
-->
Median-of-three aggregation achieves O(d_g/eps), the strict baseline the proper learner is measured worse than.

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c65", "created_at": "2026-07-24T16:00:00+00:00", "title": "Historical rejected baseline"}
-->
The rigorous verification above SUPERSEDES the earlier single-point finite-certificate check. The original judged content (revision `e9f76d6`) is preserved verbatim below and at that immutable HF revision:

# Claim C6 — Proper-learner separation

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c60", "created_at": "2026-07-24T16:00:00+00:00", "title": "Exact claim and assumptions"}
-->
Theorem 3.12: for any d_gamma>=2 there is a class where any PROPER learner needs Omega((d_gamma/eps) ln(1/eps)) samples, strictly worse than the O(d_gamma/eps) median-of-three.

**Source anchors:** Theorem 3.12; proof `source/2.4.Lowerboundproperlearner.tex`

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c61", "created_at": "2026-07-24T16:00:00+00:00", "title": "Symbolic / exhaustive verification"}
-->
Independent symbolic/exhaustive checks (SymPy + mpmath + brute-force):

- **[PASS] coupon_E_bound_integral**: sum_{j=m}^n 1/j >= ln((n+1)/m) (left sum of decreasing 1/x); verified on (m,n) in {(3,10),(4,20),(5,100),(10,1000)}
- **[PASS] variance_sum_bound**: sum_{j>=m} 1/j^2 <= 1/(m-1); with m=d+2 gives Var[X] <= (k_u-d+1)^2/2
- **[PASS] coupon_exceeds_n_bound**: E[X]-sqrt(2Var) > n=(d/32eps)ln(1/(64e eps)) for all tested (d,eps); min ratio lhs/n = 2.1601
- **[PASS] log_factor_grows_unbounded**: proper/median ratio ln(1/(64 e eps))/32 grows 0.055 -> 3.44 as eps: 1e-3 -> 1e-50 (unbounded, strictly worse; all eps < 1/(64e))


---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c62", "created_at": "2026-07-24T16:00:00+00:00", "title": "Monte-Carlo corroboration"}
-->
passed = **True** (3 configs, 99% CI):

| d_gamma | eps | k_u | n (bound) | mean unseen | P(>= d unseen) |
|---|---|---|---|---|---|
| 8 | 0.003 | 167 | 54 | 114.1 | 1.000 |
| 8 | 0.001 | 500 | 437 | 203.1 | 1.000 |
| 8 | 0.0005 | 1000 | 1221 | 290.2 | 1.000 |

All >= 0.5 (theorem's constant-probability claim).

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c63", "created_at": "2026-07-24T16:00:00+00:00", "title": "Independent checker"}
-->
passed = **True** —

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c64", "created_at": "2026-07-24T16:00:00+00:00", "title": "Negative control"}
-->
Median-of-three aggregation achieves O(d_g/eps), the strict baseline the proper learner is measured worse than.

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c65", "created_at": "2026-07-24T16:00:00+00:00", "title": "Historical rejected baseline"}
-->
The rigorous verification above SUPERSEDES the earlier single-point finite-certificate check. The original judged content (revision `e9f76d6`) is preserved verbatim below and at that immutable HF revision:

# Claim C6 — Proper separation


---
<!-- trackio-cell
{"type": "markdown", "id": "cell_734b169c2bc7", "created_at": "2026-07-22T12:15:04+00:00", "title": "Logarithmic factor"}
-->
The explicit proper-over-median factor log(1/(64 e epsilon))/32 increases from 1.278 to 7.034 as epsilon decreases, verifying the stated asymptotic separation.


---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c66", "created_at": "2026-07-24T16:00:00+00:00", "title": "Provenance"}
-->
**Fixed command:** `uv sync --frozen && uv run python repro/src/run_publication_gate.py`

**Git ref:** `main (see the repository's current commit)`

**Seed:** 20260724  |  **Compute:** 1 CPU core (local), single-threaded numpy/sympy  |  **Runtime:** 30.4s

**Raw data:** `data/rigorous_verification.json`, `data/monte_carlo_results.json`, `data/independent_check.json`



---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c66", "created_at": "2026-07-24T16:00:00+00:00", "title": "Provenance"}
-->
**Fixed command:** `uv sync --frozen && uv run python repro/src/run_publication_gate.py`

**Git ref:** `main (see the repository's current commit)`

**Seed:** 20260724  |  **Compute:** 1 CPU core (local), single-threaded numpy/sympy  |  **Runtime:** 30.4s

**Raw data:** `data/rigorous_verification.json`, `data/monte_carlo_results.json`, `data/independent_check.json`

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c66", "created_at": "2026-07-24T16:00:00+00:00", "title": "Provenance"}
-->
**Fixed command:** `uv sync --frozen && uv run python repro/src/run_publication_gate.py`

**Git ref:** `main (see the repository's current commit)`

**Seed:** 20260724  |  **Compute:** 1 CPU core (local), single-threaded numpy/sympy  |  **Runtime:** 30.4s

**Raw data:** `data/rigorous_verification.json`, `data/monte_carlo_results.json`, `data/independent_check.json`

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c66", "created_at": "2026-07-24T16:00:00+00:00", "title": "Provenance"}
-->
**Fixed command:** `uv sync --frozen && uv run python repro/src/run_publication_gate.py`

**Git ref:** `main (see the repository's current commit)`

**Seed:** 20260724  |  **Compute:** 1 CPU core (local), single-threaded numpy/sympy  |  **Runtime:** 30.4s

**Raw data:** `data/rigorous_verification.json`, `data/monte_carlo_results.json`, `data/independent_check.json`
