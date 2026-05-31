from __future__ import annotations

from neurotwinx.schema import BiomarkerProfile, CognitiveState
from neurotwinx.utils import clamp


class CognitiveWorldModel:
    """Projects cognitive state transitions over future horizons."""

    def simulate(self, profile: BiomarkerProfile) -> CognitiveState:
        current = profile.composite_risk
        projected_12m = clamp(current + 0.08 * profile.temporal_signal + 0.04 * profile.imaging_signal)
        projected_24m = clamp(projected_12m + 0.10 * profile.temporal_signal)
        drivers = self._drivers(profile)
        return CognitiveState(
            patient_id=profile.patient_id,
            current_risk=current,
            projected_12m_risk=projected_12m,
            projected_24m_risk=projected_24m,
            dominant_drivers=drivers,
        )

    @staticmethod
    def _drivers(profile: BiomarkerProfile) -> list[str]:
        pairs = {
            "imaging": profile.imaging_signal,
            "language": profile.language_signal,
            "physiology": profile.physiological_signal,
            "temporal": profile.temporal_signal,
        }
        return [name for name, _ in sorted(pairs.items(), key=lambda item: item[1], reverse=True)[:3]]

