from uuid import uuid4

from pydantic import (
    BaseModel,
    Field
)

from typing import (
    List,
    Literal
)


PriorityType = Literal[
    "Low",
    "Medium",
    "High",
    "Critical"
]


class RegressionTest(
    BaseModel
):

    title: str

    priority: PriorityType

    reason: str


class RegressionSuite(
    BaseModel
):

    regression_id: str = Field(

        default_factory=lambda:

        f"REG-{uuid4().hex[:8].upper()}"

    )

    bug_id: str

    risk_areas: List[str] = Field(
        default_factory=list
    )

    affected_modules: List[str] = Field(
        default_factory=list
    )

    related_bug_patterns: List[str] = Field(
        default_factory=list
    )

    regression_tests: List[
        RegressionTest
    ] = Field(
        default_factory=list
    )