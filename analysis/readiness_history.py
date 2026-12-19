"""Compare dated assessment snapshots using the existing readiness policy."""
import argparse
import json
from datetime import date
from pathlib import Path

from analysis.evaluate_operational_readiness import (
    evaluate_readiness_dataset, load_readiness_assessments, load_readiness_initiatives,
)


def review_history(initiatives, snapshots):
    previous = {}
    history = []
    for day, assessments in sorted(snapshots.items()):
        for result in evaluate_readiness_dataset(initiatives, assessments):
            prior = previous.get(result.initiative_id, set())
            resolved = {item.control_id for item in result.control_traces if item.is_resolved}
            unresolved = set(result.unresolved_control_ids)
            history.append({
                "date": day.isoformat(), "initiative": result.initiative_id,
                "decision": result.decision.value, "unresolved": sorted(unresolved),
                "closed": sorted(prior & resolved),
                "closure_evidence": {
                    item.control_id: item.evidence_ref for item in result.control_traces
                    if item.control_id in prior and item.is_resolved
                },
            })
            previous[result.initiative_id] = unresolved
    return history


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("snapshots", nargs="+", type=Path, help="Evidence CSV files named YYYY-MM-DD.csv")
    args = parser.parse_args()
    initiatives = load_readiness_initiatives()
    snapshots = {date.fromisoformat(path.stem): load_readiness_assessments(initiatives, path)
                 for path in args.snapshots}
    if len(snapshots) != len(args.snapshots):
        parser.error("Provide at most one snapshot per date.")
    print(json.dumps(review_history(initiatives, snapshots), indent=2))


if __name__ == "__main__":
    main()
