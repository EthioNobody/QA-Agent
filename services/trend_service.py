from collections import Counter

from schemas.trend import (
    TrendResponse
)

from services.repository_service import (
    Repository
)

from services.dashboard_service import (
    DISPLAY_NAMES,
    normalize_root_cause
)


def build_trends(
) -> TrendResponse:

    bugs = (
        Repository.load_bugs()
    )

    regressions = (
        Repository.load_regressions()
    )

    bug_types = Counter()

    modules = Counter()

    risk_areas = Counter()

    root_causes = Counter()

    for bug in bugs:

        bug_type = bug.get(
            "bug_type"
        )

        if bug_type:

            bug_types[
                bug_type
            ] += 1

        module = bug.get(
            "module"
        )

        if module:

            modules[
                module
            ] += 1

        for area in bug.get(
            "affected_areas",
            []
        ):

            risk_areas[
                area
            ] += 1

        for cause in bug.get(
            "root_cause_hypothesis",
            []
        ):

            root_causes[
                normalize_root_cause(
                    cause
                )
            ] += 1

    most_common_bug_type = ""

    if bug_types:

        most_common_bug_type = (

            bug_types
            .most_common(1)[0][0]

        )

    most_common_module = ""

    if modules:

        most_common_module = (

            modules
            .most_common(1)[0][0]

        )

    most_common_risk_area = ""

    if risk_areas:

        most_common_risk_area = (

            risk_areas
            .most_common(1)[0][0]

        )

    most_common_root_cause = ""

    if root_causes:

        most_common_root_cause = (
    DISPLAY_NAMES.get(
        root_causes
        .most_common(1)[0][0],

        root_causes
        .most_common(1)[0][0].title()
    )
)

    total_bugs = len(
        bugs
    )

    total_regressions = len(
        regressions
    )

    coverage = 0.0

    if total_bugs:

        coverage = round(

            (
                total_regressions
                /
                total_bugs
            ) * 100,

            2

        )

    return TrendResponse(

        most_common_bug_type=
        most_common_bug_type,

        most_common_module=
        most_common_module,

        most_common_root_cause=
        most_common_root_cause,

        most_common_risk_area=
        most_common_risk_area,

        total_bugs=
        total_bugs,

        total_regressions=
        total_regressions,

        regression_coverage_percent=
        coverage,

        bug_type_distribution=
        dict(bug_types),

        module_distribution=
        dict(modules),

        summary=(

            f"Most common bug type is "

            f"'{most_common_bug_type}'. "

            f"Most affected module is "

            f"'{most_common_module}'. "

            f"Regression coverage is "

            f"{coverage}%."

        )

    )