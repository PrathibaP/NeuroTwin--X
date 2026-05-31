from __future__ import annotations

from neurotwinx.schema import DigitalTwin


class MemoryAugmentationEngine:
    """Produces non-clinical memory support prompts for patient and caregiver workflows."""

    def recommend(self, twin: DigitalTwin) -> list[str]:
        support = ["build life memory graph", "curate digital memory vault"]
        if twin.state.current_risk > 0.45:
            support.append("schedule conversational recall sessions")
        if twin.state.projected_24m_risk > 0.65:
            support.append("prioritize family voice, music, and photo reinforcement")
        return support

