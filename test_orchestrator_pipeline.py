import pandas as pd

from app.services.orchestrator_service import run_preprocessing_pipeline

data = {
    "name": ["Alice", "Bob", "Bob", "Charlie", "David"],
    "age": [22, 25, 25, None, 30],
    "city": ["London", "Coventry", "Coventry", "Birmingham", None],
    "salary": [30000, 35000, 35000, 40000, 45000],
}

df = pd.DataFrame(data)

result = run_preprocessing_pipeline(df)

print(result.model_dump())