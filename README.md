# Operational risk and readiness

## What it does

Scores fictional work items from overdue days, handoffs, priority and rework. Separately checks readiness evidence and writes review reports.

## Quickstart

```sh
python --version
python analysis/evaluate_operational_risk.py && python analysis/analyze_threshold_sensitivity.py && python analysis/build_operational_review_dashboard.py && python analysis/evaluate_operational_readiness.py
python -m unittest discover -s tests
```

## Architecture & trade-offs

The standard-library Python rules score urgency independently of readiness. Missing or stale evidence can block readiness even for low-risk work; weights and thresholds are illustrative, not calibrated probabilities. [Scoring rules](logic/risk_scoring.md) and [readiness limitations](governance/readiness_assurance.md) document the assumptions.

## Live demo / proof

[Risk report](reporting/risk_review_summary.md) · [Readiness report](reporting/operational_readiness_summary.md) · [Tests](tests/). The eight-item example classified one at risk, three watch and four stable.
