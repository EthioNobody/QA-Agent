from agents.explorer_agent import (
    explore_knowledge
)


result = explore_knowledge(
    "Hierarchy"
)

print(
    "QUERY:",
    result.query
)

print(
    "BUGS:",
    result.bug_count
)

print(
    "TEST SUITES:",
    result.test_suite_count
)

print(
    "REGRESSIONS:",
    result.regression_count
)

print()

print(
    "REPRESENTATIVE BUG:"
)

print(
    result.insight.representative_bug
)

print()

print(
    "AFFECTED MODULES:"
)

for module in result.insight.affected_modules:

    print(
        "-",
        module
    )

print()

print(
    "RISK AREAS:"
)

for risk in result.insight.risk_areas:

    print(
        "-",
        risk
    )

print()

print(
    "RECURRING PATTERNS:"
)

for pattern in result.insight.recurring_patterns:

    print(
        "-",
        pattern
    )

print()

for section in result.sections:

    print()

    print(
        section.title
    )

    print(
        "-" * len(
            section.title
        )
    )

    for item in section.artifact_ids:

        print(item)