from __future__ import annotations

import argparse
import json
from dataclasses import asdict

from neurotwinx.pipeline import NeuroTwinXPipeline
from neurotwinx.schema import PatientRecord


def demo_record() -> PatientRecord:
    return PatientRecord(
        patient_id="demo-001",
        cohort="SANSCOG",
        consented=True,
        age=72,
        sex="F",
        visit_month=18,
        cognition_score=23,
        speech_pause_rate=0.42,
        gait_speed=0.68,
        sleep_efficiency=0.71,
        biomarker_risk=0.48,
        imaging_atrophy_index=0.37,
        lifestyle_risk=0.31,
    )


def run_demo() -> int:
    result = NeuroTwinXPipeline().run_patient(demo_record())
    print(json.dumps(asdict(result), indent=2))
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="NeuroTwinX pipeline CLI")
    subparsers = parser.add_subparsers(dest="command", required=True)
    subparsers.add_parser("run-demo", help="Run the deterministic demo pipeline")
    return parser


def main() -> int:
    args = build_parser().parse_args()
    if args.command == "run-demo":
        return run_demo()
    raise ValueError(f"Unsupported command: {args.command}")


if __name__ == "__main__":
    raise SystemExit(main())

