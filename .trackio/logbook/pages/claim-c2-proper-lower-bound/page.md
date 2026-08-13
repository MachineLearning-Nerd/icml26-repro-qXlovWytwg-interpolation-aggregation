# Claim C2 — Proper aggregation lower bound

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c20", "created_at": "2026-07-24T16:00:00+00:00", "title": "Exact claim and assumptions"}
-->
Theorem 3.5: for any H with d_gamma>=2 and 0<eps<1/4, there is an interpolator A and realizable D such that any interpolator-based aggregation with a PROPER rule has E[loss] > eps when n <= d_gamma/(32 eps).

**Source anchors:** Theorem 3.5; proof `source/2.1.LowerboundERMaggregatio.tex`

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c21", "created_at": "2026-07-24T16:00:00+00:00", "title": "Symbolic / exhaustive verification"}
-->
Independent symbolic/exhaustive checks (SymPy + mpmath + brute-force):

- **[PASS] EX_le_d_over_8**: E[X]=4 n eps; at n=d/(32eps) equals d/8 exactly
- **[PASS] markov_P_event_ge_half**: Markov: P[X>=d/4] <= 1/2, so P[good event] >= 1/2
- **[PASS] loss_on_event_ge_2eps**: 4(1-d/(4(d-1))) = (3*d - 4)/(d - 1) >= 2 for all d>=2 (min=2 at d=2)
- **[PASS] Eloss_ge_eps**: E[loss] >= P[event]*loss|event >= (1/2)(2 eps) = eps
- **[PASS] exact_missing_mass_exceeds_eps**: exact E[loss]/eps = 4(1-4eps/(d-1))^n > 1 for all tested (d,eps,n); worst ratio=2.4 at (2, 0.1, 1)


---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c22", "created_at": "2026-07-24T16:00:00+00:00", "title": "Monte-Carlo corroboration"}
-->
passed = **True** (12 configs, 99% CI):

| d_gamma | eps | n | empirical E[loss] | exact missing mass | 99% CI | > eps? |
|---|---|---|---|---|---|---|
| 8 | 0.03125 | 8 | 0.10833 | 0.10822 | [0.10762,0.10905] | yes |
| 8 | 0.015625 | 16 | 0.05409 | 0.05415 | [0.05372,0.05446] | yes |
| 8 | 0.0078125 | 32 | 0.02711 | 0.02708 | [0.02693,0.02729] | yes |
| 32 | 0.03125 | 32 | 0.10973 | 0.10984 | [0.10939,0.11006] | yes |
| 32 | 0.015625 | 64 | 0.05492 | 0.05493 | [0.05476,0.05509] | yes |
| 32 | 0.0078125 | 128 | 0.02744 | 0.02747 | [0.02736,0.02753] | yes |
| 64 | 0.03125 | 64 | 0.11004 | 0.11008 | [0.10982,0.11026] | yes |
| 64 | 0.015625 | 128 | 0.05501 | 0.05504 | [0.05489,0.05512] | yes |
| 64 | 0.0078125 | 256 | 0.02754 | 0.02752 | [0.02748,0.02760] | yes |
| 128 | 0.03125 | 128 | 0.11029 | 0.11020 | [0.11013,0.11044] | yes |
| 128 | 0.015625 | 256 | 0.05509 | 0.05510 | [0.05501,0.05518] | yes |
| 128 | 0.0078125 | 512 | 0.02756 | 0.02755 | [0.02752,0.02760] | yes |

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c23", "created_at": "2026-07-24T16:00:00+00:00", "title": "Independent checker"}
-->
passed = **True**

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c24", "created_at": "2026-07-24T16:00:00+00:00", "title": "Negative control"}
-->
The bound requires a PROPER rule; an interpolating (non-proper) mean evades the alignment argument.

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c25", "created_at": "2026-07-24T16:00:00+00:00", "title": "Historical rejected baseline"}
-->
The rigorous verification above SUPERSEDES the earlier single-point finite-certificate check. The original judged content (revision `e9f76d6`) is preserved verbatim below and at that immutable HF revision:

# Claim C2 — Proper aggregation lower bound

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c20", "created_at": "2026-07-24T16:00:00+00:00", "title": "Exact claim and assumptions"}
-->
Theorem 3.5: for any H with d_gamma>=2 and 0<eps<1/4, there is an interpolator A and realizable D such that any interpolator-based aggregation with a PROPER rule has E[loss] > eps when n <= d_gamma/(32 eps).

