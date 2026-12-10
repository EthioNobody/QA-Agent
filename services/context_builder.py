from repositories.vector_repository import (
    VectorRepository
)

from schemas.rag import (
    RetrievedContext
)


def build_context(
    query: str,
    top_k: int = 20
):

    matches = (
        VectorRepository.search(
            query,
            top_k=top_k
        )
    )

    bugs = []

    regressions = []

    tests = []

    for score, doc in matches:

        context = RetrievedContext(

            artifact_id=
            doc["artifact_id"],

            artifact_type=
            doc["artifact_type"],

            similarity_score=
            round(
                float(score),
                4
            ),

            content=
            doc["text"]

        )

        artifact_type = (
            doc["artifact_type"]
            .lower()
        )

        if artifact_type == "bug":

            bugs.append(
                context
            )

        elif artifact_type == "regression":

            regressions.append(
                context
            )

        elif artifact_type == "testsuite":

            tests.append(
                context
            )

    return (

        bugs[:2]

        +

        regressions[:2]

        +

        tests[:2]

    )