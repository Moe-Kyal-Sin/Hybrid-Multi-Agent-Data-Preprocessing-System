from fastapi import APIRouter, File, UploadFile

from app.schemas.pipeline_schema import PipelineResponse
from app.services.file_service import (
    read_csv_file,
    save_uploaded_file,
    validate_csv_file,
)
from app.services.orchestrator_service import run_preprocessing_pipeline

router = APIRouter(prefix="/preprocess", tags=["Preprocessing"])


@router.post("/upload", response_model=PipelineResponse)
async def upload_csv(file: UploadFile = File(...)):
    validate_csv_file(file)
    file_path = save_uploaded_file(file)
    df = read_csv_file(file_path)

    pipeline_result = run_preprocessing_pipeline(df)

    return PipelineResponse(
        filename=file.filename,
        profile=pipeline_result.profile,
        analysis=pipeline_result.analysis,
        planning=pipeline_result.planning,
        plan_validation=pipeline_result.plan_validation,
        explanation=pipeline_result.explanation,
        original_preview=pipeline_result.original_preview,
        processed_preview=pipeline_result.processed_preview,
        executed_steps=pipeline_result.executed_steps,
        processed_rows=pipeline_result.processed_rows,
        processed_columns=pipeline_result.processed_columns,
        validation=pipeline_result.validation,
        report=pipeline_result.report,
        message="CSV uploaded and processed through LLM-ready multi-agent pipeline.",
    )