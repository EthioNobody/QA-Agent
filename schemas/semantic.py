from pydantic import BaseModel
from typing import List


class SemanticResult(
    BaseModel
):

    artifact_id: str

    artifact_type: str

    similarity_score: float

    preview: str


class SemanticSearchResponse(
    BaseModel
):

    query: str

    results: List[
        SemanticResult
    ]