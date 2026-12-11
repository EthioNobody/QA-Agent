from services.repository_service import (
    Repository
)

from services.knowledge_insight_builder import (
    KnowledgeInsightBuilder
)


def find_related_knowledge(
    bug
):

    bug_type = (
        bug.get(
            "bug_type"
        )
    )

    matching_bugs = [

        item

        for item

        in Repository.load_bugs()

        if item.get(
            "bug_type"
        )
        ==
        bug_type

    ]

    return (

        KnowledgeInsightBuilder
        .build(

            matching_bugs,

            Repository
            .load_regressions(),

            Repository
            .load_testcases()

        )

    )