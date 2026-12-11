from pydantic import (
    BaseModel,
    Field
)

from typing import List


class ExplorerInsight(
    BaseModel
):

    representative_bug: str

    affected_modules: List[
        str
    ] = Field(
        default_factory=list
    )

    risk_areas: List[
        str
    ] = Field(
        default_factory=list
    )

    recurring_patterns: List[
        str
    ] = Field(
        default_factory=list
    )


class ExplorerResponse(
    BaseModel
):

    query: str

    bug_count: int

    test_suite_count: int

    regression_count: int

    insight: ExplorerInsight