from pathlib import Path

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.services.risk_engine import RiskEngine


class PromptOrchestrator:
    """Joins the prompt files of the chosen levels (app/prompts/<level>.*) into one context."""

    folder = Path(__file__).parent / "prompts"

    def assemble_context(self, levels: list[str]) -> str:
        parts = []
        for level in levels:
            for f in sorted(self.folder.rglob(f"{Path(level).name}*")):
                if f.suffix in (".md", ".txt", ".yaml", ".yml"):
                    parts.append(f.read_text(encoding="utf-8"))
        return "\n\n".join(parts)


router = APIRouter(prefix="/api/gio", tags=["GIO"])
orchestrator = PromptOrchestrator()
risk_engine = RiskEngine()

class AnalysisRequest(BaseModel):
    query: str
    levels: list[str] = ["level1_root_brain", "level2_industry_discovery"]

@router.post("/analyze")
async def analyze(request: AnalysisRequest):
    try:
        system_context = orchestrator.assemble_context(request.levels)
        return {
            "status": "success",
            "context_used": request.levels,
            "response": f"GIO analysis for: {request.query} initiated using {request.levels} levels."
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/simulate")
async def simulate():
    """Trigger the systemic risk simulator."""
    return risk_engine.check_systemic_risk()
