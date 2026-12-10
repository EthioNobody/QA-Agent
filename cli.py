import typer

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

from services.dashboard_service import (
    build_dashboard
)

from services.trend_service import (
    build_trends
)

from services.document_service import (
    DocumentService
)

from agents.requirement_agent import (
    analyze
)

from agents.testcase_agent import (
    generate
)

from agents.bug_agent import (
    create_bug
)

from agents.regression_agent import (
    generate_regression
)

app = typer.Typer(
    help="QA Intelligence Assistant"
)


@app.command()
def ask(
    question: str
):
    """
    Ask the QA knowledge base.
    """

    response = (
        ask_knowledge_base(
            question
        )
    )

    print()

    print("=" * 80)
    print("ANSWER")
    print("=" * 80)

    print()

    print(
        response.answer
    )


@app.command("rag")
def rag(
    question: str
):
    """
    Run full RAG retrieval.
    """

    response = (
        ask_knowledge_base(
            question
        )
    )

    print()

    print("=" * 80)
    print("QUESTION")
    print("=" * 80)

    print(
        response.question
    )

    print()

    print("=" * 80)
    print("ANSWER")
    print("=" * 80)

    print(
        response.answer
    )

    print()

    print("=" * 80)
    print("RELATED ARTIFACTS")
    print("=" * 80)

    for artifact in (
        response.related_artifacts
    ):

        print(
            "-",
            artifact
        )


@app.command()
def search(
    query: str
):
    """
    Keyword search.
    """

    result = (
        search_knowledge(
            query
        )
    )

    print()

    print("=" * 80)
    print("KEYWORD SEARCH")
    print("=" * 80)

    print()

    print(
        "Query:",
        query
    )

    print(
        "Matches:",
        result.unique_matches
    )

    for item in result.artifacts:

        print()

        print(
            f"[{item.artifact_type}] "
            f"{item.artifact_id}"
        )


@app.command("semantic-search")
def semantic_search_cli(
    query: str
):
    """
    Semantic vector search.
    """

    response = (
        semantic_search(
            query
        )
    )

    print()

    print("=" * 80)
    print("SEMANTIC SEARCH")
    print("=" * 80)

    print()

    print(
        "Query:",
        response.query
    )

    for result in response.results:

        print()

        print(
            f"Score: "
            f"{result.similarity_score}"
        )

        print(
            f"Artifact: "
            f"{result.artifact_id}"
        )

        print(
            f"Type: "
            f"{result.artifact_type}"
        )

        print(
            result.preview
        )


@app.command()
def explore(
    query: str
):
    """
    Explore historical QA knowledge.
    """

    result = (
        explore_knowledge(
            query
        )
    )

    print()

    print("=" * 80)
    print("KNOWLEDGE EXPLORER")
    print("=" * 80)

    print()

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

    for module in (
        result.insight.affected_modules
    ):

        print(
            "-",
            module
        )

    print()

    print(
        "RISK AREAS:"
    )

    for risk in (
        result.insight.risk_areas
    ):

        print(
            "-",
            risk
        )

    print()

    print(
        "RECURRING PATTERNS:"
    )

    for pattern in (
        result.insight.recurring_patterns
    ):

        print(
            "-",
            pattern
        )


@app.command()
def dashboard():
    """
    Repository analytics.
    """

    data = (
        build_dashboard()
    )

    print()

    print("=" * 80)
    print(
        "QA KNOWLEDGE DASHBOARD"
    )
    print("=" * 80)

    print()

    print(
        "TOTAL BUGS:",
        data.total_bugs
    )

    print(
        "TOTAL TEST SUITES:",
        data.total_test_suites
    )

    print(
        "TOTAL REGRESSIONS:",
        data.total_regressions
    )

    print()

    print(
        "TOP ROOT CAUSES"
    )

    print("-" * 40)

    for cause in (
        data.top_root_causes
    ):

        print(
            "-",
            cause
        )

    print()

    print(
        data.summary
    )


@app.command()
def trends():
    """
    QA trend analysis.
    """

    trend = (
        build_trends()
    )

    print()

    print("=" * 80)
    print(
        "QA TREND ANALYSIS"
    )
    print("=" * 80)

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
@app.command("analyze")
def analyze_requirement(
    file_path: str
):

    requirement = (

        DocumentService.load_text(
            file_path
        )

    )

    result = (
        analyze(
            requirement
        )
    )

    print()

    print(
        result.model_dump_json(
            indent=2
        )
    )

@app.command(
    "generate-tests"
)
def generate_tests(
    file_path: str
):

    requirement = (

        DocumentService.load_text(
            file_path
        )

    )

    analysis = (
        analyze(
            requirement
        )
    )

    tests = (
        generate(
            analysis
        )
    )

    print()

    print(
        tests.model_dump_json(
            indent=2
        )
    )

@app.command(
    "bug"
)
def create_bug_report(
    file_path: str
):

    defect = (

        DocumentService.load_text(
            file_path
        )

    )

    bug = (
        create_bug(
            defect
        )
    )

    print()

    print(
        bug.model_dump_json(
            indent=2
        )
    )

@app.command(
    "regress"
)
def regress(
    bug_id: str
):

    from services.repository_service import (
        Repository
    )

    bug = (
        Repository.get_bug_by_id(
            bug_id
        )
    )

    if not bug:

        print(
            "Bug not found"
        )

        raise typer.Exit()

    regression = (

        generate_regression(
            bug
        )

    )

    print()

    print(
        regression.model_dump_json(
            indent=2
        )
    )

@app.command()
def stats():

    dashboard = (
        build_dashboard()
    )

    trends = (
        build_trends()
    )

    print()

    print(
        "=" * 80
    )

    print(
        "QA PLATFORM HEALTH"
    )

    print(
        "=" * 80
    )

    print()

    print(
        dashboard.summary
    )

    print()

    print(
        "Top Bug Type:",
        trends.most_common_bug_type
    )

    print(
        "Top Root Cause:",
        trends.most_common_root_cause
    )

    print(
        "Coverage:",
        trends.regression_coverage_percent
    )

if __name__ == "__main__":

    app()