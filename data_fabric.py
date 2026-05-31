from __future__ import annotations

from neurotwinx.config import PipelineConfig
from neurotwinx.schema import PatientRecord


class LongitudinalDataFabric:
    """Validates and normalizes multi-cohort patient records before modeling."""

    def __init__(self, config: PipelineConfig) -> None:
        self.config = config

    def ingest(self, records: list[PatientRecord]) -> list[PatientRecord]:
        accepted: list[PatientRecord] = []
        for record in records:
            if record.cohort not in self.config.cohorts:
                raise ValueError(f"Unsupported cohort: {record.cohort}")
            if self.config.require_consent and not record.consented:
                continue
            accepted.append(record)
        return accepted

