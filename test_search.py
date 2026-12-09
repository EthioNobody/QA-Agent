from agents.search_agent import (
    search_knowledge
)

queries = [

    "Hierarchy",

    "Subsector Management",

    "Data Integrity",

    "status propagation",

    "BUG-1F23E9BC"

]

for query in queries:

    result = search_knowledge(
        query
    )

    print(
        "\n================================="
    )

    print(
        "Query:",
        query
    )

    print(
        "Total:",
        result.total_matches
    )

    print(
        "Unique:",
        result.unique_matches
    )

    for item in result.artifacts:

        print(
            item.score,
            item.artifact_type,
            item.artifact_id,
            item.title
        )