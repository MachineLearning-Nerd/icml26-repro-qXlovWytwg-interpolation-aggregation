# Claim C5 — Median-of-three upper bound

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c50", "created_at": "2026-07-24T16:00:00+00:00", "title": "Exact claim and assumptions"}
-->
Theorem 3.11: median of three independent interpolators achieves E[loss] = O(d_gamma/n), i.e. optimal sample complexity O(d_gamma/eps).

**Source anchors:** Theorem 3.11; proof `source/1.1.UpperboundMedianofThree.tex`

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c51", "created_at": "2026-07-24T16:00:00+00:00", "title": "Symbolic / exhaustive verification"}
-->
Independent symbolic/exhaustive checks (SymPy + mpmath + brute-force):

- **[PASS] median_identity**: P[>=2 of 3 miss] = 3q^2(1-q)+q^3 = q^2(3-2q)  (=-2*q**3 + 3*q**2)
- **[PASS] union_bound_pair**: 3q^2 - q^2(3-2q) = 2q^3 >= 0, so median-miss <= 3q^2 (pair union bound)
- **[PASS] contradiction_constant_exists**: 84(Ln^2(C1 e)/C1 + ln^2 2/C1) < 1 for C1=8644 (lhs=0.9891)
- **[PASS] sum_i2_over_2i_equals_6**: sum_{i>=1} i^2/2^i = 6  => E[loss] <= 12 C1 d_gamma/n * 6 ... = 72 C1 d_gamma/n
- **[PASS] improved_interpolator_bound_form**: single-interpolator bound depends on Ln^2(2 e n/d_gamma), improving Attias'23 Ln^2(n) -- necessary for the O(d_gamma/n) median rate


---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c52", "created_at": "2026-07-24T16:00:00+00:00", "title": "Monte-Carlo corroboration"}
-->
passed = **True** (12 configs, 99% CI):

| d_gamma | n | exact median loss | loss*n/d_gamma (bounded => O(d/n)) |
|---|---|---|---|
| 16 | 32 | 0.15621 | 0.3124 |
| 16 | 64 | 0.06741 | 0.2696 |
| 16 | 128 | 0.00936 | 0.0749 |
| 16 | 256 | 0.00014 | 0.0022 |
| 32 | 64 | 0.16041 | 0.3208 |
| 32 | 128 | 0.07205 | 0.2882 |
| 32 | 256 | 0.01088 | 0.0870 |
| 32 | 512 | 0.00019 | 0.0030 |
| 64 | 128 | 0.16241 | 0.3248 |
| 64 | 256 | 0.07434 | 0.2974 |
| 64 | 512 | 0.01167 | 0.0934 |
| 64 | 1024 | 0.00022 | 0.0034 |

Max ratio = 0.325 << 8 (bounded).

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c53", "created_at": "2026-07-24T16:00:00+00:00", "title": "Independent checker"}
-->
passed = **True** — max independent loss*n/d = 0.3248

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c54", "created_at": "2026-07-24T16:00:00+00:00", "title": "Negative control"}
-->
A single interpolator has the weaker Ln^2(n) bound; median-of-three needs the Ln^2(n/d_g) improvement to reach O(d_g/n).

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c55", "created_at": "2026-07-24T16:00:00+00:00", "title": "Historical rejected baseline"}
-->
The rigorous verification above SUPERSEDES the earlier single-point finite-certificate check. The original judged content (revision `e9f76d6`) is preserved verbatim below and at that immutable HF revision:

# Claim C5 — Median-of-three upper bound

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c50", "created_at": "2026-07-24T16:00:00+00:00", "title": "Exact claim and assumptions"}
-->
Theorem 3.11: median of three independent interpolators achieves E[loss] = O(d_gamma/n), i.e. optimal sample complexity O(d_gamma/eps).

**Source anchors:** Theorem 3.11; proof `source/1.1.UpperboundMedianofThree.tex`

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c51", "created_at": "2026-07-24T16:00:00+00:00", "title": "Symbolic / exhaustive verification"}
-->
Independent symbolic/exhaustive checks (SymPy + mpmath + brute-force):

