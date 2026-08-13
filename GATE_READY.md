# Publication gate record

- Scoped claim contracts supported: `6/6`.
- Symbolic/exhaustive checks: `30/30`.
- Monte-Carlo corroboration: `39` configurations with 99% intervals.
- Independent checker: passed.
- Paper-level status: `INCONCLUSIVE`; no paper theorem is claimed formally
  proven by finite computation.
- Source SHA-256:
  `6e752d4e47e65b1c37a3dc6f25c31de059ae4de6d83d40397846ff850fe25aec`.

Run:

```bash
uv sync --frozen
uv run python repro/src/run_publication_gate.py
```
