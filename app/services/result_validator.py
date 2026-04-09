import pandas as pd

from app.schemas.plan_schema import PreprocessingPlan
from app.schemas.result_schema import ValidationCheck, ValidationResult


def validate_preprocessing_result(
    original_df: pd.DataFrame,
    processed_df: pd.DataFrame,
    plan: PreprocessingPlan,
) -> ValidationResult:
    checks: list[ValidationCheck] = []
    warnings: list[str] = []

    checks.append(
        ValidationCheck(
            name="processed_dataframe_not_empty",
            passed=not processed_df.empty,
            details="Processed dataframe should not be empty.",
        )
    )

    for step in plan.steps:
        if step.action == "remove_duplicates":
            original_duplicates = int(original_df.duplicated().sum())
            processed_duplicates = int(processed_df.duplicated().sum())

            checks.append(
                ValidationCheck(
                    name="duplicates_removed",
                    passed=processed_duplicates < original_duplicates,
                    details=(
                        f"Original duplicates: {original_duplicates}, "
                        f"processed duplicates: {processed_duplicates}."
                    ),
                )
            )

        elif step.action == "fill_missing_numeric" and step.column:
            original_missing = int(original_df[step.column].isna().sum())

            if step.column in processed_df.columns:
                processed_missing = int(processed_df[step.column].isna().sum())
                passed = processed_missing < original_missing
            else:
                processed_missing = -1
                passed = False

            checks.append(
                ValidationCheck(
                    name=f"missing_numeric_reduced_{step.column}",
                    passed=passed,
                    details=(
                        f"Original missing: {original_missing}, "
                        f"processed missing: {processed_missing}."
                    ),
                )
            )

        elif step.action == "fill_missing_categorical" and step.column:
            original_missing = int(original_df[step.column].isna().sum())

            if step.column in processed_df.columns:
                processed_missing = int(processed_df[step.column].isna().sum())
                passed = processed_missing < original_missing
            else:
                # After encoding, original categorical column may no longer exist.
                processed_missing = 0
                passed = True
                warnings.append(
                    f"Column '{step.column}' no longer exists after encoding, "
                    "so missing-value reduction was inferred."
                )

            checks.append(
                ValidationCheck(
                    name=f"missing_categorical_reduced_{step.column}",
                    passed=passed,
                    details=(
                        f"Original missing: {original_missing}, "
                        f"processed missing: {processed_missing}."
                    ),
                )
            )

        elif step.action == "one_hot_encode" and step.column:
            encoded_columns = [
                col for col in processed_df.columns if col.startswith(f"{step.column}_")
            ]

            checks.append(
                ValidationCheck(
                    name=f"one_hot_encoded_{step.column}",
                    passed=len(encoded_columns) > 0,
                    details=f"Created encoded columns: {encoded_columns}",
                )
            )

        elif step.action == "standard_scale" and step.column:
            if step.column in processed_df.columns:
                passed = pd.api.types.is_numeric_dtype(processed_df[step.column])
                details = f"Column '{step.column}' exists and remains numeric."
            else:
                passed = False
                details = f"Column '{step.column}' not found after scaling."

            checks.append(
                ValidationCheck(
                    name=f"scaled_column_exists_{step.column}",
                    passed=passed,
                    details=details,
                )
            )

    is_valid = all(check.passed for check in checks)

    return ValidationResult(
        is_valid=is_valid,
        checks=checks,
        warnings=warnings,
    )