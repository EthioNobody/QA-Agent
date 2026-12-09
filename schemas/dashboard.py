from pydantic import BaseModel, Field
from typing import Dict, List


class DashboardResponse(
    BaseModel
):

    #
    # Repository Totals
    #

    total_bugs: int

    total_test_suites: int

    total_regressions: int

    #
    # Aggregations
    #

    bug_types: Dict[
        str,
        int
    ] = Field(
        default_factory=dict
    )

    modules: Dict[
        str,
        int
    ] = Field(
        default_factory=dict
    )

    root_causes: Dict[
        str,
        int
    ] = Field(
        default_factory=dict
    )

    risk_areas: Dict[
        str,
        int
    ] = Field(
        default_factory=dict
    )

    #
    # Insights
    #

    top_bug_type: str = ""

    top_module: str = ""

    top_risk_area: str = ""

    top_root_causes: List[
        str
    ] = Field(
        default_factory=list
    )

    #
    # Health Metrics
    #

    repository_health_score: int = 100

    #
    # Summary
    #

    summary: str
