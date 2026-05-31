from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass(slots=True)
class PatientRecord:
    patient_id: str
    cohort: str
    consented: bool
    age: float
    sex: str
    visit_month: int
    cognition_score: float | None = None
    speech_pause_rate: float | None = None
    gait_speed: float | None = None
    sleep_efficiency: float | None = None
    biomarker_risk: float | None = None
    imaging_atrophy_index: float | None = None
    lifestyle_risk: float | None = None
    metadata: dict[str, Any] = field(default_factory=dict)


@dataclass(slots=True)
class CognitiveEmbedding:
    patient_id: str
    vector: list[float]
    quality_score: float
    source_modalities: list[str]


@dataclass(slots=True)
class BiomarkerProfile:
    patient_id: str
    imaging_signal: float
    language_signal: float
    physiological_signal: float
    temporal_signal: float
    composite_risk: float


@dataclass(slots=True)
class CognitiveState:
    patient_id: str
    current_risk: float
    projected_12m_risk: float
    projected_24m_risk: float
    dominant_drivers: list[str]


@dataclass(slots=True)
class DigitalTwin:
    patient_id: str
    state: CognitiveState
    intervention_plan: list[str]
    confidence: float


@dataclass(slots=True)
class GovernanceReport:
    approved: bool
    reasons: list[str]
    explainability: dict[str, float]
    generated_at: str = field(
        default_factory=lambda: datetime.now(timezone.utc).isoformat()
    )


@dataclass(slots=True)
class PipelineResult:
    patient_id: str
    twin: DigitalTwin
    governance: GovernanceReport
    research_hypotheses: list[str]
    memory_support: list[str]
    dashboard_metrics: dict[str, float]

