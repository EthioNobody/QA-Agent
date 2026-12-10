from pydantic import BaseModel
from typing import List


class RetrievedContext(
    BaseModel
):

    artifact_id: str

    artifact_type: str

    similarity_score: float

    content: str


class RAGResponse(
    BaseModel
):

    question: str

    contexts: List[
        RetrievedContext
    ]

    answer: str

    root_causes: List[
        str
    ]

    related_artifacts: List[
        str
    ]