import pandas as pd

from app.services.analysis_agent import run_analysis_agent
from app.services.dataset_profiler import profile_dataset

data = {
    "name": ["Alice", "Bob", "Bob", "Charlie", "David"],
    "age": [22, 25, 25, None, 30],
    "city": ["London", "Coventry", "Coventry", "Birmingham", None],
    "salary": [30000, 35000, 35000, 40000, 45000],
}

df = pd.DataFrame(data)

profile = profile_dataset(df)
analysis_output = run_analysis_agent(profile)

print(analysis_output.model_dump())