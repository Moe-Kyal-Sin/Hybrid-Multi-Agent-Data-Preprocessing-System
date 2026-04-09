from app.services.agent_contract_examples import (
    build_example_analysis_output,
    build_example_explanation_output,
    build_example_planning_output,
    build_example_validation_output,
)

print(build_example_analysis_output().model_dump())
print(build_example_planning_output().model_dump())
print(build_example_validation_output().model_dump())
print(build_example_explanation_output().model_dump())