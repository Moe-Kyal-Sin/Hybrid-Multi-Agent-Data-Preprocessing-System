import pandas as pd

from app.schemas.plan_schema import PreprocessingPlan


def remove_duplicates(df: pd.DataFrame) -> pd.DataFrame:
    return df.drop_duplicates().copy()


def fill_missing_numeric(df: pd.DataFrame, column: str, method: str) -> pd.DataFrame:
    updated_df = df.copy()

    if method == "median":
        fill_value = updated_df[column].median()
    elif method == "mean":
        fill_value = updated_df[column].mean()
    else:
        return updated_df

    updated_df[column] = updated_df[column].fillna(fill_value)
    return updated_df


def fill_missing_categorical(df: pd.DataFrame, column: str, method: str) -> pd.DataFrame:
    updated_df = df.copy()

    if method == "mode":
        mode_series = updated_df[column].mode(dropna=True)
        fill_value = mode_series.iloc[0] if not mode_series.empty else "Unknown"
    elif method == "unknown":
        fill_value = "Unknown"
    else:
        return updated_df

    updated_df[column] = updated_df[column].fillna(fill_value)
    return updated_df


def standard_scale(df: pd.DataFrame, column: str) -> pd.DataFrame:
    updated_df = df.copy()
    series = updated_df[column]

    mean = series.mean()
    std = series.std()

    if pd.isna(std) or std == 0:
        updated_df[column] = 0.0
    else:
        updated_df[column] = (series - mean) / std

    return updated_df


def minmax_scale(df: pd.DataFrame, column: str) -> pd.DataFrame:
    updated_df = df.copy()
    series = updated_df[column]

    min_val = series.min()
    max_val = series.max()

    if pd.isna(min_val) or pd.isna(max_val) or max_val == min_val:
        updated_df[column] = 0.0
    else:
        updated_df[column] = (series - min_val) / (max_val - min_val)

    return updated_df


def one_hot_encode(df: pd.DataFrame, column: str) -> pd.DataFrame:
    return pd.get_dummies(df, columns=[column], prefix=column, dtype=int)


def label_encode(df: pd.DataFrame, column: str) -> pd.DataFrame:
    updated_df = df.copy()
    categories = updated_df[column].astype("category")
    updated_df[column] = categories.cat.codes
    return updated_df


def execute_preprocessing_plan(
    df: pd.DataFrame,
    plan: PreprocessingPlan,
) -> tuple[pd.DataFrame, list[str]]:
    working_df = df.copy()
    executed_steps: list[str] = []

    for step in plan.steps:
        if step.action == "remove_duplicates":
            working_df = remove_duplicates(working_df)
            executed_steps.append("Removed duplicate rows.")

        elif step.action == "fill_missing_numeric" and step.column and step.method:
            working_df = fill_missing_numeric(working_df, step.column, step.method)
            executed_steps.append(
                f"Filled missing numeric values in '{step.column}' using {step.method}."
            )

        elif step.action == "fill_missing_categorical" and step.column and step.method:
            working_df = fill_missing_categorical(working_df, step.column, step.method)
            executed_steps.append(
                f"Filled missing categorical values in '{step.column}' using {step.method}."
            )

        elif step.action == "standard_scale" and step.column:
            if step.column in working_df.columns:
                working_df = standard_scale(working_df, step.column)
                executed_steps.append(
                    f"Applied standard scaling to '{step.column}'."
                )

        elif step.action == "minmax_scale" and step.column:
            if step.column in working_df.columns:
                working_df = minmax_scale(working_df, step.column)
                executed_steps.append(
                    f"Applied min-max scaling to '{step.column}'."
                )

        elif step.action == "one_hot_encode" and step.column:
            if step.column in working_df.columns:
                working_df = one_hot_encode(working_df, step.column)
                executed_steps.append(
                    f"Applied one-hot encoding to '{step.column}'."
                )

        elif step.action == "label_encode" and step.column:
            if step.column in working_df.columns:
                working_df = label_encode(working_df, step.column)
                executed_steps.append(
                    f"Applied label encoding to '{step.column}'."
                )

    return working_df, executed_steps