from schemas.search import (
    SearchArtifact,
    SearchResponse
)

from services.repository_service import (
    Repository
)


def calculate_bug_score(
    bug,
    query
):

    score = 0

    q = query.lower()

    title = bug.get(
        "title",
        ""
    ).lower()

    bug_type = bug.get(
        "bug_type",
        ""
    ).lower()

    module = bug.get(
        "module",
        ""
    ).lower()

    if q in title:
        score += 5

    if q in bug_type:
        score += 4

    if q in module:
        score += 3

    if q == bug.get(
    "bug_id",
    ""
    ).lower():
        score += 10

    if q in bug.get(
    "bug_id",
    ""
    ).lower():

        score += 8

    return max(
        score,
        1
    )


def search_knowledge(
    query: str
) -> SearchResponse:

    results = Repository.search_all(
        query
    )

    artifacts = []

    #
    # BUGS
    #

    for bug in results["bugs"]:

        artifacts.append(

            SearchArtifact(

                artifact_id=bug.get(
                    "bug_id",
                    "UNKNOWN"
                ),

                artifact_type="Bug",

                title=bug.get(
                    "title",
                    ""
                ),

                bug_type=bug.get(
                    "bug_type"
                ),

                module=bug.get(
                    "module"
                ),

                score=calculate_bug_score(
                    bug,
                    query
                ),

                relevance_reason=(
                    "Matched bug repository"
                )

            )

        )

    #
    # TEST SUITES
    #

    for suite in results[
        "testcases"
    ]:

        artifacts.append(

            SearchArtifact(

                artifact_id=suite.get(
                    "suite_id",
                    "UNKNOWN"
                ),

                artifact_type="TestSuite",

                title=suite.get(
                    "feature_name",
                    "Unknown Feature"
                ),

                score=2,

                relevance_reason=(
                    "Matched test suite"
                )

            )

        )

    #
    # REGRESSIONS
    #

    for regression in results[
        "regressions"
    ]:

        artifacts.append(

            SearchArtifact(

                artifact_id=regression.get(
                    "regression_id",
                    "UNKNOWN"
                ),

                artifact_type="Regression",

                title=(
                    f"Regression for "
                    f"{regression.get('bug_id','')}"
                ),

                score=3,

                relevance_reason=(
                    "Matched regression suite"
                )

            )

        )

    #
    # DEDUPLICATION
    #

    seen = set()

    unique_artifacts = []

    for artifact in artifacts:

        if artifact.artifact_type == "Regression":
            key = (
                "hierarchy-regression",
                artifact.artifact_type
            )
        else:
            key = (
                artifact.title.lower(),
                artifact.artifact_type
            )

        if key in seen:
            continue

        seen.add(
            key
        )

        unique_artifacts.append(
            artifact
        )

    #
    # SORTING
    #

    unique_artifacts.sort(

        key=lambda a: a.score,

        reverse=True

    )

    #
    # RESPONSE
    #

    total_matches = len(
        artifacts
    )

    unique_matches = len(
        unique_artifacts
    )

    return SearchResponse(

        query=query,

        total_matches=total_matches,

        unique_matches=unique_matches,

        artifacts=unique_artifacts,

        summary=(

            f"Found "

            f"{total_matches} "

            f"matches and "

            f"{unique_matches} "

            f"unique artifacts "

            f"for '{query}'."

        )

    )