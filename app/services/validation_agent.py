from app.schemas.agent_schema import (
    AnalysisAgentOutput,
    PlanningAgentOutput,
    ValidationAgentOutput,
)
from app.schemas.plan_schema import PlanStep, PreprocessingPlan
from app.schemas.profile_schema import DatasetProfile


SUPPORTED_ACTIONS = {
    "remove_duplicates",
    "fill_missing_numeric",
    "fill_missing_categorical",
    "standard_scale",
    "minmax_scale",
    "one_hot_encode",
    "label_encode",
}


def run_validation_agent(
    profile: DatasetProfile,
    analysis_output: AnalysisAgentOutput,
    planning_output: PlanningAgentOutput,
) -> ValidationAgentOutput:
    warnings: list[str] = []
    rejected_reasons: list[str] = []
    approved_steps: list[PlanStep] = []

    valid_column_names = {column.name for column in profile.column_profiles}
    column_type_lookup = {column.name: column.detected_type for column in profile.column_profiles}
    seen_steps: set[tuple[str, str | None, str | None]] = set()

    for step in planning_output.plan.steps:
        step_key = (step.action, step.column, step.method)

        if step.action not in SUPPORTED_ACTIONS:
            rejected_reasons.append(
                f"Unsupported action '{step.action}' was proposed."
            )
            continue

        if step.action != "remove_duplicates":
            if not step.column:
                rejected_reasons.append(
                    f"Action '{step.action}' requires a target column."
                )
                continue

            if step.column not in valid_column_names:
                rejected_reasons.append(
                    f"Column '{step.column}' does not exist in the dataset."
                )
                continue

        if step.action == "fill_missing_numeric":
            if step.method not in {"mean", "median"}:
                rejected_reasons.append(
                    f"Numeric fill for column '{step.column}' must use 'mean' or 'median'."
                )
                continue
            if column_type_lookup.get(step.column) != "numeric":
                rejected_reasons.append(
                    f"Action 'fill_missing_numeric' is invalid for non-numeric column '{step.column}'."
                )
                continue

        if step.action == "fill_missing_categorical":
            if step.method not in {"mode", "unknown"}:
                rejected_reasons.append(
                    f"Categorical fill for column '{step.column}' must use 'mode' or 'unknown'."
                )
                continue
            if column_type_lookup.get(step.column) != "categorical":
                rejected_reasons.append(
                    f"Action 'fill_missing_categorical' is invalid for non-categorical column '{step.column}'."
                )
                continue

        if step.action in {"standard_scale", "minmax_scale"}:
            if column_type_lookup.get(step.column) != "numeric":
                rejected_reasons.append(
                    f"Scaling action '{step.action}' is invalid for non-numeric column '{step.column}'."
                )
                continue

        if step.action in {"one_hot_encode", "label_encode"}:
            if column_type_lookup.get(step.column) != "categorical":
                rejected_reasons.append(
                    f"Encoding action '{step.action}' is invalid for non-categorical column '{step.column}'."
                )
                continue

        if step_key in seen_steps:
            warnings.append(
                f"Duplicate step detected and ignored: action='{step.action}', column='{step.column}'."
            )
            continue

        seen_steps.add(step_key)
        approved_steps.append(step)

    approved = len(rejected_reasons) == 0
    approved_plan = PreprocessingPlan(steps=approved_steps)

    if approved:
        summary = "The validation agent approved the proposed preprocessing plan."
    else:
        summary = (
            "The validation agent rejected one or more parts of the proposed preprocessing plan."
        )

    return ValidationAgentOutput(
        approved=approved,
        approved_plan=approved_plan,
        warnings=warnings,
        rejected_reasons=rejected_reasons,
        summary=summary,
    )