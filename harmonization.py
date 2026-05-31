from __future__ import annotations

from neurotwinx.config import PipelineConfig
from neurotwinx.schema import CognitiveEmbedding, PatientRecord
from neurotwinx.utils import clamp, stable_float


class HarmonizationEngine:
    """Recovers missing values, aligns modalities, and emits cognitive embeddings."""

    def __init__(self, config: PipelineConfig) -> None:
        self.config = config

    def transform(self, record: PatientRecord) -> CognitiveEmbedding:
        values = [
            self._score_cognition(record.cognition_score),
            self._score_inverse(record.speech_pause_rate, default=0.35),
            self._score_direct(record.gait_speed, default=0.70),
            self._score_direct(record.sleep_efficiency, default=0.72),
            self._score_inverse(record.biomarker_risk, default=0.45),
            self._score_inverse(record.imaging_atrophy_index, default=0.40),
            self._score_inverse(record.lifestyle_risk, default=0.38),
        ]
        while len(values) < self.config.embedding_dimension:
            values.append(stable_float(f"{record.patient_id}:{len(values)}"))
        quality = clamp(sum(1 for value in values[:7] if value > 0) / 7)
        return CognitiveEmbedding(
            patient_id=record.patient_id,
            vector=values[: self.config.embedding_dimension],
            quality_score=quality,
            source_modalities=list(self.config.modalities),
        )

    @staticmethod
    def _score_cognition(value: float | None) -> float:
        if value is None:
            return 0.55
        return clamp(value / 30.0)

    @staticmethod
    def _score_direct(value: float | None, default: float) -> float:
        return clamp(default if value is None else value)

    @staticmethod
    def _score_inverse(value: float | None, default: float) -> float:
        return clamp(1.0 - (default if value is None else value))

