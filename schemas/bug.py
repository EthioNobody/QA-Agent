from pydantic import BaseModel
from typing import List, Literal, Optional


class BugReport(BaseModel):

    bug_id: Optional[str] = None

    bug_type: Literal[
        "Validation",
        "Authorization",
        "Hierarchy",
        "Business Rule",
        "Data Integrity",
        "UI",
        "API",
        "Accessibility",
        "Performance"
    ]

    title: str

    module: str

    severity: Literal[
        "Low",
        "Medium",
        "High",
        "Critical"
    ]

    priority: Literal[
        "Low",
        "Medium",
        "High",
        "Critical"
    ]

    summary: str

    preconditions: List[str]

    steps_to_reproduce: List[str]

    expected_result: str

    actual_result: str

    root_cause_hypothesis: List[str]

    affected_areas: List[str]