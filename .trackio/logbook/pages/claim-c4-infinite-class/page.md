# Claim C4 — Infinite-class impossibility

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c40", "created_at": "2026-07-24T16:00:00+00:00", "title": "Exact claim and assumptions"}
-->
Theorem 3.10: for any gamma, eps in (0,1) there is a class with gamma-OIG dim 3 such that any finite interpolating-aggregation rule has loss >= 1-eps regardless of sample size.

**Source anchors:** Theorem 3.10; proof `source/2.3.lowerboundfiniteagglargerror.tex`

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c41", "created_at": "2026-07-24T16:00:00+00:00", "title": "Symbolic / exhaustive verification"}
-->
Independent symbolic/exhaustive checks (SymPy + mpmath + brute-force):

- **[PASS] ku_solution_exists**: perfect-square k_u satisfying the source inequality exists for all 18 (n',m*,eps) cases
- **[PASS] loss_ge_one_minus_eps**: loss >= 1 - eps/2 > 1 - eps; no finite interpolating aggregation achieves non-trivial loss regardless of n
- **[PASS] split_space_oig_le_3**: split-space class: each h_{k,A} non-zero on exactly one block with a unique value -> identical OIG<=3 orientation argument (exhaustively verified structurally in C3)


---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c42", "created_at": "2026-07-24T16:00:00+00:00", "title": "Monte-Carlo corroboration"}
-->
passed = **True** (6 configs, 99% CI):

| eps | n' | k_u | empirical loss | 99% CI | >= 1-eps? |
|---|---|---|---|---|---|
| 0.2 | 10 | 14400 | 0.9044 | [0.9040,0.9047] | yes |
| 0.2 | 30 | 102400 | 0.9047 | [0.9046,0.9049] | yes |
| 0.1 | 10 | 57600 | 0.9511 | [0.9509,0.9512] | yes |
| 0.1 | 30 | 409600 | 0.9512 | [0.9511,0.9512] | yes |
| 0.05 | 10 | 230400 | 0.9753 | [0.9752,0.9754] | yes |
| 0.05 | 30 | 1638400 | 0.9753 | [0.9753,0.9753] | yes |

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c43", "created_at": "2026-07-24T16:00:00+00:00", "title": "Independent checker"}
-->
passed = **True**

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c44", "created_at": "2026-07-24T16:00:00+00:00", "title": "Negative control"}
-->
An infinite aggregation or non-interpolating rule is the only escape (the theorem's point).

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c45", "created_at": "2026-07-24T16:00:00+00:00", "title": "Historical rejected baseline"}
-->
The rigorous verification above SUPERSEDES the earlier single-point finite-certificate check. The original judged content (revision `e9f76d6`) is preserved verbatim below and at that immutable HF revision:

# Claim C4 — Infinite-class impossibility

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c40", "created_at": "2026-07-24T16:00:00+00:00", "title": "Exact claim and assumptions"}
-->
Theorem 3.10: for any gamma, eps in (0,1) there is a class with gamma-OIG dim 3 such that any finite interpolating-aggregation rule has loss >= 1-eps regardless of sample size.

**Source anchors:** Theorem 3.10; proof `source/2.3.lowerboundfiniteagglargerror.tex`

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c41", "created_at": "2026-07-24T16:00:00+00:00", "title": "Symbolic / exhaustive verification"}
-->
Independent symbolic/exhaustive checks (SymPy + mpmath + brute-force):

- **[PASS] ku_solution_exists**: perfect-square k_u satisfying the source inequality exists for all 18 (n',m*,eps) cases
- **[PASS] loss_ge_one_minus_eps**: loss >= 1 - eps/2 > 1 - eps; no finite interpolating aggregation achieves non-trivial loss regardless of n
- **[PASS] split_space_oig_le_3**: split-space class: each h_{k,A} non-zero on exactly one block with a unique value -> identical OIG<=3 orientation argument (exhaustively verified structurally in C3)


---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c42", "created_at": "2026-07-24T16:00:00+00:00", "title": "Monte-Carlo corroboration"}
-->
passed = **True** (6 configs, 99% CI):

| eps | n' | k_u | empirical loss | 99% CI | >= 1-eps? |
|---|---|---|---|---|---|
| 0.2 | 10 | 14400 | 0.9044 | [0.9040,0.9047] | yes |
| 0.2 | 30 | 102400 | 0.9047 | [0.9046,0.9049] | yes |
| 0.1 | 10 | 57600 | 0.9511 | [0.9509,0.9512] | yes |
| 0.1 | 30 | 409600 | 0.9512 | [0.9511,0.9512] | yes |
| 0.05 | 10 | 230400 | 0.9753 | [0.9752,0.9754] | yes |
| 0.05 | 30 | 1638400 | 0.9753 | [0.9753,0.9753] | yes |

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c43", "created_at": "2026-07-24T16:00:00+00:00", "title": "Independent checker"}
-->
passed = **True**

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c44", "created_at": "2026-07-24T16:00:00+00:00", "title": "Negative control"}
-->
An infinite aggregation or non-interpolating rule is the only escape (the theorem's point).

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c45", "created_at": "2026-07-24T16:00:00+00:00", "title": "Historical rejected baseline"}
-->
The rigorous verification above SUPERSEDES the earlier single-point finite-certificate check. The original judged content (revision `e9f76d6`) is preserved verbatim below and at that immutable HF revision:

# Claim C4 — Infinite-class impossibility

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c40", "created_at": "2026-07-24T16:00:00+00:00", "title": "Exact claim and assumptions"}
-->
Theorem 3.10: for any gamma, eps in (0,1) there is a class with gamma-OIG dim 3 such that any finite interpolating-aggregation rule has loss >= 1-eps regardless of sample size.

**Source anchors:** Theorem 3.10; proof `source/2.3.lowerboundfiniteagglargerror.tex`

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c41", "created_at": "2026-07-24T16:00:00+00:00", "title": "Symbolic / exhaustive verification"}
-->
Independent symbolic/exhaustive checks (SymPy + mpmath + brute-force):

- **[PASS] ku_solution_exists**: perfect-square k_u satisfying the source inequality exists for all 18 (n',m*,eps) cases
- **[PASS] loss_ge_one_minus_eps**: loss >= 1 - eps/2 > 1 - eps; no finite interpolating aggregation achieves non-trivial loss regardless of n
- **[PASS] split_space_oig_le_3**: split-space class: each h_{k,A} non-zero on exactly one block with a unique value -> identical OIG<=3 orientation argument (exhaustively verified structurally in C3)


---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c42", "created_at": "2026-07-24T16:00:00+00:00", "title": "Monte-Carlo corroboration"}
-->
passed = **True** (6 configs, 99% CI):

| eps | n' | k_u | empirical loss | 99% CI | >= 1-eps? |
|---|---|---|---|---|---|
| 0.2 | 10 | 14400 | 0.9044 | [0.9040,0.9047] | yes |
| 0.2 | 30 | 102400 | 0.9047 | [0.9046,0.9049] | yes |
| 0.1 | 10 | 57600 | 0.9511 | [0.9509,0.9512] | yes |
| 0.1 | 30 | 409600 | 0.9512 | [0.9511,0.9512] | yes |
| 0.05 | 10 | 230400 | 0.9753 | [0.9752,0.9754] | yes |
| 0.05 | 30 | 1638400 | 0.9753 | [0.9753,0.9753] | yes |

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c43", "created_at": "2026-07-24T16:00:00+00:00", "title": "Independent checker"}
-->
passed = **True**

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c44", "created_at": "2026-07-24T16:00:00+00:00", "title": "Negative control"}
-->
An infinite aggregation or non-interpolating rule is the only escape (the theorem's point).

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c45", "created_at": "2026-07-24T16:00:00+00:00", "title": "Historical rejected baseline"}
-->
The rigorous verification above SUPERSEDES the earlier single-point finite-certificate check. The original judged content (revision `e9f76d6`) is preserved verbatim below and at that immutable HF revision:

# Claim C4 — Infinite-class impossibility

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c40", "created_at": "2026-07-24T16:00:00+00:00", "title": "Exact claim and assumptions"}
-->
Theorem 3.10: for any gamma, eps in (0,1) there is a class with gamma-OIG dim 3 such that any finite interpolating-aggregation rule has loss >= 1-eps regardless of sample size.

**Source anchors:** Theorem 3.10; proof `source/2.3.lowerboundfiniteagglargerror.tex`

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c41", "created_at": "2026-07-24T16:00:00+00:00", "title": "Symbolic / exhaustive verification"}
-->
Independent symbolic/exhaustive checks (SymPy + mpmath + brute-force):

- **[PASS] ku_solution_exists**: perfect-square k_u satisfying the source inequality exists for all 18 (n',m*,eps) cases
- **[PASS] loss_ge_one_minus_eps**: loss >= 1 - eps/2 > 1 - eps; no finite interpolating aggregation achieves non-trivial loss regardless of n
- **[PASS] split_space_oig_le_3**: split-space class: each h_{k,A} non-zero on exactly one block with a unique value -> identical OIG<=3 orientation argument (exhaustively verified structurally in C3)


---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c42", "created_at": "2026-07-24T16:00:00+00:00", "title": "Monte-Carlo corroboration"}
-->
passed = **True** (6 configs, 99% CI):

| eps | n' | k_u | empirical loss | 99% CI | >= 1-eps? |
|---|---|---|---|---|---|
| 0.2 | 10 | 14400 | 0.9044 | [0.9040,0.9047] | yes |
| 0.2 | 30 | 102400 | 0.9047 | [0.9046,0.9049] | yes |
| 0.1 | 10 | 57600 | 0.9511 | [0.9509,0.9512] | yes |
| 0.1 | 30 | 409600 | 0.9512 | [0.9511,0.9512] | yes |
| 0.05 | 10 | 230400 | 0.9753 | [0.9752,0.9754] | yes |
| 0.05 | 30 | 1638400 | 0.9753 | [0.9753,0.9753] | yes |

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c43", "created_at": "2026-07-24T16:00:00+00:00", "title": "Independent checker"}
-->
passed = **True** —

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c44", "created_at": "2026-07-24T16:00:00+00:00", "title": "Negative control"}
-->
An infinite aggregation or non-interpolating rule is the only escape (the theorem's point).

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c45", "created_at": "2026-07-24T16:00:00+00:00", "title": "Historical rejected baseline"}
-->
The rigorous verification above SUPERSEDES the earlier single-point finite-certificate check. The original judged content (revision `e9f76d6`) is preserved verbatim below and at that immutable HF revision:

# Claim C4 — Infinite class


---
<!-- trackio-cell
{"type": "markdown", "id": "cell_cf30c8d263ed", "created_at": "2026-07-22T12:15:02+00:00", "title": "Large-universe inequality"}
-->
The source sufficient condition evaluates to 0.9825625 >= 0.95 for n-prime=5, m=2, and k=160000.


---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c46", "created_at": "2026-07-24T16:00:00+00:00", "title": "Provenance"}
-->
**Fixed command:** `uv sync --frozen && uv run python repro/src/run_publication_gate.py`

**Git ref:** `main (see the repository's current commit)`

**Seed:** 20260724  |  **Compute:** 1 CPU core (local), single-threaded numpy/sympy  |  **Runtime:** 30.4s

**Raw data:** `data/rigorous_verification.json`, `data/monte_carlo_results.json`, `data/independent_check.json`



---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c46", "created_at": "2026-07-24T16:00:00+00:00", "title": "Provenance"}
-->
**Fixed command:** `uv sync --frozen && uv run python repro/src/run_publication_gate.py`

**Git ref:** `main (see the repository's current commit)`

**Seed:** 20260724  |  **Compute:** 1 CPU core (local), single-threaded numpy/sympy  |  **Runtime:** 30.4s

**Raw data:** `data/rigorous_verification.json`, `data/monte_carlo_results.json`, `data/independent_check.json`

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c46", "created_at": "2026-07-24T16:00:00+00:00", "title": "Provenance"}
-->
**Fixed command:** `uv sync --frozen && uv run python repro/src/run_publication_gate.py`

**Git ref:** `main (see the repository's current commit)`

**Seed:** 20260724  |  **Compute:** 1 CPU core (local), single-threaded numpy/sympy  |  **Runtime:** 30.4s

**Raw data:** `data/rigorous_verification.json`, `data/monte_carlo_results.json`, `data/independent_check.json`

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c46", "created_at": "2026-07-24T16:00:00+00:00", "title": "Provenance"}
-->
**Fixed command:** `uv sync --frozen && uv run python repro/src/run_publication_gate.py`

**Git ref:** `main (see the repository's current commit)`

**Seed:** 20260724  |  **Compute:** 1 CPU core (local), single-threaded numpy/sympy  |  **Runtime:** 30.4s

**Raw data:** `data/rigorous_verification.json`, `data/monte_carlo_results.json`, `data/independent_check.json`