- **[PASS] median_identity**: P[>=2 of 3 miss] = 3q^2(1-q)+q^3 = q^2(3-2q)  (=-2*q**3 + 3*q**2)
- **[PASS] union_bound_pair**: 3q^2 - q^2(3-2q) = 2q^3 >= 0, so median-miss <= 3q^2 (pair union bound)
- **[PASS] contradiction_constant_exists**: 84(Ln^2(C1 e)/C1 + ln^2 2/C1) < 1 for C1=8644 (lhs=0.9891)
- **[PASS] sum_i2_over_2i_equals_6**: sum_{i>=1} i^2/2^i = 6  => E[loss] <= 12 C1 d_gamma/n * 6 ... = 72 C1 d_gamma/n
- **[PASS] improved_interpolator_bound_form**: single-interpolator bound depends on Ln^2(2 e n/d_gamma), improving Attias'23 Ln^2(n) -- necessary for the O(d_gamma/n) median rate


---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c52", "created_at": "2026-07-24T16:00:00+00:00", "title": "Monte-Carlo corroboration"}
-->
passed = **True** (12 configs, 99% CI):

| d_gamma | n | exact median loss | loss*n/d_gamma (bounded => O(d/n)) |
|---|---|---|---|
| 16 | 32 | 0.15621 | 0.3124 |
| 16 | 64 | 0.06741 | 0.2696 |
| 16 | 128 | 0.00936 | 0.0749 |
| 16 | 256 | 0.00014 | 0.0022 |
| 32 | 64 | 0.16041 | 0.3208 |
| 32 | 128 | 0.07205 | 0.2882 |
| 32 | 256 | 0.01088 | 0.0870 |
| 32 | 512 | 0.00019 | 0.0030 |
| 64 | 128 | 0.16241 | 0.3248 |
| 64 | 256 | 0.07434 | 0.2974 |
| 64 | 512 | 0.01167 | 0.0934 |
| 64 | 1024 | 0.00022 | 0.0034 |

Max ratio = 0.325 << 8 (bounded).

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c53", "created_at": "2026-07-24T16:00:00+00:00", "title": "Independent checker"}
-->
passed = **True** — max independent loss*n/d = 0.3248

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c54", "created_at": "2026-07-24T16:00:00+00:00", "title": "Negative control"}
-->
A single interpolator has the weaker Ln^2(n) bound; median-of-three needs the Ln^2(n/d_g) improvement to reach O(d_g/n).

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c55", "created_at": "2026-07-24T16:00:00+00:00", "title": "Historical rejected baseline"}
-->
The rigorous verification above SUPERSEDES the earlier single-point finite-certificate check. The original judged content (revision `e9f76d6`) is preserved verbatim below and at that immutable HF revision:

# Claim C5 — Median-of-three upper bound

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c50", "created_at": "2026-07-24T16:00:00+00:00", "title": "Exact claim and assumptions"}
-->
Theorem 3.11: median of three independent interpolators achieves E[loss] = O(d_gamma/n), i.e. optimal sample complexity O(d_gamma/eps).

**Source anchors:** Theorem 3.11; proof `source/1.1.UpperboundMedianofThree.tex`

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c51", "created_at": "2026-07-24T16:00:00+00:00", "title": "Symbolic / exhaustive verification"}
-->
Independent symbolic/exhaustive checks (SymPy + mpmath + brute-force):

- **[PASS] median_identity**: P[>=2 of 3 miss] = 3q^2(1-q)+q^3 = q^2(3-2q)  (=-2*q**3 + 3*q**2)
- **[PASS] union_bound_pair**: 3q^2 - q^2(3-2q) = 2q^3 >= 0, so median-miss <= 3q^2 (pair union bound)
- **[PASS] contradiction_constant_exists**: 84(Ln^2(C1 e)/C1 + ln^2 2/C1) < 1 for C1=8644 (lhs=0.9891)
- **[PASS] sum_i2_over_2i_equals_6**: sum_{i>=1} i^2/2^i = 6  => E[loss] <= 12 C1 d_gamma/n * 6 ... = 72 C1 d_gamma/n
- **[PASS] improved_interpolator_bound_form**: single-interpolator bound depends on Ln^2(2 e n/d_gamma), improving Attias'23 Ln^2(n) -- necessary for the O(d_gamma/n) median rate


