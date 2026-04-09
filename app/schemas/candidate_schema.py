from pydantic import BaseModel


class CandidateOption(BaseModel):
    action: str
    column: str | None = None
    method: str | None = None
    description: str


class CandidateOptionsResponse(BaseModel):
    global_options: list[CandidateOption]
    column_options: dict[str, list[CandidateOption]]
    summary: str