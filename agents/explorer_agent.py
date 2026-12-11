from schemas.explorer import (
    ExplorerResponse,
    ExplorerInsight
)

from services.repository_service import (
    Repository
)

from services.knowledge_insight_builder import (
    KnowledgeInsightBuilder
)


def explore_knowledge(
    query: str
):

    insight = (

        KnowledgeInsightBuilder
        .build(

            Repository.load_bugs(),

            Repository.load_regressions(),

            Repository.load_testcases()

        )

    )

    return ExplorerResponse(

        query=query,

        bug_count=
        len(
            Repository.load_bugs()
        ),

        test_suite_count=
        len(
            Repository.load_testcases()
        ),

        regression_count=
        len(
            Repository.load_regressions()
        ),

        insight=
        ExplorerInsight(

            representative_bug=
            insight.representative_bug,

            affected_modules=
            insight.affected_modules,

            risk_areas=
            insight.risk_areas,

            recurring_patterns=
            insight.recurring_patterns

        )

    )