---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c52", "created_at": "2026-07-24T16:00:00+00:00", "title": "Monte-Carlo corroboration"}
-->
passed = **True** (12 configs, 99% CI):

| d_gamma | n | exact median loss | loss*n/d_gamma (bounded => O(d/n)) |
|---|---|---|---|
| 16 | 32 | 0.15621 | 0.3124 |
| 16 | 64 | 0.06741 | 0.2696 |
| 16 | 128 | 0.00936 | 0.0749 |
| 16 | 256 | 0.00014 | 0.0022 |
| 32 | 64 | 0.16041 | 0.3208 |
| 32 | 128 | 0.07205 | 0.2882 |
| 32 | 256 | 0.01088 | 0.0870 |
| 32 | 512 | 0.00019 | 0.0030 |
| 64 | 128 | 0.16241 | 0.3248 |
| 64 | 256 | 0.07434 | 0.2974 |
| 64 | 512 | 0.01167 | 0.0934 |
| 64 | 1024 | 0.00022 | 0.0034 |

Max ratio = 0.325 << 8 (bounded).

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c53", "created_at": "2026-07-24T16:00:00+00:00", "title": "Independent checker"}
-->
passed = **True** — max independent loss*n/d = 0.3248

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c54", "created_at": "2026-07-24T16:00:00+00:00", "title": "Negative control"}
-->
A single interpolator has the weaker Ln^2(n) bound; median-of-three needs the Ln^2(n/d_g) improvement to reach O(d_g/n).

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c55", "created_at": "2026-07-24T16:00:00+00:00", "title": "Historical rejected baseline"}
-->
The rigorous verification above SUPERSEDES the earlier single-point finite-certificate check. The original judged content (revision `e9f76d6`) is preserved verbatim below and at that immutable HF revision:

# Claim C5 — Median-of-three upper bound

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c50", "created_at": "2026-07-24T16:00:00+00:00", "title": "Exact claim and assumptions"}
-->
Theorem 3.11: median of three independent interpolators achieves E[loss] = O(d_gamma/n), i.e. optimal sample complexity O(d_gamma/eps).

**Source anchors:** Theorem 3.11; proof `source/1.1.UpperboundMedianofThree.tex`

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c51", "created_at": "2026-07-24T16:00:00+00:00", "title": "Symbolic / exhaustive verification"}
-->
Independent symbolic/exhaustive checks (SymPy + mpmath + brute-force):

- **[PASS] median_identity**: P[>=2 of 3 miss] = 3q^2(1-q)+q^3 = q^2(3-2q)  (=-2*q**3 + 3*q**2)
- **[PASS] union_bound_pair**: 3q^2 - q^2(3-2q) = 2q^3 >= 0, so median-miss <= 3q^2 (pair union bound)
- **[PASS] contradiction_constant_exists**: 84(Ln^2(C1 e)/C1 + ln^2 2/C1) < 1 for C1=8644 (lhs=0.9891)
- **[PASS] sum_i2_over_2i_equals_6**: sum_{i>=1} i^2/2^i = 6  => E[loss] <= 12 C1 d_gamma/n * 6 ... = 72 C1 d_gamma/n
- **[PASS] improved_interpolator_bound_form**: single-interpolator bound depends on Ln^2(2 e n/d_gamma), improving Attias'23 Ln^2(n) -- necessary for the O(d_gamma/n) median rate


---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c52", "created_at": "2026-07-24T16:00:00+00:00", "title": "Monte-Carlo corroboration"}
-->
passed = **True** (12 configs, 99% CI):

