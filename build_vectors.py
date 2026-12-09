from repositories.vector_repository import (
    VectorRepository
)

from services.repository_service import (
    Repository
)


bugs = Repository.load_bugs()

seen = set()

indexed = 0

for bug in bugs:

    key = (

        bug.get(
            "title",
            ""
        ).lower(),

        bug.get(
            "bug_type",
            ""
        ).lower()

    )

    if key in seen:
        continue

    seen.add(
        key
    )

    text = " ".join([

        bug.get(
            "title",
            ""
        ),

        bug.get(
            "summary",
            ""
        ),

        " ".join(

            bug.get(
                "root_cause_hypothesis",
                []
            )

        ),

        " ".join(

            bug.get(
                "affected_areas",
                []
            )

        )

    ])

    VectorRepository.add_document(

        artifact_id=
        bug["bug_id"],

        artifact_type=
        "Bug",

        text=text

    )

    indexed += 1


regressions = (
    Repository.load_regressions()
)

for regression in regressions:

    text = " ".join([

        regression.get(
            "bug_id",
            ""
        ),

        " ".join([

            test.get(
                "title",
                ""
            )

            for test in regression.get(
                "regression_tests",
                []
            )

        ])

    ])

    VectorRepository.add_document(

        artifact_id=
        regression.get(
            "regression_id"
        ),

        artifact_type=
        "Regression",

        text=text

    )

    indexed += 1


test_suites = (
    Repository.load_testcases()
)

for suite in test_suites:

    text = str(
        suite
    )

    VectorRepository.add_document(

        artifact_id=
        suite.get(
            "suite_id"
        ),

        artifact_type=
        "TestSuite",

        text=text

    )

    indexed += 1


print(
    f"Indexed {indexed} artifacts"
)