from pydantic import BaseModel
from typing import List


class SimilarBug(BaseModel):

    bug_id: str

    bug_type: str

    title: str

    module: str

    severity: str

    priority: str


class KnowledgeInsight(BaseModel):

    similar_bugs: List[SimilarBug]

    recurring_patterns: List[str]

    recommended_focus_areas: List[str]

    occurrence_count: int = 0