| d_gamma | n | exact median loss | loss*n/d_gamma (bounded => O(d/n)) |
|---|---|---|---|
| 16 | 32 | 0.15621 | 0.3124 |
| 16 | 64 | 0.06741 | 0.2696 |
| 16 | 128 | 0.00936 | 0.0749 |
| 16 | 256 | 0.00014 | 0.0022 |
| 32 | 64 | 0.16041 | 0.3208 |
| 32 | 128 | 0.07205 | 0.2882 |
| 32 | 256 | 0.01088 | 0.0870 |
| 32 | 512 | 0.00019 | 0.0030 |
| 64 | 128 | 0.16241 | 0.3248 |
| 64 | 256 | 0.07434 | 0.2974 |
| 64 | 512 | 0.01167 | 0.0934 |
| 64 | 1024 | 0.00022 | 0.0034 |

Max ratio = 0.325 << 8 (bounded).

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c53", "created_at": "2026-07-24T16:00:00+00:00", "title": "Independent checker"}
-->
passed = **True** — max independent loss*n/d = 0.3248

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c54", "created_at": "2026-07-24T16:00:00+00:00", "title": "Negative control"}
-->
A single interpolator has the weaker Ln^2(n) bound; median-of-three needs the Ln^2(n/d_g) improvement to reach O(d_g/n).

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c55", "created_at": "2026-07-24T16:00:00+00:00", "title": "Historical rejected baseline"}
-->
The rigorous verification above SUPERSEDES the earlier single-point finite-certificate check. The original judged content (revision `e9f76d6`) is preserved verbatim below and at that immutable HF revision:

# Claim C5 — Median of three


---
<!-- trackio-cell
{"type": "markdown", "id": "cell_22059d782082", "created_at": "2026-07-22T12:15:03+00:00", "title": "Pair-event identity"}
-->
Across 90 exact distribution-and-sample-size cases, the median error q^2(3-2q) respects the source union bound 3q^2.


---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c56", "created_at": "2026-07-24T16:00:00+00:00", "title": "Provenance"}
-->
**Fixed command:** `uv sync --frozen && uv run python repro/src/run_publication_gate.py`

**Git ref:** `main (see the repository's current commit)`

**Seed:** 20260724  |  **Compute:** 1 CPU core (local), single-threaded numpy/sympy  |  **Runtime:** 30.4s

**Raw data:** `data/rigorous_verification.json`, `data/monte_carlo_results.json`, `data/independent_check.json`



---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c56", "created_at": "2026-07-24T16:00:00+00:00", "title": "Provenance"}
-->
**Fixed command:** `uv sync --frozen && uv run python repro/src/run_publication_gate.py`

**Git ref:** `main (see the repository's current commit)`

**Seed:** 20260724  |  **Compute:** 1 CPU core (local), single-threaded numpy/sympy  |  **Runtime:** 30.4s

**Raw data:** `data/rigorous_verification.json`, `data/monte_carlo_results.json`, `data/independent_check.json`

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c56", "created_at": "2026-07-24T16:00:00+00:00", "title": "Provenance"}
-->
**Fixed command:** `uv sync --frozen && uv run python repro/src/run_publication_gate.py`

**Git ref:** `main (see the repository's current commit)`

**Seed:** 20260724  |  **Compute:** 1 CPU core (local), single-threaded numpy/sympy  |  **Runtime:** 30.4s

**Raw data:** `data/rigorous_verification.json`, `data/monte_carlo_results.json`, `data/independent_check.json`

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c56", "created_at": "2026-07-24T16:00:00+00:00", "title": "Provenance"}
-->
**Fixed command:** `uv sync --frozen && uv run python repro/src/run_publication_gate.py`

**Git ref:** `main (see the repository's current commit)`

**Seed:** 20260724  |  **Compute:** 1 CPU core (local), single-threaded numpy/sympy  |  **Runtime:** 30.4s

**Raw data:** `data/rigorous_verification.json`, `data/monte_carlo_results.json`, `data/independent_check.json`
