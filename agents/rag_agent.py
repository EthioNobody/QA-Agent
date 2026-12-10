from pathlib import Path

from schemas.rag import (
    RAGResponse
)

from services.context_builder import (
    build_context
)

from services.knowledge_retriever import (
    KnowledgeRetriever
)

from services.rag_context_service import (
    RAGContextService
)

from services.ollama_service import (
    OllamaService
)


class RAGAgent:

    @staticmethod
    def ask(
        question: str
    ) -> RAGResponse:

        #
        # Retrieval
        #

        contexts = (
            build_context(
                question
            )
        )

        artifact_ids = [

            context.artifact_id

            for context

            in contexts

        ]

        #
        # Knowledge Enrichment
        #

        artifacts = (

            KnowledgeRetriever
            .retrieve_artifacts(
                artifact_ids
            )

        )

        knowledge = (

            KnowledgeRetriever
            .summarize_knowledge(
                artifacts
            )

        )

        #
        # Context Assembly
        #

        context_text = (

            RAGContextService
            .build(
                artifact_ids
            )

        )

        #
        # Prompt
        #

        prompt_template = Path(
            "prompts/rag.txt"
        ).read_text(
            encoding="utf-8"
        )

        prompt = (

            prompt_template
            .replace(
                "{question}",
                question
            )
            .replace(
                "{context}",
                context_text
            )

        )

        #
        # LLM Synthesis
        #

        answer = (

            OllamaService.generate(
                prompt
            )
        )

        return RAGResponse(

            question=
            question,

            contexts=
            contexts,

            answer=
            answer,

            root_causes=
            knowledge.get(
                "root_causes",
                []
            ),

            related_artifacts=
            artifact_ids

        )


def ask_knowledge_base(
    question: str
):

    return (
        RAGAgent.ask(
            question
        )
    )