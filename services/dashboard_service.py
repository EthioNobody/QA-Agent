from collections import Counter

from schemas.dashboard import (
    DashboardResponse
)

from services.repository_service import (
    Repository
)


ROOT_CAUSE_ALIASES = {

    #
    # Status Propagation
    #

    "status propagation logic fails to validate parent-child relationships":
        "status propagation failure",

    "status propagation logic fails for parent-child relationships":
        "status propagation failure",

    "status propagation logic fails to validate parent status before allowing child creation":
        "status propagation failure",

    "status propagation validation failure":
        "status propagation failure",

    #
    # Hierarchy Integrity
    #

    "hierarchy integrity checks not enforced in api endpoint":
        "hierarchy integrity enforcement failure",

    "hierarchy integrity checks not enforced for parent-child relationships":
        "hierarchy integrity enforcement failure",

    "invalid hierarchy creation if parent-child constraints are not enforced":
        "hierarchy integrity enforcement failure",

    #
    # Parent Validation
    #

    "missing validation for parent sector status during subsector creation":
        "parent status validation failure",

    "missing parent sector validation":
        "parent status validation failure",

    "missing validation check for parent sector status during subsector creation":
        "parent status validation failure",

    #
    # Orphan Prevention
    #

    "orphaned subsectors if parent deletion logic is incomplete":
        "orphan prevention failure",

    "orphaned record creation":
        "orphan prevention failure",

 # existing aliases ...

    "hierarchy integrity checks not properly enforced in business rules":
        "hierarchy integrity enforcement failure",

    "status propagation logic bypassed for child creation":
        "status propagation failure",

    "business rules fail to enforce parent-child relationships":
        "hierarchy integrity enforcement failure",

    "child creation bypasses status propagation validation":
        "status propagation failure",
#
# Additional Status Propagation Variants
#

"status propagation logic fails to validate parent status":
    "status propagation failure",

"status propagation logic bypassed for child creation":
    "status propagation failure",

"status propagation logic does not validate parent status":
    "status propagation failure",

#
# Additional Hierarchy Integrity Variants
#

"hierarchy integrity constraints not properly enforced in database layer":
    "hierarchy integrity enforcement failure",

"hierarchy integrity constraints not enforced at database level":
    "hierarchy integrity enforcement failure",

"hierarchy integrity checks not properly enforced in business rules":
    "hierarchy integrity enforcement failure",

"business rules fail to enforce parent-child relationships":
    "hierarchy integrity enforcement failure",

}


DISPLAY_NAMES = {

    "parent status validation failure":
        "Parent Status Validation Failure",

    "status propagation failure":
        "Status Propagation Failure",

    "hierarchy integrity enforcement failure":
        "Hierarchy Integrity Enforcement Failure",

    "orphan prevention failure":
        "Orphan Prevention Failure"
}


def normalize_root_cause(
    cause: str
) -> str:

    cause = (
        cause
        .strip()
        .lower()
    )

    if cause in ROOT_CAUSE_ALIASES:

        return ROOT_CAUSE_ALIASES[
            cause
        ]

    #
    # Parent validation
    #

    if (
        "parent sector status"
        in cause
        or
        "parent validation"
        in cause
    ):

        return (
            "parent status validation failure"
        )

    #
    # Status propagation
    #

    if (
        "status propagation"
        in cause
    ):

        return (
            "status propagation failure"
        )

    #
    # Hierarchy integrity
    #

    if (
        "hierarchy integrity"
        in cause
        or
        "hierarchy constraint"
        in cause
    ):

        return (
            "hierarchy integrity enforcement failure"
        )

    #
    # Orphans
    #

    if (
        "orphan"
        in cause
    ):

        return (
            "orphan prevention failure"
        )

    return cause


def build_dashboard(
) -> DashboardResponse:

    bugs = (
        Repository.load_bugs()
    )

    test_suites = (
        Repository.load_testcases()
    )

    regressions = (
        Repository.load_regressions()
    )

    bug_types = Counter()

    modules = Counter()

    root_causes = Counter()

    risk_areas = Counter()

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

        for cause in bug.get(
            "root_cause_hypothesis",
            []
        ):

            normalized = (
                normalize_root_cause(
                    cause
                )
            )

            root_causes[
                normalized
            ] += 1

        for area in bug.get(
            "affected_areas",
            []
        ):

            risk_areas[
                area
            ] += 1

    formatted_root_causes = {

        DISPLAY_NAMES.get(
            key,
            key.title()
        ): value

        for key, value

        in root_causes.items()

    }

    top_root_causes = [

        DISPLAY_NAMES.get(
            name,
            name.title()
        )

        for name, _

        in root_causes.most_common(
            5
        )

    ]

    return DashboardResponse(

        total_bugs=len(
            bugs
        ),

        total_test_suites=len(
            test_suites
        ),

        total_regressions=len(
            regressions
        ),

        bug_types=dict(
            bug_types
        ),

        modules=dict(
            modules
        ),

        root_causes=
        formatted_root_causes,

        risk_areas=dict(
            risk_areas
        ),

        top_root_causes=
        top_root_causes,

        summary=(

            f"Repository contains "

            f"{len(bugs)} bugs, "

            f"{len(test_suites)} test suites, "

            f"and "

            f"{len(regressions)} "

            f"regression suites."

        )

    )