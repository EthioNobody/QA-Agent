from pydantic import BaseModel
from typing import List, Literal, Optional


class TestCase(BaseModel):

    id: str

    title: str

    type: Literal[
    "Positive",
    "Negative",
    "Boundary",
    "Security",
    "Accessibility",
    "Hierarchy",
    "Concurrency",
    "Data Persistence",
    "Data Integrity",
    "Business Rule",
    "API",
    "Regression"
    ]
    
    priority: Literal[
        "Low",
        "Medium",
        "High",
        "Critical"
    ]

    description: str

    preconditions: List[str]

    steps: List[str]

    expected_results: List[str]


class TestSuite(BaseModel):

    suite_id: Optional[str] = None

    feature_name: str

    test_cases: List[TestCase]