**Source anchors:** Theorem 3.5; proof `source/2.1.LowerboundERMaggregatio.tex`

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c21", "created_at": "2026-07-24T16:00:00+00:00", "title": "Symbolic / exhaustive verification"}
-->
Independent symbolic/exhaustive checks (SymPy + mpmath + brute-force):

- **[PASS] EX_le_d_over_8**: E[X]=4 n eps; at n=d/(32eps) equals d/8 exactly
- **[PASS] markov_P_event_ge_half**: Markov: P[X>=d/4] <= 1/2, so P[good event] >= 1/2
- **[PASS] loss_on_event_ge_2eps**: 4(1-d/(4(d-1))) = (3*d - 4)/(d - 1) >= 2 for all d>=2 (min=2 at d=2)
- **[PASS] Eloss_ge_eps**: E[loss] >= P[event]*loss|event >= (1/2)(2 eps) = eps
- **[PASS] exact_missing_mass_exceeds_eps**: exact E[loss]/eps = 4(1-4eps/(d-1))^n > 1 for all tested (d,eps,n); worst ratio=2.4 at (2, 0.1, 1)


---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c22", "created_at": "2026-07-24T16:00:00+00:00", "title": "Monte-Carlo corroboration"}
-->
passed = **True** (12 configs, 99% CI):

| d_gamma | eps | n | empirical E[loss] | exact missing mass | 99% CI | > eps? |
|---|---|---|---|---|---|---|
| 8 | 0.03125 | 8 | 0.10833 | 0.10822 | [0.10762,0.10905] | yes |
| 8 | 0.015625 | 16 | 0.05409 | 0.05415 | [0.05372,0.05446] | yes |
| 8 | 0.0078125 | 32 | 0.02711 | 0.02708 | [0.02693,0.02729] | yes |
| 32 | 0.03125 | 32 | 0.10973 | 0.10984 | [0.10939,0.11006] | yes |
| 32 | 0.015625 | 64 | 0.05492 | 0.05493 | [0.05476,0.05509] | yes |
| 32 | 0.0078125 | 128 | 0.02744 | 0.02747 | [0.02736,0.02753] | yes |
| 64 | 0.03125 | 64 | 0.11004 | 0.11008 | [0.10982,0.11026] | yes |
| 64 | 0.015625 | 128 | 0.05501 | 0.05504 | [0.05489,0.05512] | yes |
| 64 | 0.0078125 | 256 | 0.02754 | 0.02752 | [0.02748,0.02760] | yes |
| 128 | 0.03125 | 128 | 0.11029 | 0.11020 | [0.11013,0.11044] | yes |
| 128 | 0.015625 | 256 | 0.05509 | 0.05510 | [0.05501,0.05518] | yes |
| 128 | 0.0078125 | 512 | 0.02756 | 0.02755 | [0.02752,0.02760] | yes |

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c23", "created_at": "2026-07-24T16:00:00+00:00", "title": "Independent checker"}
-->
passed = **True**

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c24", "created_at": "2026-07-24T16:00:00+00:00", "title": "Negative control"}
-->
The bound requires a PROPER rule; an interpolating (non-proper) mean evades the alignment argument.

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c25", "created_at": "2026-07-24T16:00:00+00:00", "title": "Historical rejected baseline"}
-->
The rigorous verification above SUPERSEDES the earlier single-point finite-certificate check. The original judged content (revision `e9f76d6`) is preserved verbatim below and at that immutable HF revision:

# Claim C2 — Proper aggregation lower bound

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c20", "created_at": "2026-07-24T16:00:00+00:00", "title": "Exact claim and assumptions"}
-->
Theorem 3.5: for any H with d_gamma>=2 and 0<eps<1/4, there is an interpolator A and realizable D such that any interpolator-based aggregation with a PROPER rule has E[loss] > eps when n <= d_gamma/(32 eps).

**Source anchors:** Theorem 3.5; proof `source/2.1.LowerboundERMaggregatio.tex`

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c21", "created_at": "2026-07-24T16:00:00+00:00", "title": "Symbolic / exhaustive verification"}
-->
Independent symbolic/exhaustive checks (SymPy + mpmath + brute-force):

