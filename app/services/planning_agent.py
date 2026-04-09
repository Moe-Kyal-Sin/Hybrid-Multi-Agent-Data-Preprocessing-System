from app.schemas.agent_schema import (
    AnalysisAgentOutput,
    PlanningAgentOutput,
    PlanningReason,
)
from app.schemas.candidate_schema import CandidateOptionsResponse
from app.schemas.plan_schema import PlanStep, PreprocessingPlan
from app.schemas.profile_schema import DatasetProfile
from app.services.candidate_option_service import build_candidate_options
from app.services.llm_service import LLMServiceError, generate_llm_json, generate_llm_text


def build_deterministic_planning_output(
    profile: DatasetProfile,
    analysis_output: AnalysisAgentOutput,
) -> PlanningAgentOutput:
    steps: list[PlanStep] = []
    reasoning: list[PlanningReason] = []
    warnings: list[str] = []

    if analysis_output.duplicate_rows > 0:
        steps.append(PlanStep(action="remove_duplicates"))
        reasoning.append(
            PlanningReason(
                action="remove_duplicates",
                column=None,
                reason="Duplicate rows were detected during dataset analysis.",
            )
        )

    for column in profile.column_profiles:
        if column.detected_type == "numeric":
            if column.missing_count > 0:
                steps.append(
                    PlanStep(
                        action="fill_missing_numeric",
                        column=column.name,
                        method="median",
                    )
                )
                reasoning.append(
                    PlanningReason(
                        action="fill_missing_numeric",
                        column=column.name,
                        reason=(
                            f"Numeric column '{column.name}' contains missing values, "
                            "so median imputation was selected."
                        ),
                    )
                )

            steps.append(
                PlanStep(
                    action="standard_scale",
                    column=column.name,
                )
            )
            reasoning.append(
                PlanningReason(
                    action="standard_scale",
                    column=column.name,
                    reason=(
                        f"Numeric column '{column.name}' was selected for scaling "
                        "to standardise its values."
                    ),
                )
            )

        elif column.detected_type == "categorical":
            if column.missing_count > 0:
                steps.append(
                    PlanStep(
                        action="fill_missing_categorical",
                        column=column.name,
                        method="mode",
                    )
                )
                reasoning.append(
                    PlanningReason(
                        action="fill_missing_categorical",
                        column=column.name,
                        reason=(
                            f"Categorical column '{column.name}' contains missing values, "
                            "so mode imputation was selected."
                        ),
                    )
                )

            if column.unique_count <= 20:
                steps.append(
                    PlanStep(
                        action="one_hot_encode",
                        column=column.name,
                    )
                )
                reasoning.append(
                    PlanningReason(
                        action="one_hot_encode",
                        column=column.name,
                        reason=(
                            f"Categorical column '{column.name}' was selected for one-hot encoding "
                            "because it has manageable cardinality."
                        ),
                    )
                )
            else:
                steps.append(
                    PlanStep(
                        action="label_encode",
                        column=column.name,
                    )
                )
                reasoning.append(
                    PlanningReason(
                        action="label_encode",
                        column=column.name,
                        reason=(
                            f"Categorical column '{column.name}' was selected for label encoding "
                            "because it has high cardinality."
                        ),
                    )
                )
                warnings.append(
                    f"Column '{column.name}' has high cardinality, so label encoding was preferred over one-hot encoding."
                )

    return PlanningAgentOutput(
        plan=PreprocessingPlan(steps=steps),
        reasoning=reasoning,
        warnings=warnings,
        summary="The planning agent used deterministic fallback planning.",
    )


