from pydantic import BaseModel


class ValidationCheck(BaseModel):
    name: str
    passed: bool
    details: str


class ValidationResult(BaseModel):
    is_valid: bool
    checks: list[ValidationCheck]
    warnings: list[str]