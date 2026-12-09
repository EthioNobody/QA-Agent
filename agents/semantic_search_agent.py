from repositories.vector_repository import (
    VectorRepository
)

from schemas.semantic import (
    SemanticResult,
    SemanticSearchResponse
)


def semantic_search(
    query: str,
    top_k: int = 5
) -> SemanticSearchResponse:

    matches = (
        VectorRepository.search(
            query,
            top_k=top_k
        )
    )

    results = []

    for score, doc in matches:

        results.append(

            SemanticResult(

                artifact_id=
                doc["artifact_id"],

                artifact_type=
                doc["artifact_type"],

                similarity_score=
                round(
                    float(score),
                    4
                ),

                preview=
                doc["text"][:250]

            )

        )

    return SemanticSearchResponse(

        query=query,

        results=results

    )