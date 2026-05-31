from __future__ import annotations

from dataclasses import asdict

from neurotwinx.pipeline import NeuroTwinXPipeline
from neurotwinx.schema import PatientRecord


def create_app():
    try:
        from fastapi import FastAPI
        from fastapi.responses import HTMLResponse
        from pydantic import BaseModel, Field
    except ImportError as exc:
        raise RuntimeError("Install API dependencies with: pip install -e '.[api]'") from exc

    class PatientPayload(BaseModel):
        patient_id: str
        cohort: str = "SANSCOG"
        consented: bool = True
        age: float = Field(ge=0, le=120)
        sex: str
        visit_month: int = Field(ge=0)
        cognition_score: float | None = None
        speech_pause_rate: float | None = None
        gait_speed: float | None = None
        sleep_efficiency: float | None = None
        biomarker_risk: float | None = None
        imaging_atrophy_index: float | None = None
        lifestyle_risk: float | None = None

    app = FastAPI(
        title="NeuroTwinX API",
        version="0.1.0",
        description="Explainable cognitive digital twin inference API.",
    )
    pipeline = NeuroTwinXPipeline()

    @app.get("/health")
    def health() -> dict[str, str]:
        return {"status": "ok"}

    @app.get("/", response_class=HTMLResponse)
    @app.get("/console", response_class=HTMLResponse)
    def console() -> str:
        return """
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>NeuroTwinX Console</title>
  <style>
    :root {
      color-scheme: light;
      font-family: Inter, ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
      background: #f6f8fb;
      color: #17202a;
    }
    body { margin: 0; }
    main { max-width: 1120px; margin: 0 auto; padding: 32px 20px; }
    header { display: flex; justify-content: space-between; gap: 16px; align-items: end; margin-bottom: 24px; }
    h1 { margin: 0 0 6px; font-size: 32px; letter-spacing: 0; }
    p { margin: 0; color: #526070; }
    .status { padding: 8px 10px; border-radius: 6px; background: #e9f7ef; color: #196f3d; font-weight: 700; }
    section { background: #ffffff; border: 1px solid #dce3eb; border-radius: 8px; padding: 18px; }
    .grid { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 12px; }
    label { display: grid; gap: 6px; font-size: 13px; font-weight: 700; color: #2f3b48; }
    input, select {
      width: 100%; box-sizing: border-box; border: 1px solid #c7d0da; border-radius: 6px;
      padding: 10px 11px; font: inherit; background: #ffffff; color: #17202a;
    }
    button {
      margin-top: 16px; border: 0; border-radius: 6px; background: #155eef; color: #ffffff;
      padding: 11px 14px; font-weight: 800; cursor: pointer;
    }
    pre {
      margin: 18px 0 0; min-height: 220px; overflow: auto; border-radius: 8px;
      background: #101828; color: #e6edf3; padding: 16px; line-height: 1.45;
    }
    @media (max-width: 760px) {
      header { display: block; }
      .status { display: inline-block; margin-top: 12px; }
      .grid { grid-template-columns: 1fr; }
    }
  </style>
</head>
<body>
  <main>
    <header>
      <div>
        <h1>NeuroTwinX Console</h1>
        <p>Run a local explainable cognitive digital twin forecast.</p>
      </div>
      <div class="status">API online</div>
    </header>
    <section>
      <form id="forecast-form">
        <div class="grid">
          <label>Patient ID <input name="patient_id" value="demo-001" required /></label>
          <label>Cohort <select name="cohort"><option>SANSCOG</option><option>TLSA</option><option>FEDERATED_SITE_A</option></select></label>
          <label>Sex <select name="sex"><option>F</option><option>M</option><option>Other</option></select></label>
          <label>Age <input name="age" type="number" value="72" min="0" max="120" /></label>
          <label>Visit Month <input name="visit_month" type="number" value="18" min="0" /></label>
          <label>Cognition Score <input name="cognition_score" type="number" value="23" step="0.01" /></label>
          <label>Speech Pause Rate <input name="speech_pause_rate" type="number" value="0.42" step="0.01" /></label>
          <label>Gait Speed <input name="gait_speed" type="number" value="0.68" step="0.01" /></label>
          <label>Sleep Efficiency <input name="sleep_efficiency" type="number" value="0.71" step="0.01" /></label>
          <label>Biomarker Risk <input name="biomarker_risk" type="number" value="0.48" step="0.01" /></label>
          <label>Imaging Atrophy Index <input name="imaging_atrophy_index" type="number" value="0.37" step="0.01" /></label>
          <label>Lifestyle Risk <input name="lifestyle_risk" type="number" value="0.31" step="0.01" /></label>
        </div>
        <button type="submit">Run Forecast</button>
      </form>
      <pre id="result">Click "Run Forecast" to call /v1/patients/forecast.</pre>
    </section>
  </main>
  <script>
    const numericFields = new Set([
      "age", "visit_month", "cognition_score", "speech_pause_rate", "gait_speed",
      "sleep_efficiency", "biomarker_risk", "imaging_atrophy_index", "lifestyle_risk"
    ]);
    document.getElementById("forecast-form").addEventListener("submit", async (event) => {
      event.preventDefault();
      const data = Object.fromEntries(new FormData(event.currentTarget));
      for (const key of numericFields) data[key] = Number(data[key]);
      data.consented = true;
      const result = document.getElementById("result");
      result.textContent = "Running forecast...";
      try {
        const response = await fetch("/v1/patients/forecast", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify(data)
        });
        result.textContent = JSON.stringify(await response.json(), null, 2);
      } catch (error) {
        result.textContent = String(error);
      }
    });
  </script>
</body>
</html>
"""

    @app.post("/v1/patients/forecast")
    def forecast(payload: PatientPayload) -> dict:
        record = PatientRecord(**payload.model_dump())
        return asdict(pipeline.run_patient(record))

    return app
