from pydantic import BaseModel
from typing import Optional


class PlanStep(BaseModel):
    action: str
    column: Optional[str] = None
    method: Optional[str] = None


class PreprocessingPlan(BaseModel):
    steps: list[PlanStep]