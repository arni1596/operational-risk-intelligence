# Operational risk review

> Archived exploratory study. The scoring and readiness examples remain available for reference; the weights and thresholds are illustrative and not production controls.

Two Python workflows for reviewing fictional operations data: one ranks work by risk signals, the other checks whether required readiness evidence is present. A low risk score does not mean an initiative is ready.

## Risk scoring

[The scoring rules](logic/risk_score.py) combine four inputs:

```text
0.4 × overdue days + 0.3 × handoffs + 0.2 × priority weight + 0.1 × rework count
```

Scores use decimal arithmetic and half-up rounding. A rounded score of 0–30 is Stable, 31–60 is Watch, and 61 or higher is At Risk. These weights are illustrative, not a model fitted to observed outcomes.

The [sample review](reporting/risk_review_summary.md) contains eight fictional items: four stable, three watch, and one at risk. OPS-1042, for example, scores 61 from 120 overdue days, eight handoffs, a priority weight of 50 and six rework events.

## Readiness

[The readiness rules](logic/readiness_gate.py) distinguish a failed blocking control from missing or stale evidence. The [sample readiness report](reporting/operational_readiness_summary.md) contains five initiatives:

| Decision | Count |
| --- | ---: |
| Ready | 1 |
| Ready with follow-up | 1 |
| Needs review | 2 |
| Blocked | 1 |

INIT-DELTA is blocked even though its evidence coverage is 100%: the dependency resolution control failed. Evidence coverage is not a measure of control success.

## Run locally

From the repository root:

```sh
python -m unittest discover -s tests
python analysis/evaluate_operational_risk.py
python analysis/analyze_threshold_sensitivity.py
python analysis/build_operational_review_dashboard.py
python analysis/evaluate_operational_readiness.py
```

Generated reports are saved in [reporting/](reporting/). CI checks Python 3.11 and 3.12 and checks for stale generated outputs.

To compare two full readiness snapshots using the same initiative inventory and assessment schema:

```sh
python -m analysis.readiness_history path/2026-12-01.csv path/2026-12-02.csv
```

## Notes and limitations

- [Scoring rules](logic/risk_scoring.md) and [risk limitations](governance/limitations.md)
- [Readiness policy and assumptions](governance/readiness_assurance.md)
- [Sample data](data/README.md) and [report formats](reporting/README.md)

All sample data is fictional. The rules prioritize human review; they do not predict failure, verify external evidence, certify compliance or authorize deployment. The readiness history compares supplied evidence states rather than independently validating the artifacts.

AI assisted with implementation and regression testing.
