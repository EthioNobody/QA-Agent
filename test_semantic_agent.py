from agents.semantic_search_agent import (
    semantic_search
)


queries = [

    "status inheritance issue",

    "active child under inactive parent",

    "parent validation failure",

    "hierarchy integrity problem"

]

for query in queries:

    result = semantic_search(
        query
    )

    print()

    print("=" * 70)

    print(
        "QUERY:",
        query
    )

    print("=" * 70)

    for item in result.results:

        print()

        print(
            "Score:",
            item.similarity_score
        )

        print(
            "Artifact:",
            item.artifact_id
        )

        print(
            "Type:",
            item.artifact_type
        )

        print(
            "Preview:"
        )

        print(
            item.preview
        )