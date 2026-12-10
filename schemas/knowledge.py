from pydantic import BaseModel
from typing import List, Optional


class KnowledgeArtifact(
    BaseModel
):

        artifact_id: str

        artifact_type: str

        module: Optional[str] = None

        bug_type: Optional[str] = None

        root_causes: List[str] = []

        risk_areas: List[str] = []

        related_patterns: List[str] = []

        content: str