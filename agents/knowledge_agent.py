from agents.base_agent import BaseAgent

from schemas.knowledge import (
    KnowledgeInsight
)

from services.repository_service import (
    Repository
)


class KnowledgeAgent(
    BaseAgent
):

    prompt_file = (
        "prompts/knowledge.txt"
    )


def find_related_knowledge(
    bug
) -> KnowledgeInsight:

    related_bugs = (
        Repository.get_related_bugs(
            bug
        )
    )

    agent = KnowledgeAgent()

    result = agent.invoke(
        bug=bug,
        historical_bugs=related_bugs
    )

    insight = (
        KnowledgeInsight.model_validate(
            result
        )
    )

    insight.occurrence_count = (
        len(related_bugs)
    )

    return insight