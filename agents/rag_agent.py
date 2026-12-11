from schemas.rag import (
    RAGResponse
)

from services.repository_service import (
    Repository
)

from services.knowledge_insight_builder import (
    KnowledgeInsightBuilder
)


class RAGAgent:

    @staticmethod
    def ask(
        question: str
    ):

        bugs = (
            Repository.load_bugs()
        )

        regressions = (
            Repository.load_regressions()
        )

        tests = (
            Repository.load_testcases()
        )

        knowledge = (

            KnowledgeInsightBuilder
            .build(

                bugs,

                regressions,

                tests

            )

        )

        answer_parts = []

        if knowledge.occurrence_count:

            answer_parts.append(

                f"Found "

                f"{knowledge.occurrence_count} "

                f"similar historical bugs."

            )

        if knowledge.root_causes:

            answer_parts.append(

                "Common root causes include: "

                +

                ", ".join(

                    knowledge.root_causes[:5]

                )

                + "."

            )

        if knowledge.affected_modules:

            answer_parts.append(

                "Frequently affected modules: "

                +

                ", ".join(

                    knowledge.affected_modules

                )

                + "."

            )

        if knowledge.risk_areas:

            answer_parts.append(

                "Primary risk areas: "

                +

                ", ".join(

                    knowledge.risk_areas[:5]

                )

                + "."

            )

        answer = " ".join(
            answer_parts
        )

        return RAGResponse(

            question=
            question,

            answer=
            answer,

            confidence=
            0.90,

            artifacts_used=[

                bug.bug_id

                for bug

                in knowledge.similar_bugs

            ],

            root_causes=
            knowledge.root_causes,

            affected_modules=
            knowledge.affected_modules,

            risk_areas=
            knowledge.risk_areas

        )


def ask_knowledge_base(
    question: str
):

    return (
        RAGAgent.ask(
            question
        )
    )