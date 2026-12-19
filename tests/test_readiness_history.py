from datetime import date
from dataclasses import replace
import unittest

from analysis.evaluate_operational_readiness import load_readiness_assessments, load_readiness_initiatives
from analysis.readiness_history import review_history


class ReadinessHistoryTest(unittest.TestCase):
    def test_missing_stale_closed_reopened_and_reproducible(self):
        initiatives = load_readiness_initiatives()
        owner = next(item for item in initiatives if item.initiative_id == "INIT-ALPHA")
        passed = [item for item in load_readiness_assessments(initiatives)
                  if item.initiative_id == owner.initiative_id]
        test = next(item for item in passed if item.control_id == "TEST_EVIDENCE")
        missing = [item for item in passed if item != test]
        stale = missing + [replace(test, status="UNKNOWN", evidence_state="STALE", follow_up="Re-test")]
        days = dict(zip([date(2026, 12, i) for i in range(1, 5)], [missing, stale, passed, missing]))
        result = review_history([owner], days)
        self.assertEqual(result, review_history([owner], dict(reversed(list(days.items())))))
        self.assertEqual([item["closed"] for item in result], [[], [], ["TEST_EVIDENCE"], []])
        self.assertEqual(result[2]["closure_evidence"], {"TEST_EVIDENCE": test.evidence_ref})
        self.assertIn("TEST_EVIDENCE", result[0]["unresolved"])
        self.assertIn("TEST_EVIDENCE", result[3]["unresolved"])
        self.assertNotEqual(result[1]["decision"], result[2]["decision"])
