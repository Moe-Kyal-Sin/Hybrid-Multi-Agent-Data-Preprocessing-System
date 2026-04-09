from pathlib import Path
import shutil

import pandas as pd
from fastapi import HTTPException, UploadFile

from app.config import ALLOWED_EXTENSIONS, UPLOAD_DIR


def validate_csv_file(file: UploadFile) -> None:
    if not file.filename:
        raise HTTPException(status_code=400, detail="No file name provided.")

    extension = Path(file.filename).suffix.lower()
    if extension not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail="Only CSV files are allowed."
        )


def save_uploaded_file(file: UploadFile) -> Path:
    file_path = UPLOAD_DIR / file.filename

    try:
        with file_path.open("wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
    except Exception as exc:
        raise HTTPException(
            status_code=500,
            detail=f"Could not save file: {str(exc)}"
        ) from exc

    return file_path


def read_csv_file(file_path: Path) -> pd.DataFrame:
    try:
        df = pd.read_csv(file_path)
    except Exception as exc:
        raise HTTPException(
            status_code=400,
            detail=f"Could not read CSV file: {str(exc)}"
        ) from exc

    if df.empty:
        raise HTTPException(
            status_code=400,
            detail="The uploaded CSV file is empty."
        )

    return df


def get_dataframe_preview(df: pd.DataFrame, limit: int = 5) -> list[dict]:
    preview_df = df.head(limit).fillna("")
    return preview_df.to_dict(orient="records")