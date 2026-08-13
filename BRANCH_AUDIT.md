# Branch audit

The repository had two research branches. Both tips are ancestors of the
current `main` tip `d0bde10`, so no branch-only work is being discarded.

| Historical branch | Role | Disposition |
| --- | --- | --- |
| `orx/baseline-toy-verification` (`cc2b59e`) | Added the initial `uv` environment, fixed entrypoint, and six finite certificates. | Integrated indirectly: it is an ancestor of the rigorous branch and its legacy checker/output remain available in `repro/src/verify_aggregation.py` and `outputs/verification.json`. |
| `orx/rigorous-symbolic-verification` (`62b82bc`) | Added the source-grounded constructions, 30 symbolic/exhaustive checks, 39 Monte-Carlo configurations, independent checker, report, figures, notebook, and raw JSON evidence. | Integrated into `main` by the merge commit `d0bde10`. |

The ancestry checks were run with:

```bash
git merge-base --is-ancestor cc2b59e7d6bf8dbbe0bc5fdd6751a749344c25f4 main
git merge-base --is-ancestor 62b82bc49a651a13305f98080b2112f5b7b962d9 main
```

After the final push, the old `orx/*` refs are removed. `main` and the
committed evidence files are the authoritative public surface.
