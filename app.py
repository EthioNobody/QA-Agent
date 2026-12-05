from agents.requirement_agent import (
    analyze
)

from agents.testcase_agent import (
    generate
)

from agents.regression_agent import (
    generate_regression
)

from agents.bug_agent import (
    create_bug
)

from services.report_service import (
    save_json,
    timestamp
)


# ===================================
# STEP 1: REQUIREMENT
# ===================================

requirement = """
Federal admin can create subsectors under sectors.
A subsector can be marked Active or Inactive.
A sector can also be Active or Inactive.
"""

# ===================================
# STEP 2: REQUIREMENT ANALYSIS
# ===================================

analysis = analyze(
    requirement
)

print("\n=== REQUIREMENT ANALYSIS ===\n")

print(
    analysis.model_dump_json(
        indent=2
    )
)

save_json(
    analysis.model_dump(),
    f"reports/analyses/{timestamp()}_analysis.json"
)

save_json(
    analysis.model_dump(),
    f"knowledge/requirements/REQ-{timestamp()}.json"
)


# ===================================
# STEP 3: GENERATE TEST CASES
# ===================================

tests = generate(
    analysis.model_dump()
)

print("\n=== TEST CASES ===\n")

print(
    tests.model_dump_json(
        indent=2
    )
)

save_json(
    tests.model_dump(),
    f"reports/testcases/{timestamp()}_testcases.json"
)

save_json(
    tests.model_dump(),
    f"knowledge/testcases/{tests.suite_id}.json"
)

# ===================================
# STEP 4: SIMULATED FAILURE
# ===================================

bug_data = """
Module: Subsector Management

Observed Behavior:
Federal admin created an active subsector under an inactive sector.

Expected Behavior:
System should prevent creation of active subsectors under inactive parent sectors.

Actual Behavior:
Subsector created successfully.

Severity:
High
"""

# ===================================
# STEP 5: GENERATE BUG REPORT
# ===================================

bug = create_bug(
    bug_data
)

print("\n=== BUG REPORT ===\n")

print(
    bug.model_dump_json(
        indent=2
    )
)

save_json(
    bug.model_dump(),
    f"reports/bugs/{timestamp()}_bug.json"
)

save_json(
    bug.model_dump(),
    f"knowledge/bugs/{bug.bug_id}.json"
)

# ===================================
# STEP 6: GENERATE REGRESSION TESTS
# ===================================

regression_suite = generate_regression(
    bug
)

print("\n=== REGRESSION TESTS ===\n")

print(
    regression_suite.model_dump_json(
        indent=2
    )
)

save_json(
    regression_suite.model_dump(),
    f"reports/regressions/{timestamp()}_regression.json"
)

save_json(
    regression_suite.model_dump(),
    f"knowledge/regressions/REG-{regression_suite.regression_id}.json"
)

print("\n=== QA PIPELINE COMPLETE ===")


