import pandas as pd

from app.services.analysis_agent import run_analysis_agent
from app.services.dataset_profiler import profile_dataset
from app.services.planning_agent import run_planning_agent
from app.services.validation_agent import run_validation_agent

data = {
    "name": ["Alice", "Bob", "Bob", "Charlie", "David"],
    "age": [22, 25, 25, None, 30],
    "city": ["London", "Coventry", "Coventry", "Birmingham", None],
    "salary": [30000, 35000, 35000, 40000, 45000],
}

df = pd.DataFrame(data)

profile = profile_dataset(df)
analysis_output = run_analysis_agent(profile)
planning_output = run_planning_agent(profile, analysis_output)
validation_output = run_validation_agent(profile, analysis_output, planning_output)

print(validation_output.model_dump())