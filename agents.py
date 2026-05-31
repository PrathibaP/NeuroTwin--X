from __future__ import annotations

from neurotwinx.schema import BiomarkerProfile, DigitalTwin


class ResearchOrchestrator:
    """Coordinates specialist agents for hypothesis generation and research planning."""

    def generate_hypotheses(self, twin: DigitalTwin, profile: BiomarkerProfile) -> list[str]:
        hypotheses = []
        if profile.language_signal > 0.55:
            hypotheses.append("Speech pause rate and semantic drift may precede functional decline.")
        if profile.imaging_signal > 0.55:
            hypotheses.append("Atrophy-linked embeddings may improve near-term MCI forecasting.")
        if profile.physiological_signal > 0.55:
            hypotheses.append("Gait and sleep instability may be an actionable risk cluster.")
        if twin.state.projected_24m_risk > 0.70:
            hypotheses.append("Counterfactual intervention simulation should prioritize caregiver burden.")
        return hypotheses or ["Continue longitudinal monitoring to strengthen signal confidence."]

