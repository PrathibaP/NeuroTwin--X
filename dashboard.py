from __future__ import annotations

from neurotwinx.schema import DigitalTwin, GovernanceReport


class PopulationDashboard:
    """Aggregates patient-level outputs into population intelligence metrics."""

    def summarize(self, twin: DigitalTwin, governance: GovernanceReport) -> dict[str, float]:
        return {
            "current_risk": round(twin.state.current_risk, 4),
            "projected_12m_risk": round(twin.state.projected_12m_risk, 4),
            "projected_24m_risk": round(twin.state.projected_24m_risk, 4),
            "confidence": round(twin.confidence, 4),
            "governance_approved": 1.0 if governance.approved else 0.0,
        }

