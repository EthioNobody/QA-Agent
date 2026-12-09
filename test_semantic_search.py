# test_semantic_search.py

from repositories.vector_repository import (
    VectorRepository
)

results = VectorRepository.search(
    "active child under inactive parent",
    top_k=5
)

print()

print("=" * 60)
print("SEMANTIC SEARCH")
print("=" * 60)

for score, doc in results:

    print()

    print(
        "Score:",
        round(
            float(score),
            4
        )
    )

    print(
        "Artifact:",
        doc["artifact_id"]
    )

    print(
        "Type:",
        doc["artifact_type"]
    )

    print(
        "Text:",
        doc["text"][:150]
    )