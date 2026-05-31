from __future__ import annotations

import os
from dataclasses import dataclass, field
from pathlib import Path


@dataclass(frozen=True)
class PipelineConfig:
    name: str = "NeuroTwinX"
    environment: str = "local"
    cohorts: tuple[str, ...] = ("SANSCOG", "TLSA", "FEDERATED_SITE_A")
    modalities: tuple[str, ...] = (
        "mri",
        "pet",
        "cognition",
        "speech",
        "retina",
        "gait",
        "sleep",
        "biomarkers",
        "wearables",
        "lifestyle",
        "autonomic",
    )
    min_quality_score: float = 0.65
    require_consent: bool = True
    embedding_dimension: int = 16
    artifact_root: Path = field(default_factory=lambda: Path("artifacts"))

    @classmethod
    def from_env(cls) -> "PipelineConfig":
        return cls(
            environment=os.getenv("NEUROTWINX_ENV", "local"),
            artifact_root=Path(os.getenv("NEUROTWINX_ARTIFACT_ROOT", "artifacts")),
        )

