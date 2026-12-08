from agents.requirement_agent import (
    analyze
)

from agents.testcase_agent import (
    generate
)

from agents.bug_agent import (
    create_bug
)

from agents.knowledge_agent import (
    find_related_knowledge
)

from agents.regression_agent import (
    generate_regression
)

from agents.search_agent import (
    search_knowledge
)

from services.report_service import (
    save_json,
    timestamp
)


# ==========================================
# REQUIREMENT
# ==========================================

requirement = """
Federal admins can create sectors and subsectors.

Each sector can be Active or Inactive.

Each subsector belongs to exactly one sector.

Subsectors should follow hierarchy rules and
must not violate parent-child integrity.
"""


# ==========================================
# REQUIREMENT ANALYSIS
# ==========================================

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


# ==========================================
# TEST CASE GENERATION
# ==========================================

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


# ==========================================
# BUG SIMULATION
# ==========================================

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


# ==========================================
# BUG REPORT
# ==========================================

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


# ==========================================
# KNOWLEDGE RETRIEVAL
# ==========================================

knowledge = find_related_knowledge(
    bug.model_dump()
)

print(
    f"\nHistorical occurrences: "
    f"{knowledge.occurrence_count}\n"
)

print("\n=== KNOWLEDGE INSIGHT ===\n")

print(
    knowledge.model_dump_json(
        indent=2
    )
)

# Optional persistence

save_json(
    knowledge.model_dump(),
    f"reports/knowledge/{timestamp()}_insight.json"
)


# ==========================================
# REGRESSION GENERATION
# ==========================================

regression = generate_regression(
    bug=bug.model_dump(),
    knowledge=knowledge.model_dump()
)

print("\n=== REGRESSION SUITE ===\n")

print(
    regression.model_dump_json(
        indent=2
    )
)

save_json(
    regression.model_dump(),
    f"reports/regressions/{timestamp()}_regression.json"
)

save_json(
    regression.model_dump(),
    f"knowledge/regressions/{regression.regression_id}.json"
)

results = search_knowledge(
    "Hierarchy"
)

print(
    "\n=== SEARCH RESULTS ===\n"
)

print(
    results.model_dump_json(
        indent=2
    )
)

# ==========================================
# COMPLETE
# ==========================================

print("\n=== QA PIPELINE COMPLETE ===")