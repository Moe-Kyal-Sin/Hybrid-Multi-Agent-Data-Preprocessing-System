from app.schemas.agent_schema import AnalysisAgentOutput
from app.schemas.candidate_schema import CandidateOption, CandidateOptionsResponse
from app.schemas.profile_schema import DatasetProfile


def build_candidate_options(
    profile: DatasetProfile,
    analysis_output: AnalysisAgentOutput,
) -> CandidateOptionsResponse:
    global_options: list[CandidateOption] = []
    column_options: dict[str, list[CandidateOption]] = {}

    if analysis_output.duplicate_rows > 0:
        global_options.append(
            CandidateOption(
                action="remove_duplicates",
                column=None,
                method=None,
                description="Remove duplicate rows from the dataset.",
            )
        )

    for column in profile.column_profiles:
        options: list[CandidateOption] = []

        if column.detected_type == "numeric":
            if column.missing_count > 0:
                options.append(
                    CandidateOption(
                        action="fill_missing_numeric",
                        column=column.name,
                        method="mean",
                        description=f"Fill missing numeric values in '{column.name}' using mean.",
                    )
                )
                options.append(
                    CandidateOption(
                        action="fill_missing_numeric",
                        column=column.name,
                        method="median",
                        description=f"Fill missing numeric values in '{column.name}' using median.",
                    )
                )

            options.append(
                CandidateOption(
                    action="standard_scale",
                    column=column.name,
                    method=None,
                    description=f"Apply standard scaling to numeric column '{column.name}'.",
                )
            )
            options.append(
                CandidateOption(
                    action="minmax_scale",
                    column=column.name,
                    method=None,
                    description=f"Apply min-max scaling to numeric column '{column.name}'.",
                )
            )

        elif column.detected_type == "categorical":
            if column.missing_count > 0:
                options.append(
                    CandidateOption(
                        action="fill_missing_categorical",
                        column=column.name,
                        method="mode",
                        description=f"Fill missing categorical values in '{column.name}' using mode.",
                    )
                )
                options.append(
                    CandidateOption(
                        action="fill_missing_categorical",
                        column=column.name,
                        method="unknown",
                        description=f"Fill missing categorical values in '{column.name}' with 'Unknown'.",
                    )
                )

            if column.unique_count <= 20:
                options.append(
                    CandidateOption(
                        action="one_hot_encode",
                        column=column.name,
                        method=None,
                        description=f"Apply one-hot encoding to categorical column '{column.name}'.",
                    )
                )
            else:
                options.append(
                    CandidateOption(
                        action="label_encode",
                        column=column.name,
                        method=None,
                        description=f"Apply label encoding to categorical column '{column.name}'.",
                    )
                )

        column_options[column.name] = options

    return CandidateOptionsResponse(
        global_options=global_options,
        column_options=column_options,
        summary="Candidate preprocessing options were generated from the dataset profile and analysis output.",
    )