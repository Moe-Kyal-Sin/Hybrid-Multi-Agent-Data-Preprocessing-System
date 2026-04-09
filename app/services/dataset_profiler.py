import pandas as pd

from app.schemas.profile_schema import ColumnProfile, DatasetProfile, NumericStats


def detect_column_type(series: pd.Series) -> str:
    if pd.api.types.is_numeric_dtype(series):
        return "numeric"
    return "categorical"


def build_numeric_stats(series: pd.Series) -> NumericStats:
    clean_series = series.dropna()

    if clean_series.empty:
        return NumericStats()

    return NumericStats(
        mean=float(clean_series.mean()),
        median=float(clean_series.median()),
        minimum=float(clean_series.min()),
        maximum=float(clean_series.max()),
    )


def profile_dataset(df: pd.DataFrame) -> DatasetProfile:
    column_profiles: list[ColumnProfile] = []

    for column_name in df.columns:
        series = df[column_name]
        detected_type = detect_column_type(series)

        numeric_stats = None
        if detected_type == "numeric":
            numeric_stats = build_numeric_stats(series)

        column_profiles.append(
            ColumnProfile(
                name=str(column_name),
                detected_type=detected_type,
                missing_count=int(series.isna().sum()),
                missing_percent=round(float(series.isna().mean() * 100), 2),
                unique_count=int(series.nunique(dropna=True)),
                numeric_stats=numeric_stats,
            )
        )

    return DatasetProfile(
        rows=int(df.shape[0]),
        columns=int(df.shape[1]),
        duplicate_rows=int(df.duplicated().sum()),
        column_profiles=column_profiles,
    )