- **[PASS] EX_le_d_over_8**: E[X]=4 n eps; at n=d/(32eps) equals d/8 exactly
- **[PASS] markov_P_event_ge_half**: Markov: P[X>=d/4] <= 1/2, so P[good event] >= 1/2
- **[PASS] loss_on_event_ge_2eps**: 4(1-d/(4(d-1))) = (3*d - 4)/(d - 1) >= 2 for all d>=2 (min=2 at d=2)
- **[PASS] Eloss_ge_eps**: E[loss] >= P[event]*loss|event >= (1/2)(2 eps) = eps
- **[PASS] exact_missing_mass_exceeds_eps**: exact E[loss]/eps = 4(1-4eps/(d-1))^n > 1 for all tested (d,eps,n); worst ratio=2.4 at (2, 0.1, 1)


---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c22", "created_at": "2026-07-24T16:00:00+00:00", "title": "Monte-Carlo corroboration"}
-->
passed = **True** (12 configs, 99% CI):

| d_gamma | eps | n | empirical E[loss] | exact missing mass | 99% CI | > eps? |
|---|---|---|---|---|---|---|
| 8 | 0.03125 | 8 | 0.10833 | 0.10822 | [0.10762,0.10905] | yes |
| 8 | 0.015625 | 16 | 0.05409 | 0.05415 | [0.05372,0.05446] | yes |
| 8 | 0.0078125 | 32 | 0.02711 | 0.02708 | [0.02693,0.02729] | yes |
| 32 | 0.03125 | 32 | 0.10973 | 0.10984 | [0.10939,0.11006] | yes |
| 32 | 0.015625 | 64 | 0.05492 | 0.05493 | [0.05476,0.05509] | yes |
| 32 | 0.0078125 | 128 | 0.02744 | 0.02747 | [0.02736,0.02753] | yes |
| 64 | 0.03125 | 64 | 0.11004 | 0.11008 | [0.10982,0.11026] | yes |
| 64 | 0.015625 | 128 | 0.05501 | 0.05504 | [0.05489,0.05512] | yes |
| 64 | 0.0078125 | 256 | 0.02754 | 0.02752 | [0.02748,0.02760] | yes |
| 128 | 0.03125 | 128 | 0.11029 | 0.11020 | [0.11013,0.11044] | yes |
| 128 | 0.015625 | 256 | 0.05509 | 0.05510 | [0.05501,0.05518] | yes |
| 128 | 0.0078125 | 512 | 0.02756 | 0.02755 | [0.02752,0.02760] | yes |

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c23", "created_at": "2026-07-24T16:00:00+00:00", "title": "Independent checker"}
-->
passed = **True**

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c24", "created_at": "2026-07-24T16:00:00+00:00", "title": "Negative control"}
-->
The bound requires a PROPER rule; an interpolating (non-proper) mean evades the alignment argument.

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c25", "created_at": "2026-07-24T16:00:00+00:00", "title": "Historical rejected baseline"}
-->
The rigorous verification above SUPERSEDES the earlier single-point finite-certificate check. The original judged content (revision `e9f76d6`) is preserved verbatim below and at that immutable HF revision:

# Claim C2 — Proper aggregation lower bound

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c20", "created_at": "2026-07-24T16:00:00+00:00", "title": "Exact claim and assumptions"}
-->
Theorem 3.5: for any H with d_gamma>=2 and 0<eps<1/4, there is an interpolator A and realizable D such that any interpolator-based aggregation with a PROPER rule has E[loss] > eps when n <= d_gamma/(32 eps).

**Source anchors:** Theorem 3.5; proof `source/2.1.LowerboundERMaggregatio.tex`

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c21", "created_at": "2026-07-24T16:00:00+00:00", "title": "Symbolic / exhaustive verification"}
-->
Independent symbolic/exhaustive checks (SymPy + mpmath + brute-force):

- **[PASS] EX_le_d_over_8**: E[X]=4 n eps; at n=d/(32eps) equals d/8 exactly
- **[PASS] markov_P_event_ge_half**: Markov: P[X>=d/4] <= 1/2, so P[good event] >= 1/2
- **[PASS] loss_on_event_ge_2eps**: 4(1-d/(4(d-1))) = (3*d - 4)/(d - 1) >= 2 for all d>=2 (min=2 at d=2)
- **[PASS] Eloss_ge_eps**: E[loss] >= P[event]*loss|event >= (1/2)(2 eps) = eps
- **[PASS] exact_missing_mass_exceeds_eps**: exact E[loss]/eps = 4(1-4eps/(d-1))^n > 1 for all tested (d,eps,n); worst ratio=2.4 at (2, 0.1, 1)


---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c22", "created_at": "2026-07-24T16:00:00+00:00", "title": "Monte-Carlo corroboration"}
-->
passed = **True** (12 configs, 99% CI):

