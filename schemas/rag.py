from pydantic import (
    BaseModel,
    Field
)

from typing import (
    List
)


class RAGResponse(
    BaseModel
):

    question: str

    answer: str

    confidence: float = 0.0

    artifacts_used: List[str] = Field(
        default_factory=list
    )

    root_causes: List[str] = Field(
        default_factory=list
    )

    affected_modules: List[str] = Field(
        default_factory=list
    )

    risk_areas: List[str] = Field(
        default_factory=list
    )