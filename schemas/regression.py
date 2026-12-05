from pydantic import BaseModel
from typing import List, Optional, Literal


class RegressionTest(BaseModel):

    title: str

    priority: Literal[
        "Low",
        "Medium",
        "High",
        "Critical"
    ]

    reason: str


class RegressionSuite(BaseModel):

    regression_id: Optional[str] = None

    bug_id: str

    risk_areas: List[str]

    affected_modules: List[str]

    related_bug_patterns: List[str]

    regression_tests: List[RegressionTest]