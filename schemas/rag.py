from pydantic import BaseModel
from typing import List


class RetrievedContext(
    BaseModel
):

    artifact_id: str

    content: str


class RAGResponse(
    BaseModel
):

    question: str

    retrieved_context: List[
        RetrievedContext
    ]

    answer: str