from pydantic import (
    BaseModel,
    Field
)

from typing import (
    List,
    Optional
)


class SearchArtifact(
    BaseModel
):

    artifact_id: str

    artifact_type: str

    title: str

    score: float

    relevance_reason: str

    bug_type: Optional[str] = None

    module: Optional[str] = None


class SearchResults(
    BaseModel
):

    query: str

    total_matches: int

    unique_matches: int

    artifacts: List[
        SearchArtifact
    ] = Field(
        default_factory=list
    )

    summary: str

    @classmethod
    def from_repository(
        cls,
        query: str,
        matches: list
    ):

        artifacts = []

        seen = set()

        for item in matches:

            data = item.get(
                "data",
                {}
            )

            artifact_type = item.get(
                "artifact_type",
                "Unknown"
            )

            artifact_id = (

                data.get(
                    "bug_id"
                )

                or

                data.get(
                    "suite_id"
                )

                or

                data.get(
                    "regression_id"
                )

                or

                data.get(
                    "requirement_id"
                )

                or

                "UNKNOWN"

            )

            if artifact_id in seen:
                continue

            seen.add(
                artifact_id
            )

            artifacts.append(

                SearchArtifact(

                    artifact_id=
                    artifact_id,

                    artifact_type=
                    artifact_type,

                    title=(

                        data.get(
                            "title"
                        )

                        or

                        data.get(
                            "feature_name"
                        )

                        or

                        artifact_id

                    ),

                    score=(

                        4.0

                        if artifact_type
                        ==
                        "Bug"

                        else

                        3.0

                        if artifact_type
                        ==
                        "Regression"

                        else

                        2.0

                    ),

                    relevance_reason=
                    f"Matched {artifact_type.lower()} repository",

                    bug_type=
                    data.get(
                        "bug_type"
                    ),

                    module=
                    data.get(
                        "module"
                    )

                )

            )

        return cls(

            query=query,

            total_matches=len(
                matches
            ),

            unique_matches=len(
                artifacts
            ),

            artifacts=
            artifacts,

            summary=(
                f"Found "
                f"{len(matches)} matches "
                f"and "
                f"{len(artifacts)} "
                f"unique artifacts "
                f"for '{query}'."
            )

        )