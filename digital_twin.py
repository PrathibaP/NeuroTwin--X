from __future__ import annotations

from neurotwinx.schema import CognitiveState, DigitalTwin
from neurotwinx.utils import clamp


class DigitalTwinEngine:
    """Creates a patient-specific adaptive digital twin from projected state."""

    def personalize(self, state: CognitiveState) -> DigitalTwin:
        plan = ["clinical review"]
        if "physiology" in state.dominant_drivers:
            plan.append("gait, sleep, and autonomic monitoring")
        if "language" in state.dominant_drivers:
            plan.append("speech and semantic drift assessment")
        if "imaging" in state.dominant_drivers:
            plan.append("neuroimaging follow-up")
        if state.projected_24m_risk >= 0.65:
            plan.append("high-touch caregiver support")
        confidence = clamp(0.92 - abs(state.projected_24m_risk - state.current_risk))
        return DigitalTwin(
            patient_id=state.patient_id,
            state=state,
            intervention_plan=plan,
            confidence=confidence,
        )

