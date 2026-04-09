from app.schemas.agent_schema import AnalysisAgentOutput, DetectedIssue
from app.schemas.profile_schema import DatasetProfile


def run_analysis_agent(profile: DatasetProfile) -> AnalysisAgentOutput:
    numeric_columns: list[str] = []
    categorical_columns: list[str] = []
    columns_with_missing_values: list[str] = []
    detected_issues: list[DetectedIssue] = []

    for column in profile.column_profiles:
        if column.detected_type == "numeric":
            numeric_columns.append(column.name)
        elif column.detected_type == "categorical":
            categorical_columns.append(column.name)

        if column.missing_count > 0:
            columns_with_missing_values.append(column.name)
            detected_issues.append(
                DetectedIssue(
                    issue_type="missing_values",
                    column=column.name,
                    severity="medium",
                    description=(
                        f"Column '{column.name}' contains "
                        f"{column.missing_count} missing value(s)."
                    ),
                )
            )

    if profile.duplicate_rows > 0:
        detected_issues.append(
            DetectedIssue(
                issue_type="duplicates",
                column=None,
                severity="medium",
                description=(
                    f"Dataset contains {profile.duplicate_rows} duplicate row(s)."
                ),
            )
        )

    if not detected_issues:
        summary = (
            "The dataset was analysed and no major preprocessing issues were detected."
        )
    else:
        summary = (
            "The dataset was analysed and preprocessing issues were detected, "
            "including missing values and/or duplicate rows."
        )

    return AnalysisAgentOutput(
        numeric_columns=numeric_columns,
        categorical_columns=categorical_columns,
        columns_with_missing_values=columns_with_missing_values,
        duplicate_rows=profile.duplicate_rows,
        detected_issues=detected_issues,
        summary=summary,
    )