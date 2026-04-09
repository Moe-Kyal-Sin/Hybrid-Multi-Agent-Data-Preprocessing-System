from pydantic import BaseModel
from typing import Optional


class NumericStats(BaseModel):
    mean: Optional[float] = None
    median: Optional[float] = None
    minimum: Optional[float] = None
    maximum: Optional[float] = None


class ColumnProfile(BaseModel):
    name: str
    detected_type: str
    missing_count: int
    missing_percent: float
    unique_count: int
    numeric_stats: Optional[NumericStats] = None


class DatasetProfile(BaseModel):
    rows: int
    columns: int
    duplicate_rows: int
    column_profiles: list[ColumnProfile]