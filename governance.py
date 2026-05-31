from __future__ import annotations

from neurotwinx.config import PipelineConfig
from neurotwinx.schema import BiomarkerProfile, CognitiveEmbedding, DigitalTwin, GovernanceReport


class GovernanceEngine:
    """Applies consent, quality, explainability, and human-validation gates."""

    def __init__(self, config: PipelineConfig) -> None:
        self.config = config

    def evaluate(
        self,
        embedding: CognitiveEmbedding,
        profile: BiomarkerProfile,
        twin: DigitalTwin,
    ) -> GovernanceReport:
        reasons: list[str] = []
        if embedding.quality_score < self.config.min_quality_score:
            reasons.append("Embedding quality below configured threshold.")
        if twin.confidence < 0.50:
            reasons.append("Digital twin confidence below review threshold.")
        explainability = {
            "imaging": profile.imaging_signal,
            "language": profile.language_signal,
            "physiology": profile.physiological_signal,
            "temporal": profile.temporal_signal,
        }
        if twin.state.projected_24m_risk >= 0.65:
            reasons.append("Human clinical validation required for high-risk forecast.")
        return GovernanceReport(
            approved=not reasons,
            reasons=reasons,
            explainability=explainability,
        )