def build_planning_prompt(
    profile: DatasetProfile,
    analysis_output: AnalysisAgentOutput,
    candidates: CandidateOptionsResponse,
) -> str:
    return f"""
You are a planning agent in a multi-agent data preprocessing system.

Your task is to choose a valid preprocessing plan only from the allowed candidate options below.

Rules:
- Only choose actions from the provided candidate options.
- Do not invent any unsupported actions.
- Use JSON only.
- Return this exact format:
{{
  "steps": [
    {{"action": "remove_duplicates", "column": null, "method": null}},
    {{"action": "fill_missing_numeric", "column": "age", "method": "median"}}
  ],
  "summary": "Short explanation of why these choices were made."
}}

Dataset profile:
- rows: {profile.rows}
- columns: {profile.columns}
- duplicate_rows: {profile.duplicate_rows}

Analysis summary:
{analysis_output.summary}

Detected issues:
{[issue.model_dump() for issue in analysis_output.detected_issues]}

Global candidate options:
{[option.model_dump() for option in candidates.global_options]}

Column candidate options:
{{
{", ".join([f"'{col}': {[opt.model_dump() for opt in opts]}" for col, opts in candidates.column_options.items()])}
}}
""".strip()


def parse_llm_plan_output(
    llm_output: dict,
    candidates: CandidateOptionsResponse,
) -> PlanningAgentOutput:
    allowed_steps = set()

    for option in candidates.global_options:
        allowed_steps.add((option.action, option.column, option.method))

    for options in candidates.column_options.values():
        for option in options:
            allowed_steps.add((option.action, option.column, option.method))

    raw_steps = llm_output.get("steps", [])
    llm_summary = llm_output.get("summary", "The planning agent generated a plan using the LLM.")

    steps: list[PlanStep] = []
    reasoning: list[PlanningReason] = []
    warnings: list[str] = []

    for raw_step in raw_steps:
        action = raw_step.get("action")
        column = raw_step.get("column")
        method = raw_step.get("method")

        if (action, column, method) not in allowed_steps:
            warnings.append(
                f"LLM proposed unsupported or invalid step and it was ignored: action={action}, column={column}, method={method}"
            )
            continue

        steps.append(
            PlanStep(
                action=action,
                column=column,
                method=method,
            )
        )

        if column and method:
            reason_text = f"LLM selected action '{action}' for column '{column}' using method '{method}'."
        elif column:
            reason_text = f"LLM selected action '{action}' for column '{column}'."
        else:
            reason_text = f"LLM selected action '{action}'."

        reasoning.append(
            PlanningReason(
                action=action,
                column=column,
                reason=reason_text,
            )
        )

    return PlanningAgentOutput(
        plan=PreprocessingPlan(steps=steps),
        reasoning=reasoning,
        warnings=warnings,
        summary=llm_summary,
    )


def run_planning_agent(
    profile: DatasetProfile,
    analysis_output: AnalysisAgentOutput,
) -> PlanningAgentOutput:
    candidates = build_candidate_options(profile, analysis_output)
    deterministic_output = build_deterministic_planning_output(profile, analysis_output)

    system_prompt = (
        "You are a conservative planning agent. "
        "Choose preprocessing steps only from the allowed candidate options."
    )

    user_prompt = build_planning_prompt(profile, analysis_output, candidates)

    try:
        llm_output = generate_llm_json(
            system_prompt=system_prompt,
            user_prompt=user_prompt,
            temperature=0.1,
        )

        parsed_output = parse_llm_plan_output(llm_output, candidates)

        if not parsed_output.plan.steps:
            raise LLMServiceError("LLM returned no valid planning steps.")

        return parsed_output

    except LLMServiceError:
        try:
            llm_summary = generate_llm_text(
                system_prompt=system_prompt,
                user_prompt=(
                    "Briefly explain the deterministic preprocessing plan in professional language.\n\n"
                    f"Plan steps: {[step.model_dump() for step in deterministic_output.plan.steps]}"
                ),
                temperature=0.2,
            )

            return PlanningAgentOutput(
                plan=deterministic_output.plan,
                reasoning=deterministic_output.reasoning,
                warnings=deterministic_output.warnings,
                summary=llm_summary,
            )

        except LLMServiceError:
            return deterministic_output