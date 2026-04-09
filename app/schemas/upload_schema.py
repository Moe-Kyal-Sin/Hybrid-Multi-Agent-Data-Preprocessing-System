from pydantic import BaseModel

from app.schemas.plan_schema import PreprocessingPlan
from app.schemas.profile_schema import DatasetProfile
from app.schemas.result_schema import ValidationResult


class UploadResponse(BaseModel):
    filename: str
    profile: DatasetProfile
    plan: PreprocessingPlan
    original_preview: list[dict]
    processed_preview: list[dict]
    executed_steps: list[str]
    processed_rows: int
    processed_columns: int
    validation: ValidationResult
    report: str
    message: str