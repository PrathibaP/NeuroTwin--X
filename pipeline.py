from __future__ import annotations

from neurotwinx.agents import ResearchOrchestrator
from neurotwinx.biomarker import BiomarkerDiscoveryEngine
from neurotwinx.config import PipelineConfig
from neurotwinx.dashboard import PopulationDashboard
from neurotwinx.data_fabric import LongitudinalDataFabric
from neurotwinx.digital_twin import DigitalTwinEngine
from neurotwinx.governance import GovernanceEngine
from neurotwinx.harmonization import HarmonizationEngine
from neurotwinx.memory import MemoryAugmentationEngine
from neurotwinx.schema import PatientRecord, PipelineResult
from neurotwinx.world_model import CognitiveWorldModel


class NeuroTwinXPipeline:
    """End-to-end orchestration for the NeuroTwinX ML pipeline."""

    def __init__(self, config: PipelineConfig | None = None) -> None:
        self.config = config or PipelineConfig.from_env()
        self.data_fabric = LongitudinalDataFabric(self.config)
        self.harmonization = HarmonizationEngine(self.config)
        self.biomarkers = BiomarkerDiscoveryEngine()
        self.world_model = CognitiveWorldModel()
        self.digital_twin = DigitalTwinEngine()
        self.agents = ResearchOrchestrator()
        self.memory = MemoryAugmentationEngine()
        self.governance = GovernanceEngine(self.config)
        self.dashboard = PopulationDashboard()

    def run_patient(self, record: PatientRecord) -> PipelineResult:
        accepted = self.data_fabric.ingest([record])
        if not accepted:
            raise PermissionError("Record was rejected by consent or cohort policy.")
        embedding = self.harmonization.transform(accepted[0])
        profile = self.biomarkers.profile(embedding)
        state = self.world_model.simulate(profile)
        twin = self.digital_twin.personalize(state)
        governance = self.governance.evaluate(embedding, profile, twin)
        return PipelineResult(
            patient_id=record.patient_id,
            twin=twin,
            governance=governance,
            research_hypotheses=self.agents.generate_hypotheses(twin, profile),
            memory_support=self.memory.recommend(twin),
            dashboard_metrics=self.dashboard.summarize(twin, governance),
        )

