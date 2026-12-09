from pydantic import BaseModel, Field
from typing import List


class ExplorerSection(BaseModel):

    title: str

    artifact_ids: List[str]


class ExplorerInsight(BaseModel):

    recurring_patterns: List[str] = Field(
        default_factory=list
    )

    affected_modules: List[str] = Field(
        default_factory=list
    )

    risk_areas: List[str] = Field(
        default_factory=list
    )

    representative_bug: str = ""


class ExplorerResponse(BaseModel):

    query: str

    bug_count: int

    test_suite_count: int

    regression_count: int

    insight: ExplorerInsight

    sections: List[
        ExplorerSection
    ] = Field(
        default_factory=list
    )

    summary: str