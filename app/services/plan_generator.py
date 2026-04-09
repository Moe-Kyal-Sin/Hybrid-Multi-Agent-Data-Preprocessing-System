from app.schemas.plan_schema import PlanStep, PreprocessingPlan
from app.schemas.profile_schema import DatasetProfile


def generate_preprocessing_plan(profile: DatasetProfile) -> PreprocessingPlan:
    steps: list[PlanStep] = []

    if profile.duplicate_rows > 0:
        steps.append(
            PlanStep(
                action="remove_duplicates"
            )
        )

    for column in profile.column_profiles:
        if column.detected_type == "numeric":
            if column.missing_count > 0:
                steps.append(
                    PlanStep(
                        action="fill_missing_numeric",
                        column=column.name,
                        method="median",
                    )
                )

            steps.append(
                PlanStep(
                    action="standard_scale",
                    column=column.name,
                )
            )

        elif column.detected_type == "categorical":
            if column.missing_count > 0:
                steps.append(
                    PlanStep(
                        action="fill_missing_categorical",
                        column=column.name,
                        method="mode",
                    )
                )

            steps.append(
                PlanStep(
                    action="one_hot_encode",
                    column=column.name,
                )
            )

    return PreprocessingPlan(steps=steps)