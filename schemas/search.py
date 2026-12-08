from pydantic import BaseModel, Field
from typing import List, Literal, Optional


class SearchArtifact(BaseModel):

    artifact_id: str

    artifact_type: Literal[
        "Bug",
        "TestSuite",
        "Regression"
    ]

    title: str

    score: float = Field(
        default=0.0,
        ge=0.0
    )

    relevance_reason: str

    bug_type: Optional[str] = None

    module: Optional[str] = None


class SearchResponse(BaseModel):

    query: str

    total_matches: int

    unique_matches: int

    artifacts: List[
        SearchArtifact
    ]

    summary: str