from agents.rag_agent import (
    ask_knowledge_base
)


response = (

    ask_knowledge_base(

        "What hierarchy problems have occurred before?"

    )

)

print()

print("=" * 60)
print("QUESTION")
print("=" * 60)

print(
    response.question
)

print()

print("=" * 60)
print("ANSWER")
print("=" * 60)

print(
    response.answer
)

print()

print("=" * 60)
print("RELATED ARTIFACTS")
print("=" * 60)

for item in response.related_artifacts:

    print(
        item
    )

print()

print("=" * 60)
print("CONTEXTS")
print("=" * 60)

for context in response.contexts:

    print()

    print(
        context.artifact_id
    )

    print(
        context.artifact_type
    )

    print(
        context.similarity_score
    )