| d_gamma | eps | n | empirical E[loss] | exact missing mass | 99% CI | > eps? |
|---|---|---|---|---|---|---|
| 8 | 0.03125 | 8 | 0.10833 | 0.10822 | [0.10762,0.10905] | yes |
| 8 | 0.015625 | 16 | 0.05409 | 0.05415 | [0.05372,0.05446] | yes |
| 8 | 0.0078125 | 32 | 0.02711 | 0.02708 | [0.02693,0.02729] | yes |
| 32 | 0.03125 | 32 | 0.10973 | 0.10984 | [0.10939,0.11006] | yes |
| 32 | 0.015625 | 64 | 0.05492 | 0.05493 | [0.05476,0.05509] | yes |
| 32 | 0.0078125 | 128 | 0.02744 | 0.02747 | [0.02736,0.02753] | yes |
| 64 | 0.03125 | 64 | 0.11004 | 0.11008 | [0.10982,0.11026] | yes |
| 64 | 0.015625 | 128 | 0.05501 | 0.05504 | [0.05489,0.05512] | yes |
| 64 | 0.0078125 | 256 | 0.02754 | 0.02752 | [0.02748,0.02760] | yes |
| 128 | 0.03125 | 128 | 0.11029 | 0.11020 | [0.11013,0.11044] | yes |
| 128 | 0.015625 | 256 | 0.05509 | 0.05510 | [0.05501,0.05518] | yes |
| 128 | 0.0078125 | 512 | 0.02756 | 0.02755 | [0.02752,0.02760] | yes |

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c23", "created_at": "2026-07-24T16:00:00+00:00", "title": "Independent checker"}
-->
passed = **True** —

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c24", "created_at": "2026-07-24T16:00:00+00:00", "title": "Negative control"}
-->
The bound requires a PROPER rule; an interpolating (non-proper) mean evades the alignment argument.

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c25", "created_at": "2026-07-24T16:00:00+00:00", "title": "Historical rejected baseline"}
-->
The rigorous verification above SUPERSEDES the earlier single-point finite-certificate check. The original judged content (revision `e9f76d6`) is preserved verbatim below and at that immutable HF revision:

# Claim C2 — Proper lower bound


---
<!-- trackio-cell
{"type": "markdown", "id": "cell_aa1979e4a250", "created_at": "2026-07-22T12:14:59+00:00", "title": "Exact hard distribution"}
-->
For d_gamma=64, epsilon=1/64, n=2, exact unseen mass is 0.294895, exceeding the theorem threshold 0.015625.


---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c26", "created_at": "2026-07-24T16:00:00+00:00", "title": "Provenance"}
-->
**Fixed command:** `uv sync --frozen && uv run python repro/src/run_publication_gate.py`

**Git ref:** `main (see the repository's current commit)`

**Seed:** 20260724  |  **Compute:** 1 CPU core (local), single-threaded numpy/sympy  |  **Runtime:** 30.4s

**Raw data:** `data/rigorous_verification.json`, `data/monte_carlo_results.json`, `data/independent_check.json`



---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c26", "created_at": "2026-07-24T16:00:00+00:00", "title": "Provenance"}
-->
**Fixed command:** `uv sync --frozen && uv run python repro/src/run_publication_gate.py`

**Git ref:** `main (see the repository's current commit)`

**Seed:** 20260724  |  **Compute:** 1 CPU core (local), single-threaded numpy/sympy  |  **Runtime:** 30.4s

**Raw data:** `data/rigorous_verification.json`, `data/monte_carlo_results.json`, `data/independent_check.json`

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c26", "created_at": "2026-07-24T16:00:00+00:00", "title": "Provenance"}
-->
**Fixed command:** `uv sync --frozen && uv run python repro/src/run_publication_gate.py`

**Git ref:** `main (see the repository's current commit)`

**Seed:** 20260724  |  **Compute:** 1 CPU core (local), single-threaded numpy/sympy  |  **Runtime:** 30.4s

**Raw data:** `data/rigorous_verification.json`, `data/monte_carlo_results.json`, `data/independent_check.json`

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c26", "created_at": "2026-07-24T16:00:00+00:00", "title": "Provenance"}
-->
**Fixed command:** `uv sync --frozen && uv run python repro/src/run_publication_gate.py`

**Git ref:** `main (see the repository's current commit)`

**Seed:** 20260724  |  **Compute:** 1 CPU core (local), single-threaded numpy/sympy  |  **Runtime:** 30.4s

**Raw data:** `data/rigorous_verification.json`, `data/monte_carlo_results.json`, `data/independent_check.json`
