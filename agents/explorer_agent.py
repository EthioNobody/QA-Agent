from collections import Counter

from agents.search_agent import (
    search_knowledge
)

from schemas.explorer import (
    ExplorerResponse,
    ExplorerSection,
    ExplorerInsight
)

from services.repository_service import (
    Repository
)


KNOWN_MODULES = {

    "Sector Management",

    "Subsector Management",

    "Workflow Validation",

    "Hierarchy Validation Engine",

    "Status Propagation Service"

}


def explore_knowledge(
    query: str
) -> ExplorerResponse:

    results = search_knowledge(
        query
    )

    bugs = []
    tests = []
    regressions = []

    patterns = []

    affected_modules = set()

    risk_areas = set()

    for artifact in results.artifacts:

        artifact_type = (
            artifact.artifact_type
            .lower()
        )

        #
        # BUGS
        #

        if (
            artifact_type
            == "bug"
        ):

            bugs.append(
                artifact.artifact_id
            )

            bug = (
                Repository.get_bug_by_id(
                    artifact.artifact_id
                )
            )

            if not bug:
                continue

            module = bug.get(
                "module"
            )

            if module:

                affected_modules.add(
                    module
                )

            for area in bug.get(
                "affected_areas",
                []
            ):

                if area in KNOWN_MODULES:

                    affected_modules.add(
                        area
                    )

                else:

                    risk_areas.add(
                        area
                    )

            for cause in bug.get(
                "root_cause_hypothesis",
                []
            ):

                patterns.append(
                    cause
                )

        #
        # TEST SUITES
        #

        elif (
            artifact_type
            == "testsuite"
        ):

            tests.append(
                artifact.artifact_id
            )

        #
        # REGRESSIONS
        #

        elif (
            artifact_type
            == "regression"
        ):

            regressions.append(
                artifact.artifact_id
            )

    counts = Counter(
        patterns
    )

    recurring_patterns = [

        name

        for name, _

        in counts.most_common(5)

    ]

    representative_bug = ""

    if bugs:

        representative_bug = (
            bugs[0]
        )

    insight = ExplorerInsight(

        recurring_patterns=
        recurring_patterns,

        affected_modules=
        sorted(
            affected_modules
        ),

        risk_areas=
        sorted(
            risk_areas
        ),

        representative_bug=
        representative_bug

    )

    sections = [

        ExplorerSection(
            title="Bugs",
            artifact_ids=bugs
        ),

        ExplorerSection(
            title="Test Suites",
            artifact_ids=tests
        ),

        ExplorerSection(
            title="Regressions",
            artifact_ids=regressions
        )

    ]

    return ExplorerResponse(

        query=query,

        bug_count=len(
            bugs
        ),

        test_suite_count=len(
            tests
        ),

        regression_count=len(
            regressions
        ),

        insight=insight,

        sections=sections,

        summary=(

            f"Found "

            f"{len(bugs)} bugs, "

            f"{len(tests)} test suites, "

            f"{len(regressions)} regressions "

            f"related to '{query}'."

        )

    )