from agents.search_agent import (
    search_knowledge
)

result = search_knowledge(
    "Hierarchy"
)

print()

print(
    "Query:",
    result.query
)

print(
    "Total Matches:",
    result.total_matches
)

print(
    "Unique Matches:",
    result.unique_matches
)

print()

for artifact in result.artifacts:

    print(

        artifact.score,

        artifact.artifact_type,

        artifact.artifact_id,

        artifact.title

    )