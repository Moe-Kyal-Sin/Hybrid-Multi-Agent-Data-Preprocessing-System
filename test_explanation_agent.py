import pandas as pd

from app.services.analysis_agent import run_analysis_agent
from app.services.dataset_profiler import profile_dataset
from app.services.explanation_agent import run_explanation_agent
from app.services.planning_agent import run_planning_agent
from app.services.preprocessing_executor import execute_preprocessing_plan
from app.services.result_validator import validate_preprocessing_result
from app.services.validation_agent import run_validation_agent

data = {
    "name": ["Alice", "Bob", "Bob", "Charlie", "David"],
    "age": [22, 25, 25, None, 30],
    "city": ["London", "Coventry", "Coventry", "Birmingham", None],
    "salary": [30000, 35000, 35000, 40000, 45000],
}

df = pd.DataFrame(data)

profile = profile_dataset(df)
analysis = run_analysis_agent(profile)
planning = run_planning_agent(profile, analysis)
plan_validation = run_validation_agent(profile, analysis, planning)
processed_df, executed_steps = execute_preprocessing_plan(df, plan_validation.approved_plan)
validation = validate_preprocessing_result(df, processed_df, plan_validation.approved_plan)

explanation = run_explanation_agent(
    profile=profile,
    analysis=analysis,
    planning=planning,
    plan_validation=plan_validation,
    executed_steps=executed_steps,
    validation=validation,
)

print(explanation.model_dump())