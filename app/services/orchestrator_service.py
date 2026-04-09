from pydantic import BaseModel

from app.schemas.agent_schema import (
    AnalysisAgentOutput,
    ExplanationAgentOutput,
    PlanningAgentOutput,
    ValidationAgentOutput,
)
from app.schemas.profile_schema import DatasetProfile
from app.schemas.result_schema import ValidationResult
from app.services.analysis_agent import run_analysis_agent
from app.services.dataset_profiler import profile_dataset
from app.services.explanation_agent import run_explanation_agent
from app.services.file_service import get_dataframe_preview
from app.services.planning_agent import run_planning_agent
from app.services.preprocessing_executor import execute_preprocessing_plan
from app.services.result_validator import validate_preprocessing_result
from app.services.validation_agent import run_validation_agent
from app.utils.constants import MAX_PREVIEW_ROWS


class PipelineResult(BaseModel):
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


def run_preprocessing_pipeline(df) -> PipelineResult:
    profile = profile_dataset(df)
    analysis = run_analysis_agent(profile)
    planning = run_planning_agent(profile, analysis)
    plan_validation = run_validation_agent(profile, analysis, planning)

    processed_df, executed_steps = execute_preprocessing_plan(
        df,
        plan_validation.approved_plan,
    )

    validation = validate_preprocessing_result(
        df,
        processed_df,
        plan_validation.approved_plan,
    )

    explanation = run_explanation_agent(
        profile=profile,
        analysis=analysis,
        planning=planning,
        plan_validation=plan_validation,
        executed_steps=executed_steps,
        validation=validation,
    )

    return PipelineResult(
        profile=profile,
        analysis=analysis,
        planning=planning,
        plan_validation=plan_validation,
        explanation=explanation,
        original_preview=get_dataframe_preview(df, MAX_PREVIEW_ROWS),
        processed_preview=get_dataframe_preview(processed_df, MAX_PREVIEW_ROWS),
        executed_steps=executed_steps,
        processed_rows=int(processed_df.shape[0]),
        processed_columns=int(processed_df.shape[1]),
        validation=validation,
        report=explanation.explanation_text,
    )