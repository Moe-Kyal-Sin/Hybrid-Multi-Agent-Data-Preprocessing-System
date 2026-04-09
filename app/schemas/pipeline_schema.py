from pydantic import BaseModel

from app.schemas.agent_schema import (
    AnalysisAgentOutput,
    ExplanationAgentOutput,
    PlanningAgentOutput,
    ValidationAgentOutput,
)
from app.schemas.profile_schema import DatasetProfile
from app.schemas.result_schema import ValidationResult


class PipelineResponse(BaseModel):
    filename: str
    profile: DatasetProfile
    analysis: AnalysisAgentOutput
    planning: PlanningAgentOutput
    plan_validation: ValidationAgentOutput
    explanation: ExplanationAgentOutput
    original_preview: list[dict]
    processed_preview: list[dict]
    executed_steps: list[str]
    processed_rows: int
    processed_columns: int
    validation: ValidationResult
    report: str
    message: str