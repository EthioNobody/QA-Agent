from services.dashboard_service import (
    build_dashboard
)


dashboard = (
    build_dashboard()
)

print()

print("=" * 60)

print(
    "QA KNOWLEDGE DASHBOARD"
)

print("=" * 60)

print()

print(
    "TOTAL BUGS:",
    dashboard.total_bugs
)

print(
    "TOTAL TEST SUITES:",
    dashboard.total_test_suites
)

print(
    "TOTAL REGRESSIONS:",
    dashboard.total_regressions
)

print()

print(
    "BUG TYPES"
)

print("-" * 20)

for name, count in (
    dashboard.bug_types.items()
):

    print(
        f"{name}: {count}"
    )

print()

print(
    "MODULES"
)

print("-" * 20)

for name, count in (
    dashboard.modules.items()
):

    print(
        f"{name}: {count}"
    )

print()

print(
    "TOP ROOT CAUSES"
)

print("-" * 20)

for cause in (
    dashboard.top_root_causes
):

    print(
        "-",
        cause
    )

print()

print(
    "SUMMARY"
)

print("-" * 20)

print(
    dashboard.summary
)