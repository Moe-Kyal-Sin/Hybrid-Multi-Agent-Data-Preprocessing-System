from app.schemas.agent_schema import (
    AnalysisAgentOutput,
    DetectedIssue,
    ExplanationAgentOutput,
    PlanningAgentOutput,
    PlanningReason,
    ValidationAgentOutput,
)
from app.schemas.plan_schema import PlanStep, PreprocessingPlan


def build_example_analysis_output() -> AnalysisAgentOutput:
    return AnalysisAgentOutput(
        numeric_columns=["age", "salary"],
        categorical_columns=["name", "city"],
        columns_with_missing_values=["age", "city"],
        duplicate_rows=1,
        detected_issues=[
            DetectedIssue(
                issue_type="missing_values",
                column="age",
                severity="medium",
                description="Column 'age' contains missing values.",
            ),
            DetectedIssue(
                issue_type="duplicates",
                column=None,
                severity="medium",
                description="Dataset contains duplicate rows.",
            ),
        ],
        summary="The dataset contains numeric and categorical columns, with missing values and duplicates detected.",
    )


def build_example_planning_output() -> PlanningAgentOutput:
    return PlanningAgentOutput(
        plan=PreprocessingPlan(
            steps=[
                PlanStep(action="remove_duplicates"),
                PlanStep(action="fill_missing_numeric", column="age", method="median"),
                PlanStep(action="standard_scale", column="salary"),
            ]
        ),
        reasoning=[
            PlanningReason(
                action="remove_duplicates",
                column=None,
                reason="Duplicate rows were detected in the dataset.",
            ),
            PlanningReason(
                action="fill_missing_numeric",
                column="age",
                reason="The numeric column 'age' contains missing values.",
            ),
        ],
        warnings=[],
        summary="A preprocessing plan was created based on detected data quality issues.",
    )


def build_example_validation_output() -> ValidationAgentOutput:
    approved_plan = PreprocessingPlan(
        steps=[
            PlanStep(action="remove_duplicates"),
            PlanStep(action="fill_missing_numeric", column="age", method="median"),
        ]
    )

    return ValidationAgentOutput(
        approved=True,
        approved_plan=approved_plan,
        warnings=[],
        rejected_reasons=[],
        summary="The proposed preprocessing plan is valid and safe to execute.",
    )


def build_example_explanation_output() -> ExplanationAgentOutput:
    return ExplanationAgentOutput(
        explanation_text="The dataset was analysed, duplicate rows were removed, and missing values were handled before transformation.",
        summary="The explanation agent produced a readable summary of the preprocessing workflow.",
    )