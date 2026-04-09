from pydantic import BaseModel
from typing import Optional

from app.schemas.plan_schema import PreprocessingPlan


class DetectedIssue(BaseModel):
    issue_type: str
    column: Optional[str] = None
    severity: str
    description: str


class AnalysisAgentOutput(BaseModel):
    numeric_columns: list[str]
    categorical_columns: list[str]
    columns_with_missing_values: list[str]
    duplicate_rows: int
    detected_issues: list[DetectedIssue]
    summary: str


class PlanningReason(BaseModel):
    action: str
    column: Optional[str] = None
    reason: str


class PlanningAgentOutput(BaseModel):
    plan: PreprocessingPlan
    reasoning: list[PlanningReason]
    warnings: list[str]
    summary: str


class ValidationAgentOutput(BaseModel):
    approved: bool
    approved_plan: PreprocessingPlan
    warnings: list[str]
    rejected_reasons: list[str]
    summary: str


class ExplanationAgentOutput(BaseModel):
    explanation_text: str
    summary: str