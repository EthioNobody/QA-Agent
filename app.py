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

from agents.semantic_search_agent import (
    semantic_search
)

from agents.explorer_agent import (
    explore_knowledge
)

from agents.rag_agent import (
    ask_knowledge_base
)

from services.repository_service import (
    Repository
)

from services.report_service import (
    save_json,
    timestamp
)

from services.knowledge_retriever import (
    KnowledgeRetriever
)


def section(
    title: str
):

    print()

    print("=" * 60)

    print(title)

    print("=" * 60)

    print()


#
# REQUIREMENT
#

requirement = """
Hospital admins can create departments and units.

Each department can be Active or Inactive.

Each unit belongs to exactly one department.

Units should follow hierarchy rules and
must not violate parent-child integrity.
"""

section(
    "REQUIREMENT ANALYSIS"
)

analysis = analyze(
    requirement
)

print(

    analysis.model_dump_json(
        indent=2
    )

)

save_json(

    analysis.model_dump(),

    f"reports/analyses/"

    f"{timestamp()}_analysis.json"

)

save_json(

    analysis.model_dump(),

    f"knowledge/requirements/"

    f"REQ-{timestamp()}.json"

)

#
# TESTS
#

section(
    "TEST CASE GENERATION"
)

tests = generate(
    analysis.model_dump()
)

print(

    tests.model_dump_json(
        indent=2
    )

)

save_json(

    tests.model_dump(),

    f"reports/testcases/"

    f"{timestamp()}_testcases.json"

)

save_json(

    tests.model_dump(),

    f"knowledge/testcases/"

    f"{tests.suite_id}.json"

)

#
# BUG
#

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

section(
    "BUG REPORT"
)

bug = create_bug(
    bug_data
)

print(

    bug.model_dump_json(
        indent=2
    )

)

save_json(

    bug.model_dump(),

    f"reports/bugs/"

    f"{timestamp()}_bug.json"

)

save_json(

    bug.model_dump(),

    f"knowledge/bugs/"

    f"{bug.bug_id}.json"

)

#
# KNOWLEDGE
#

section(
    "KNOWLEDGE INSIGHT"
)

knowledge = (

    find_related_knowledge(

        bug.model_dump()

    )

)

print(

    f"Historical occurrences: "

    f"{knowledge.occurrence_count}"

)

print()

print(

    knowledge.model_dump_json(
        indent=2
    )

)

save_json(

    knowledge.model_dump(),

    f"reports/knowledge/"

    f"{timestamp()}_insight.json"

)

#
# REGRESSION
#

section(
    "REGRESSION SUITE"
)

regression = generate_regression(

    bug=
    bug.model_dump(),

    knowledge=
    knowledge.model_dump()

)

print(

    regression.model_dump_json(
        indent=2
    )

)

save_json(

    regression.model_dump(),

    f"reports/regressions/"

    f"{timestamp()}_regression.json"

)

save_json(

    regression.model_dump(),

    f"knowledge/regressions/"

    f"{regression.regression_id}.json"

)

#
# SEARCH
#

section(
    "KEYWORD SEARCH"
)

search_results = (

    search_knowledge(

        "Hierarchy"

    )

)

print(

    search_results
    .model_dump_json(
        indent=2
    )

)

#
# SEMANTIC SEARCH
#

section(
    "SEMANTIC SEARCH"
)

semantic_results = (

    semantic_search(

        "status inheritance issue"

    )

)

print(

    semantic_results
    .model_dump_json(
        indent=2
    )

)

#
# EXPLORER
#

section(
    "KNOWLEDGE EXPLORER"
)

explorer = (

    explore_knowledge(

        "Hierarchy"

    )

)

print(

    explorer
    .model_dump_json(
        indent=2
    )

)

#
# KNOWLEDGE RETRIEVER
#

section(
    "KNOWLEDGE RETRIEVER"
)

artifacts = (

    KnowledgeRetriever
    .get_full_knowledge()

)

print(

    {
        key: len(value)

        for key, value

        in artifacts.items()
    }

)

#
# RAG
#

section(
    "RAG QUESTION"
)

rag = (

    ask_knowledge_base(

        "What hierarchy problems have occurred before?"

    )

)

print(
    rag.answer
)

#
# REPOSITORY SUMMARY
#

section(
    "REPOSITORY SUMMARY"
)

print(

    {

        "requirements":
            len(
                Repository
                .load_requirements()
            ),

        "testcases":
            len(
                Repository
                .load_testcases()
            ),

        "bugs":
            len(
                Repository
                .load_bugs()
            ),

        "regressions":
            len(
                Repository
                .load_regressions()
            )

    }

)

from services.meta_service import (
    MetaService
)

metadata = (
    MetaService
    .build_metadata()
)

save_json(

    metadata,

    "knowledge/meta.json"

)

print(
    metadata
)

section(
    "QA PLATFORM COMPLETE"
)