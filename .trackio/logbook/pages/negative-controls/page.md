# Negative Controls

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_nc1", "created_at": "2026-07-24T16:00:00+00:00", "title": "C2/C3 proper-vs-interpolating"}
-->
The mean r(0,1)=0.5 of inputs {0,1} is interpolating but NOT proper, confirming C3's stronger hypothesis is needed beyond C2's proper-rule bound. Retained from the finite certificate and still checked.

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_nc2", "created_at": "2026-07-24T16:00:00+00:00", "title": "C5 pair-event bound retained"}
-->
The median bound uses the valid source pair-event bound q^2(3-2q)<=3q^2 (slack 2q^3>=0), NOT an invalid pointwise improvement over one interpolator. An earlier adversarial audit rejected the latter.

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_nc3", "created_at": "2026-07-24T16:00:00+00:00", "title": "C6 domain guard"}
-->
The log-separation check only uses eps < 1/(64e) (the theorem's stated domain); including eps >= 1/(64e) would make the n-bound negative/vacuous.
