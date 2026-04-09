from app.schemas.plan_schema import PreprocessingPlan
from app.schemas.profile_schema import DatasetProfile
from app.schemas.result_schema import ValidationResult


def generate_explanation_report(
    profile: DatasetProfile,
    plan: PreprocessingPlan,
    executed_steps: list[str],
    validation: ValidationResult,
) -> str:
    lines: list[str] = []

    lines.append("Dataset overview:")
    lines.append(
        f"- The uploaded dataset contains {profile.rows} rows and {profile.columns} columns."
    )
    lines.append(f"- Duplicate rows detected: {profile.duplicate_rows}.")

    lines.append("")
    lines.append("Detected column issues and structure:")

    for column in profile.column_profiles:
        line = (
            f"- Column '{column.name}' was identified as {column.detected_type} "
            f"with {column.missing_count} missing value(s) "
            f"and {column.unique_count} unique non-null value(s)."
        )
        lines.append(line)

    lines.append("")
    lines.append("Planned preprocessing steps:")

    if plan.steps:
        for step in plan.steps:
            if step.column and step.method:
                lines.append(
                    f"- Action '{step.action}' was planned for column '{step.column}' using method '{step.method}'."
                )
            elif step.column:
                lines.append(
                    f"- Action '{step.action}' was planned for column '{step.column}'."
                )
            else:
                lines.append(f"- Action '{step.action}' was planned.")
    else:
        lines.append("- No preprocessing steps were required.")

    lines.append("")
    lines.append("Executed preprocessing steps:")

    if executed_steps:
        for step in executed_steps:
            lines.append(f"- {step}")
    else:
        lines.append("- No preprocessing actions were executed.")

    lines.append("")
    lines.append("Validation summary:")
    lines.append(f"- Overall validation status: {validation.is_valid}.")

    for check in validation.checks:
        lines.append(
            f"- Check '{check.name}' passed={check.passed}. {check.details}"
        )

    if validation.warnings:
        lines.append("")
        lines.append("Warnings:")
        for warning in validation.warnings:
            lines.append(f"- {warning}")

    return "\n".join(lines)