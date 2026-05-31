from __future__ import annotations

from neurotwinx.schema import BiomarkerProfile, CognitiveEmbedding
from neurotwinx.utils import clamp, mean


class BiomarkerDiscoveryEngine:
    """Extracts imaging, language, physiological, and temporal biomarker signals."""

    def profile(self, embedding: CognitiveEmbedding) -> BiomarkerProfile:
        vector = embedding.vector
        imaging = 1 - mean(vector[4:6])
        language = 1 - vector[1]
        physiological = 1 - mean(vector[2:4])
        temporal = 1 - mean(vector[6:10])
        composite = clamp(
            0.34 * imaging + 0.24 * language + 0.22 * physiological + 0.20 * temporal
        )
        return BiomarkerProfile(
            patient_id=embedding.patient_id,
            imaging_signal=clamp(imaging),
            language_signal=clamp(language),
            physiological_signal=clamp(physiological),
            temporal_signal=clamp(temporal),
            composite_risk=composite,
        )

