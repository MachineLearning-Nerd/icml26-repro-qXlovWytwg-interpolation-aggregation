# Tests and Gate

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_tg1", "created_at": "2026-07-24T16:00:00+00:00", "title": "Unit tests"}
-->
`repro/tests/test_aggregation.py`: 4 tests (original 6 finite certificates + 2 rigorous regression tests asserting all 30 symbolic checks pass). All pass.

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_tg2", "created_at": "2026-07-24T16:00:00+00:00", "title": "Fail-closed gate"}
-->
`verify_all.py` exits nonzero if any of: a symbolic check fails, the Monte-Carlo contradicts the theorem (CI on wrong side), or the independent checker fails. Current state: overall_pass = **True**.

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_tg3", "created_at": "2026-07-24T16:00:00+00:00", "title": "Provenance"}
-->
**Fixed command:** `uv sync --frozen && uv run python repro/src/run_publication_gate.py`

**Git ref:** `main (see the repository's current commit)`

**Seed:** 20260724  |  **Compute:** 1 CPU core (local), single-threaded numpy/sympy  |  **Runtime:** 30.4s

**Raw data:** `data/rigorous_verification.json`, `data/monte_carlo_results.json`, `data/independent_check.json`
