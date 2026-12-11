from pydantic import (
    BaseModel,
    Field
)

from typing import (
    List,
    Optional
)


class SimilarBug(
    BaseModel
):

    bug_id: str

    bug_type: str

    title: str

    module: str

    severity: str

    priority: str


class KnowledgeInsight(
    BaseModel
):

    occurrence_count: int = 0

    representative_bug: str = ""

    similar_bugs: List[
        SimilarBug
    ] = Field(
        default_factory=list
    )

    recurring_patterns: List[
        str
    ] = Field(
        default_factory=list
    )

    recommended_focus_areas: List[
        str
    ] = Field(
        default_factory=list
    )

    root_causes: List[
        str
    ] = Field(
        default_factory=list
    )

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

    regressions: List[
        str
    ] = Field(
        default_factory=list
    )

    test_suites: List[
        str
    ] = Field(
        default_factory=list
    )


class KnowledgeArtifact(
    BaseModel
):

    artifact_id: str

    artifact_type: str

    module: Optional[str] = None

    bug_type: Optional[str] = None

    root_causes: List[
        str
    ] = Field(
        default_factory=list
    )

    risk_areas: List[
        str
    ] = Field(
        default_factory=list
    )

    related_patterns: List[
        str
    ] = Field(
        default_factory=list
    )

    content: str