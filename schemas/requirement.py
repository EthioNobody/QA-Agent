from pydantic import BaseModel
from typing import List, Literal


class Risk(BaseModel):
    description: str

    severity: Literal[
        "Low",
        "Medium",
        "High",
        "Critical"
    ]


class RequirementAnalysis(BaseModel):

    feature_name: str

    ambiguities: List[str]

    assumptions: List[str]

    missing_requirements: List[str]

    risks: List[Risk]

    suggested_test_areas: List[str]

    testability_score: int

    overall_risk: Literal[
        "Low",
        "Medium",
        "High",
        "Critical"
    ]