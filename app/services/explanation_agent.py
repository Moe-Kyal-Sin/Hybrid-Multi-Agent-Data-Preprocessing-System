from app.schemas.agent_schema import (
    AnalysisAgentOutput,
    ExplanationAgentOutput,
    PlanningAgentOutput,
    ValidationAgentOutput,
)
from app.schemas.profile_schema import DatasetProfile
from app.schemas.result_schema import ValidationResult
from app.services.explanation_service import generate_explanation_report
from app.services.llm_service import LLMServiceError, generate_llm_text


def build_explanation_prompt(
    profile: DatasetProfile,
    analysis: AnalysisAgentOutput,
    planning: PlanningAgentOutput,
    plan_validation: ValidationAgentOutput,
    executed_steps: list[str],
    validation: ValidationResult,
) -> str:
    return f"""
Dataset profile:
- rows: {profile.rows}
- columns: {profile.columns}
- duplicate_rows: {profile.duplicate_rows}

Analysis summary:
{analysis.summary}

Detected issues:
{[issue.model_dump() for issue in analysis.detected_issues]}

Planning summary:
{planning.summary}

Planned preprocessing steps:
{[step.model_dump() for step in planning.plan.steps]}

Planning reasoning:
{[reason.model_dump() for reason in planning.reasoning]}

Plan validation summary:
{plan_validation.summary}

Approved: {plan_validation.approved}
Approved plan:
{[step.model_dump() for step in plan_validation.approved_plan.steps]}

Executed steps:
{executed_steps}

Post-execution validation:
Overall valid = {validation.is_valid}
Checks = {[check.model_dump() for check in validation.checks]}
Warnings = {validation.warnings}

Write a concise but clear explanation report for a user of a data preprocessing web system.
Use plain academic/professional English.
Do not invent actions that did not happen.
Explain what issues were found, what plan was approved, what was executed, and whether validation passed.
""".strip()


def run_explanation_agent(
    profile: DatasetProfile,
    analysis: AnalysisAgentOutput,
    planning: PlanningAgentOutput,
    plan_validation: ValidationAgentOutput,
    executed_steps: list[str],
    validation: ValidationResult,
) -> ExplanationAgentOutput:
    system_prompt = (
        "You are an explanation agent in a multi-agent data preprocessing system. "
        "You produce clear, factual, user-facing preprocessing reports."
    )

    user_prompt = build_explanation_prompt(
        profile=profile,
        analysis=analysis,
        planning=planning,
        plan_validation=plan_validation,
        executed_steps=executed_steps,
        validation=validation,
    )

    try:
        explanation_text = generate_llm_text(
            system_prompt=system_prompt,
            user_prompt=user_prompt,
            temperature=0.2,
        )

        summary = "The explanation agent generated a report using the LLM service."

        return ExplanationAgentOutput(
            explanation_text=explanation_text,
            summary=summary,
        )

    except LLMServiceError as exc:
        print(f"Explanation agent fallback reason: {exc}")
        fallback_text = generate_explanation_report(
            profile=profile,
            plan=plan_validation.approved_plan,
            executed_steps=executed_steps,
            validation=validation,
        )

        return ExplanationAgentOutput(
            explanation_text=fallback_text,
            summary="The explanation agent used deterministic fallback reporting because the LLM service was unavailable.",
        )