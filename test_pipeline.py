from __future__ import annotations

import unittest
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from neurotwinx.pipeline import NeuroTwinXPipeline
from neurotwinx.schema import PatientRecord


class PipelineTest(unittest.TestCase):
    def test_pipeline_returns_governed_result(self) -> None:
        record = PatientRecord(
            patient_id="test-001",
            cohort="SANSCOG",
            consented=True,
            age=74,
            sex="F",
            visit_month=12,
            cognition_score=21,
            speech_pause_rate=0.5,
            gait_speed=0.61,
            sleep_efficiency=0.66,
            biomarker_risk=0.52,
            imaging_atrophy_index=0.42,
            lifestyle_risk=0.33,
        )
        result = NeuroTwinXPipeline().run_patient(record)
        self.assertEqual(result.patient_id, "test-001")
        self.assertGreaterEqual(result.twin.state.projected_24m_risk, 0)
        self.assertLessEqual(result.twin.state.projected_24m_risk, 1)
        self.assertIn("projected_24m_risk", result.dashboard_metrics)

    def test_non_consented_record_is_rejected(self) -> None:
        record = PatientRecord(
            patient_id="test-002",
            cohort="SANSCOG",
            consented=False,
            age=70,
            sex="M",
            visit_month=0,
        )
        with self.assertRaises(PermissionError):
            NeuroTwinXPipeline().run_patient(record)


if __name__ == "__main__":
    unittest.main()
