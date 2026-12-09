from services.trend_service import (
    build_trends
)


trend = build_trends()

print()

print(
    "=" * 60
)

print(
    "QA TREND ANALYSIS"
)

print(
    "=" * 60
)

print()

print(
    "MOST COMMON BUG TYPE:"
)

print(
    trend.most_common_bug_type
)

print()

print(
    "MOST COMMON MODULE:"
)

print(
    trend.most_common_module
)

print()

print(
    "MOST COMMON ROOT CAUSE:"
)

print(
    trend.most_common_root_cause
)

print()

print(
    "MOST COMMON RISK AREA:"
)

print(
    trend.most_common_risk_area
)

print()

print(
    "REGRESSION COVERAGE:"
)

print(
    f"{trend.regression_coverage_percent}%"
)

print()

print(
    trend.summary
)