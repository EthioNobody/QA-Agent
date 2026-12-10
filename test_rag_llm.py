from agents.rag_agent import (
    ask_knowledge_base
)

response = ask_knowledge_base(

    "What hierarchy problems have occurred before?"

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